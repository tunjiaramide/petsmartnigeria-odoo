import re
from datetime import datetime, timedelta

from odoo import http
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Domain
from odoo.http import request

from odoo.addons.website_sale.controllers.cart import Cart

ORDERS_PER_PAGE = 10
DATE_FORMATS = ('%d/%m/%Y', '%d-%m-%Y', '%Y-%m-%d', '%d %B %Y', '%d %b %Y')
MONTH_FORMATS = ('%B %Y', '%b %Y', '%m/%Y')
DELIVERY_LABELS = {
    'pending': "Processing",
    'started': "Partially delivered",
    'partial': "Partially delivered",
    'full': "Delivered",
}


def _date_range(text):
    """'25/11/2026', '2026-11-25', '25 November 2026' -> that day; 'November 2026' -> that month."""
    for fmt in DATE_FORMATS:
        try:
            day = datetime.strptime(text, fmt)
            return day, day + timedelta(days=1)
        except ValueError:
            pass
    for fmt in MONTH_FORMATS:
        try:
            month = datetime.strptime(text, fmt)
            nxt = month.replace(year=month.year + month.month // 12, month=month.month % 12 + 1)
            return month, nxt
        except ValueError:
            pass
    return None


class PetmartReorder(http.Controller):
    """Business > Reorder (/reorder): approved customers see their previous orders, review a
    past order at today's prices and stock, and add the items they choose to the cart. The
    cart and checkout are the normal website ones (stock checks, minimum order value)."""

    # ------------------------------------------------------------ helpers

    def _customer(self):
        """The signed-in customer's company (orders are shared by all its contacts)."""
        return request.env.user.partner_id.commercial_partner_id

    def _orders_domain(self):
        return Domain([
            ('partner_id', 'child_of', self._customer().id),
            ('state', '=', 'sale'),
        ])

    def _get_order(self, order_id):
        """The customer's own confirmed order, or None (never another customer's)."""
        order = request.env['sale.order'].sudo().search(
            self._orders_domain() & Domain('id', '=', order_id), limit=1)
        return order or None

    def _reorder_lines(self, order):
        """Product lines of an order that can be bought again, merged by product, with
        today's price and stock for this customer."""
        website = request.website
        warehouse_id = website.warehouse_id.id
        merged = {}
        for line in order.order_line:
            if not line.with_user(request.env.user).sudo()._is_reorder_allowed():
                continue
            entry = merged.setdefault(line.product_id.id, {'product': line.product_id, 'qty': 0})
            entry['qty'] += int(line.product_uom_qty)
        rows = []
        for entry in merged.values():
            product = entry['product'].with_context(warehouse_id=warehouse_id)
            buyable = product.sudo()._is_add_to_cart_allowed()
            info = product._get_combination_info_variant() if buyable else {}
            available = None  # None: not tracked in stock
            if product.is_storable and not product.allow_out_of_stock_order:
                available = max(int(product.sudo().free_qty), 0)
            ok = bool(buyable) and available != 0
            rows.append({
                'product': product,
                'qty': min(entry['qty'], available) if ok and available is not None else entry['qty'],
                'previous_qty': entry['qty'],
                'price': info.get('price', 0.0),
                'available': available,
                'ok': ok,
                'reason': '' if ok else ("Out of stock" if buyable else "No longer available"),
            })
        rows.sort(key=lambda r: (not r['ok'], r['product'].display_name.lower()))
        return rows

    def _gate(self):
        """Page to show instead of the reorder tool, or None for approved customers."""
        state = request.website._petmart_wholesale_state()
        if state == 'approved':
            return None
        return request.render('petmart_wholesale.reorder_page', {'pm_state': state})

    # ------------------------------------------------------------ pages

    @http.route('/reorder', type='http', auth='public', website=True, sitemap=True)
    def reorder(self, q='', page=1, **kw):
        gate = self._gate()
        if gate:
            return gate
        Order = request.env['sale.order'].sudo()
        domain = self._orders_domain()
        q = (q or '').strip()[:100]
        if q:
            match = Domain('name', 'ilike', q) | Domain('client_order_ref', 'ilike', q) \
                | Domain('order_line.product_id.name', 'ilike', q) | Domain('order_line.product_id.default_code', 'ilike', q)
            dates = _date_range(re.sub(r'\s+', ' ', q))
            if dates:
                match |= Domain('date_order', '>=', dates[0]) & Domain('date_order', '<', dates[1])
            domain &= match
        try:
            page = max(int(page), 1)
        except ValueError:
            page = 1
        total = Order.search_count(domain)
        orders = Order.search(domain, order='date_order desc, id desc', limit=ORDERS_PER_PAGE * page)
        rows = [{
            'order': order,
            'products': len(order.order_line.filtered(lambda l: l.product_id and not l.display_type and not l.is_delivery)),
            'status': DELIVERY_LABELS.get(getattr(order, 'delivery_status', False) or '', "Confirmed"),
        } for order in orders]
        return request.render('petmart_wholesale.reorder_page', {
            'pm_state': 'approved',
            'pm_orders': rows,
            'pm_q': q,
            'pm_total': total,
            'pm_more': total > len(orders),
            'pm_page': page,
        })

    @http.route('/reorder/<int:order_id>', type='http', auth='user', website=True, sitemap=False)
    def reorder_review(self, order_id, **kw):
        gate = self._gate()
        if gate:
            return gate
        order = self._get_order(order_id)
        if not order:
            return request.redirect('/reorder')
        return request.render('petmart_wholesale.reorder_review', {
            'pm_order': order,
            'pm_lines': self._reorder_lines(order),
            'pm_currency': request.website.currency_id,
            'pm_error': kw.get('error'),
        })

    @http.route('/reorder/<int:order_id>/add', type='http', auth='user', website=True, methods=['POST'], sitemap=False)
    def reorder_add(self, order_id, **post):
        if self._gate():
            return request.redirect('/reorder')
        order = self._get_order(order_id)
        if not order:
            return request.redirect('/reorder')
        allowed = {row['product'].id for row in self._reorder_lines(order) if row['ok']}
        chosen = []
        for key, value in post.items():
            m = re.fullmatch(r'qty_(\d+)', key)
            if not m or not post.get('pick_%s' % m.group(1)):
                continue
            try:
                qty = int(float(value))
            except ValueError:
                continue
            product_id = int(m.group(1))
            if qty > 0 and product_id in allowed:
                chosen.append((product_id, min(qty, 100000)))
        if not chosen:
            return request.redirect('/reorder/%s?error=empty' % order.id)
        cart = Cart()
        Product = request.env['product.product']
        for product_id, qty in chosen:
            try:
                cart.add_to_cart(product_template_id=Product.browse(product_id).product_tmpl_id.id,
                                 product_id=product_id, quantity=qty)
            except (UserError, ValidationError):
                continue  # e.g. unpublished meanwhile; the cart shows what was added
        return request.redirect('/shop/cart')
