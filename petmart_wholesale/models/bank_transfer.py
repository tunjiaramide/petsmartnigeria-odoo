from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _compute_sale_order_reference(self, order):
        """Bank transfer: the order gets its invoice number, which is also the payment reference."""
        self.ensure_one()
        if self.provider_id.custom_mode == 'wire_transfer':
            return order._petmart_assign_invoice_number()
        return super()._compute_sale_order_reference(order)


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    petmart_invoice_number = fields.Char(
        "Bank transfer invoice", copy=False, readonly=True, index='btree_not_null',
        help="Given when the customer chooses bank transfer. The customer uses it as the payment reference.")
    petmart_proof_ids = fields.One2many('petmart.payment.proof', 'order_id', "Proofs of payment")
    petmart_proof_count = fields.Integer(compute='_compute_petmart_proof_count')

    _petmart_invoice_number_uniq = models.Constraint(
        'unique (petmart_invoice_number)', "This invoice number is already used.")

    @api.depends('petmart_proof_ids')
    def _compute_petmart_proof_count(self):
        for order in self:
            order.petmart_proof_count = len(order.petmart_proof_ids)

    def _petmart_assign_invoice_number(self):
        self.ensure_one()
        if not self.petmart_invoice_number:
            self.petmart_invoice_number = self.env['ir.sequence'].sudo().next_by_code('petmart.transfer.invoice')
        return self.petmart_invoice_number

    def _petmart_transfer_tx(self):
        """The bank transfer this order is waiting for, or was paid with."""
        self.ensure_one()
        tx = self.sudo().transaction_ids._get_last()
        return tx if tx.provider_id.custom_mode == 'wire_transfer' else tx.browse()

    def _petmart_transfer_state(self):
        """False (not a bank transfer), 'awaiting', 'submitted', 'rejected' or 'paid'."""
        self.ensure_one()
        if not self.petmart_invoice_number or self.state == 'cancel':
            return False
        tx = self._petmart_transfer_tx()
        if not tx:
            return False
        proof = self.sudo().petmart_proof_ids[:1]      # newest first
        if tx.state == 'done' or proof.state == 'verified':
            return 'paid'
        return {'new': 'submitted', 'rejected': 'rejected'}.get(proof.state, 'awaiting')

    @api.depends('petmart_invoice_number')
    def _compute_type_name(self):
        super()._compute_type_name()
        for order in self:
            if order.state == 'sent' and order.petmart_invoice_number:
                order.type_name = _("Order")

    def action_petmart_proofs(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window', 'name': _("Proofs of payment"), 'res_model': 'petmart.payment.proof',
                'view_mode': 'list,form', 'domain': [('order_id', '=', self.id)]}


class PaymentProof(models.Model):
    """The customer says a bank transfer was made and uploads the proof; staff verify it."""
    _name = 'petmart.payment.proof'
    _description = "Proof of payment"
    _inherit = ['mail.thread']
    _order = 'id desc'
    _rec_name = 'invoice_number'

    order_id = fields.Many2one('sale.order', "Order", required=True, readonly=True, ondelete='cascade', index=True)
    partner_id = fields.Many2one(related='order_id.partner_id', store=True, string="Customer")
    invoice_number = fields.Char(related='order_id.petmart_invoice_number', store=True)
    currency_id = fields.Many2one(related='order_id.currency_id')
    order_total = fields.Monetary(related='order_id.amount_total', string="Order total")
    amount = fields.Monetary("Amount paid", required=True, readonly=True)
    payment_date = fields.Date(required=True, readonly=True)
    payer_name = fields.Char("Paid from (account name)", readonly=True)
    note = fields.Text("Customer's note", readonly=True)
    attachment_ids = fields.Many2many('ir.attachment', string="Proof of payment", readonly=True)
    state = fields.Selection([('new', "To verify"), ('verified', "Verified"), ('rejected', "Not accepted")],
                             default='new', required=True, readonly=True, tracking=True)
    reject_reason = fields.Char("Reason (sent to the customer)")
    notify_email = fields.Char(compute='_compute_notify_email')

    def _compute_notify_email(self):
        address = self.env['ir.config_parameter'].sudo().get_param('petmart.enquiry_email') or 'info@petsmartnigeria.com'
        for proof in self:
            proof.notify_email = address

    def _order_url(self):
        self.ensure_one()
        return self.order_id.get_base_url() + self.order_id.get_portal_url()

    def _send_received_emails(self):
        for proof in self:
            self.env.ref('petmart_wholesale.mail_proof_notify').send_mail(
                proof.id, email_values={'attachment_ids': [(6, 0, proof.attachment_ids.ids)]})
            self.env.ref('petmart_wholesale.mail_proof_received').send_mail(proof.id)

    def action_verify(self):
        """The money is in the bank account: the payment is recorded and the order confirmed."""
        for proof in self:
            if proof.state == 'verified':
                continue
            order = proof.order_id.sudo()
            if order.state == 'cancel':
                raise UserError(_("Order %s was cancelled.", order.name))
            if order.currency_id.compare_amounts(proof.amount, order.amount_total) < 0:
                raise UserError(_(
                    "The amount paid is less than the order total. Use Not accepted to ask the customer for the "
                    "difference, or confirm the order from the sales order itself."))
            proof.state = 'verified'
            tx = order._petmart_transfer_tx()
            if tx.state == 'pending':
                tx._set_done()
                try:
                    with self.env.cr.savepoint():
                        tx._post_process()     # confirms the order and records the payment, as for a card payment
                except (UserError, ValidationError) as error:
                    # e.g. no bank journal set up for transfers: the accountant records the payment by hand
                    tx.is_post_processed = True
                    order.message_post(body=_("The payment was not recorded in accounting: %s", error))
            if order.state in ('draft', 'sent'):
                order.with_context(send_email=True).action_confirm()

    def action_reject(self):
        for proof in self.filtered(lambda p: p.state == 'new'):
            if not proof.reject_reason:
                raise UserError(_("Write the reason first: it is sent to the customer."))
            proof.state = 'rejected'
            self.env.ref('petmart_wholesale.mail_proof_rejected').send_mail(proof.id)
