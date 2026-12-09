from odoo.exceptions import ValidationError
from odoo.http import request, route

from odoo.addons.website_sale.controllers.main import WebsiteSale
from odoo.addons.website_sale.controllers.payment import PaymentPortal

# Order confirmation acknowledgements, word for word from the client's brief (Dec 2026)
CHECKOUT_STATEMENTS = [
    "I confirm that I have reviewed my order, product selections, quantities, prices and delivery information.",
    "I have read and agree to the PETS-MART Terms of Service, Terms and Conditions of Sale, "
    "Cancellation, Returns & Refunds Policy and Shipping & Delivery Policy.",
]


def _check_ack(review, terms, insurance):
    if review is not True or terms is not True:
        raise ValidationError(request.env._(
            "Please tick both order confirmation boxes before confirming your order."))
    if insurance not in ('quote', 'none'):
        raise ValidationError(request.env._(
            "Please choose a shipment insurance option before confirming your order."))


def _record_ack(order_sudo, insurance):
    order_sudo.petmart_insurance = insurance
    request.env['petmart.policy.acceptance']._record(
        'checkout', order_sudo.partner_id, CHECKOUT_STATEMENTS, order=order_sudo,
        insurance=insurance, ip_address=request.httprequest.remote_addr)


class PetmartPaymentPortal(PaymentPortal):

    @route()
    def shop_payment_transaction(self, order_id, access_token, petmart_ack=None, **kwargs):
        """The payment page sends the customer's acknowledgements and shipment insurance choice
        with the payment request (petmart_theme script). Without them no payment is started,
        whatever the payment method; with them, they are recorded on the order."""
        ack = petmart_ack if isinstance(petmart_ack, dict) else {}
        _check_ack(ack.get('review'), ack.get('terms'), ack.get('insurance'))
        result = super().shop_payment_transaction(order_id, access_token, **kwargs)
        _record_ack(request.env['sale.order'].sudo().browse(order_id), ack['insurance'])  # access checked by super()
        return result


class PetmartFreeOrder(WebsiteSale):

    @route()
    def shop_payment_validate(self, sale_order_id=None, **post):
        """A cart with nothing to pay (e.g. fully covered by a reward) is confirmed by a plain
        form post to this route instead of a payment: the same checks apply there."""
        order_sudo = request.cart if sale_order_id is None else None
        if (request.httprequest.method == 'POST' and order_sudo and not order_sudo.amount_total
                and order_sudo.state == 'draft'):
            insurance = post.pop('petmart_insurance', None)
            _check_ack(post.pop('petmart_review', None) == '1', post.pop('petmart_terms', None) == '1', insurance)
            _record_ack(order_sudo, insurance)
        return super().shop_payment_validate(sale_order_id=sale_order_id, **post)
