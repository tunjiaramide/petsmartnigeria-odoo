from odoo import _, fields, models

from .policy import INSURANCE
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # chosen by the customer on the payment page (client's brief: neither option preselected)
    petmart_insurance = fields.Selection(INSURANCE, "Shipment insurance", copy=False, readonly=True,
                                         help="'Requested an insurance quotation': send the customer an insurance quotation before dispatch.")
    petmart_acceptance_ids = fields.One2many('petmart.policy.acceptance', 'order_id', "Policy acceptance")

    def _petmart_min_order_amount(self):
        return float(self.env['ir.config_parameter'].sudo().get_param('petmart.min_order_amount', 0))

    def _petmart_min_order_ok(self):
        self.ensure_one()
        return self.amount_untaxed >= self._petmart_min_order_amount()

    def action_confirm(self):
        # hard server-side enforcement, on top of the cart/checkout redirect
        # (skipped while Odoo loads its own demo data, which confirms tiny sample orders)
        enforce = not self.env.context.get('install_demo')
        for order in self.filtered('website_id') if enforce else ():
            minimum = order._petmart_min_order_amount()
            if minimum and order.amount_untaxed < minimum:
                raise UserError(_(
                    "The minimum order value is %(min)s. This order is %(amount)s.",
                    min=order.currency_id.format(minimum),
                    amount=order.currency_id.format(order.amount_untaxed),
                ))
        return super().action_confirm()
