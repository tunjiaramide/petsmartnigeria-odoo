import re
from datetime import datetime, timedelta

from odoo import fields, http
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Domain
from odoo.http import request

from odoo.addons.petmart_wholesale.models.reorder_list import MAX_LISTS
from odoo.addons.website_sale.controllers.cart import Cart

ORDERS_PER_PAGE = 10
FREQUENT_MAX = 8            # products shown under Frequently Purchased
FREQUENT_MIN_ORDERS = 2     # bought in at least this many orders...
FREQUENT_DAYS = 365         # ...within the last year
DATE_FORMATS = ('%d/%m/%Y', '%d-%m-%Y', '%Y-%m-%d', '%d %B %Y', '%d %b %Y')
MONTH_FORMATS = ('%B %Y', '%b %Y', '%m/%Y')
DELIVERY_LABELS = {
    'pending': "Processing",
    'started': "Partially delivered",
    'partial': "Partially delivered",
    'full': "Delivered",
}
MESSAGES = {
    'saved': "Your list has been saved.",
    'created': "Your new list has been created.",
    'renamed': "The list has been renamed.",
    'deleted': "The list has been deleted.",
    'empty': "Please select at least one available product with a quantity above zero.",
    'noname': "Please give your list a name.",
    'toomany': "You can keep up to %s saved lists. Please delete one you no longer use." % MAX_LISTS,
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
    """Business > Reorder (/reorder), from the client's REORDER.docx (Dec 2026).

    Approved customers reorder from three sources, all shown with today's prices and live
    warehouse stock: a previous order (/reorder/<id>), their frequently purchased products,
    and saved product lists they name themselves (/reorder/list/<id>). One form handler
    (/reorder/pick) adds the chosen products to the normal cart (stock checks, minimum order,
    discounts) or saves them to a list. Customers only ever reach their own business's data."""

    # ------------------------------------------------------------ data

    def _customer(self):
        """The signed-in customer's business: orders and lists are shared by all its contacts."""
        return request.env.user.partner_id.commercial_partner_id

    def _orders_domain(self):
        return Domain([('partner_id', 'child_of', self._customer().id), ('state', '=', 'sale')])

    def _get_order(self, order_id):
        order = request.env['sale.order'].sudo().search(
            self._orders_domain() & Domain('id', '=', int(order_id)), limit=1)
        return order or None

    def _lists(self):
        return request.env['petmart.reorder.list'].sudo().search([('partner_id', '=', self._customer().id)])

    def _get_list(self, list_id):
        found = request.env['petmart.reorder.list'].sudo().search(
            [('partner_id', '=', self._customer().id), ('id', '=', int(list_id))], limit=1)
        return found or None

    def _order_quantities(self, order):
        """[(product, quantity)] of an order's lines that can be bought again, merged by product."""
        merged = {}
        for line in order.order_line:
            if line.with_user(request.env.user).sudo()._is_reorder_allowed():
                merged[line.product_id] = merged.get(line.product_id, 0) + int(line.product_uom_qty)
        return list(merged.items())

    def _frequent_quantities(self):
        """[(product, usual quantity, times ordered)]: products bought in several orders lately."""
        since = fields.Datetime.now() - timedelta(days=FREQUENT_DAYS)
        lines = request.env['sale.order.line'].sudo()._read_group(
            [('order_id.partner_id', 'child_of', self._customer().id), ('order_id.state', '=', 'sale'),
             ('order_id.date_order', '>=', since), ('display_type', '=', False), ('is_delivery', '=', False),
             ('product_id.sale_ok', '=', True)],
            ['product_id'], ['order_id:count_distinct', 'product_uom_qty:sum'])
        frequent = [(product, max(round(qty / times), 1), times)
                    for product, times, qty in lines if times >= FREQUENT_MIN_ORDERS]
        frequent.sort(key=lambda f: (-f[2], f[0].display_name.lower()))
        return frequent[:FREQUENT_MAX]

    def _rows(self, quantities):
        """Product rows for the picker: today's price and stock for this customer.
        quantities: [(product, quantity) or (product, quantity, times ordered)]"""
        warehouse_id = request.website.warehouse_id.id
        rows = []
        for entry in quantities:
            product = entry[0].with_context(warehouse_id=warehouse_id)
            buyable = product.sudo()._is_add_to_cart_allowed()
            info = product._get_combination_info_variant() if buyable else {}
            available = None  # None: not tracked in stock, or may be ordered when out of stock
            if product.is_storable and not product.allow_out_of_stock_order:
                available = max(int(product.sudo().free_qty), 0)
            ok = bool(buyable) and available != 0
            rows.append({
                'product': product,
                'qty': min(entry[1], available) if ok and available is not None else entry[1],
                'previous_qty': entry[1],
                'times': entry[2] if len(entry) > 2 else 0,
                'price': info.get('price', 0.0),
                'available': available,
                'ok': ok,
                'reason': '' if ok else ("Out of stock" if buyable else "No longer available"),
            })
        return rows

    def _source_quantities(self, source):
        """Products of a picker source: 'order:<id>', 'list:<id>' or 'frequent'. None if not the customer's."""
        kind, _sep, ident = (source or '').partition(':')
        if kind == 'order' and ident.isdigit():
            order = self._get_order(ident)
            return order and self._order_quantities(order)
        if kind == 'list' and ident.isdigit():
            found = self._get_list(ident)
            return found and [(line.product_id, line.quantity) for line in found.line_ids]
        if kind == 'frequent':
            return self._frequent_quantities()
        return None

    def _gate(self):
        """Page to show instead of the reorder tools, or None for approved customers."""
        state = request.website._petmart_wholesale_state()
        if state == 'approved':
            return None
        return request.render('petmart_wholesale.reorder_page', {'pm_state': state})

    def _picker_values(self, rows, source, back):
        return {
            'pm_lines': rows,
            'pm_source': source,
            'pm_back': back,
            'pm_lists': self._lists(),
            'pm_currency': request.website.currency_id,
        }

    # ------------------------------------------------------------ pages

    @http.route('/reorder', type='http', auth='public', website=True, sitemap=True)
    def reorder(self, q='', page=1, msg=None, **kw):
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
        values = self._picker_values(self._rows(self._frequent_quantities()), 'frequent', '/reorder#pm-frequent')
        values.update({
            'pm_state': 'approved',
            'pm_orders': rows,
            'pm_q': q,
            'pm_total': total,
            'pm_more': total > len(orders),
            'pm_page': page,
            'pm_msg': MESSAGES.get(msg),
            'pm_msg_error': msg in ('empty', 'noname', 'toomany'),
        })
        return request.render('petmart_wholesale.reorder_page', values)

    @http.route('/reorder/<int:order_id>', type='http', auth='user', website=True, sitemap=False)
    def reorder_review(self, order_id, msg=None, **kw):
        gate = self._gate()
        if gate:
            return gate
        order = self._get_order(order_id)
        if not order:
            return request.redirect('/reorder')
        values = self._picker_values(self._rows(self._order_quantities(order)), 'order:%s' % order.id, '/reorder/%s' % order.id)
        values.update({'pm_order': order, 'pm_msg': MESSAGES.get(msg), 'pm_msg_error': msg in ('empty', 'noname', 'toomany')})
        return request.render('petmart_wholesale.reorder_review', values)

    @http.route('/reorder/list/<int:list_id>', type='http', auth='user', website=True, sitemap=False)
    def reorder_list(self, list_id, msg=None, **kw):
        gate = self._gate()
        if gate:
            return gate
        found = self._get_list(list_id)
        if not found:
            return request.redirect('/reorder#pm-lists')
        rows = self._rows([(line.product_id, line.quantity) for line in found.line_ids])
        values = self._picker_values(rows, 'list:%s' % found.id, '/reorder/list/%s' % found.id)
        values.update({'pm_list': found, 'pm_msg': MESSAGES.get(msg), 'pm_msg_error': msg in ('empty', 'noname', 'toomany')})
        return request.render('petmart_wholesale.reorder_list', values)

    # ------------------------------------------------------------ actions

    def _chosen(self, post, allowed):
        """{product_id: qty} ticked in the picker, limited to the products of the source."""
        chosen = {}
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
                chosen[product_id] = min(qty, 100000)
        return chosen

    def _new_list(self, name):
        name = (name or '').strip()[:60]
        if not name:
            return None, 'noname'
        if len(self._lists()) >= MAX_LISTS:
            return None, 'toomany'
        return request.env['petmart.reorder.list'].sudo().create({'name': name, 'partner_id': self._customer().id}), None

    @http.route('/reorder/pick', type='http', auth='user', website=True, methods=['POST'], sitemap=False)
    def reorder_pick(self, source='', back='/reorder', action='cart', **post):
        """Picker form: action 'cart' (add to cart), 'save_list' (to a saved list), and on a
        saved list's own page 'save' (update quantities) or 'remove_<product id>'."""
        if self._gate():
            return request.redirect('/reorder')
        back = back if re.fullmatch(r'/reorder(/list/\d+|/\d+)?(#pm-[a-z]+)?', back or '') else '/reorder'
        page, _sep, anchor = back.partition('#')
        anchor = '#' + anchor if anchor else ''
        quantities = self._source_quantities(source)
        if quantities is None:
            return request.redirect('/reorder')
        rows = self._rows(quantities)

        own_list = self._get_list(source[5:]) if source.startswith('list:') else None
        if own_list and action.startswith('remove_') and action[7:].isdigit():
            own_list.line_ids.filtered(lambda l: l.product_id.id == int(action[7:])).unlink()
            return request.redirect('%s?msg=saved' % page)
        if own_list and action == 'save':
            own_list._set_products(self._chosen(post, {r['product'].id for r in rows}))
            return request.redirect('%s?msg=saved' % page)

        if action == 'save_list':
            chosen = self._chosen(post, {r['product'].id for r in rows})
            if not chosen:
                return request.redirect('%s?msg=empty%s' % (page, anchor))
            target = self._get_list(post['list_id']) if (post.get('list_id') or '').isdigit() else None
            created = False
            if not target:
                target, error = self._new_list(post.get('new_list_name'))
                if error:
                    return request.redirect('%s?msg=%s%s' % (page, error, anchor))
                created = True
            target._set_products(chosen)
            return request.redirect('/reorder/list/%s?msg=%s' % (target.id, 'created' if created else 'saved'))

        chosen = self._chosen(post, {r['product'].id for r in rows if r['ok']})
        if not chosen:
            return request.redirect('%s?msg=empty%s' % (page, anchor))
        cart = Cart()
        Product = request.env['product.product']
        for product_id, qty in chosen.items():
            try:
                cart.add_to_cart(product_template_id=Product.browse(product_id).product_tmpl_id.id,
                                 product_id=product_id, quantity=qty)
            except (UserError, ValidationError):
                continue  # e.g. unpublished meanwhile; the cart shows what was added
        return request.redirect('/shop/cart')

    @http.route('/reorder/lists/new', type='http', auth='user', website=True, methods=['POST'], sitemap=False)
    def reorder_list_new(self, name='', **kw):
        if self._gate():
            return request.redirect('/reorder')
        new, error = self._new_list(name)
        if error:
            return request.redirect('/reorder?msg=%s#pm-lists' % error)
        return request.redirect('/reorder/list/%s?msg=created' % new.id)

    @http.route('/reorder/list/<int:list_id>/rename', type='http', auth='user', website=True, methods=['POST'], sitemap=False)
    def reorder_list_rename(self, list_id, name='', **kw):
        found = None if self._gate() else self._get_list(list_id)
        if not found:
            return request.redirect('/reorder')
        name = (name or '').strip()[:60]
        if not name:
            return request.redirect('/reorder/list/%s?msg=noname' % found.id)
        found.name = name
        return request.redirect('/reorder/list/%s?msg=renamed' % found.id)

    @http.route('/reorder/list/<int:list_id>/delete', type='http', auth='user', website=True, methods=['POST'], sitemap=False)
    def reorder_list_delete(self, list_id, **kw):
        found = None if self._gate() else self._get_list(list_id)
        if found:
            found.unlink()
        return request.redirect('/reorder?msg=deleted#pm-lists')
