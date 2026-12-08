from odoo import api, fields, models

# Categories of the two website forms, as listed in the client's brief (Dec 2026).
CONTACT_CATEGORIES = [
    ('general', "General Enquiries"),
    ('accounts', "Wholesale Accounts & Registration"),
    ('orders', "Orders & Payments"),
    ('shipping', "Shipping & Delivery"),
    ('products', "Product & Brand Enquiries"),
    ('partnerships', "Partnerships & Business Opportunities"),
    ('technical', "Technical Support"),
    ('complaints', "Complaints & Feedback"),
    ('other', "Other Enquiries"),
]
TECHNICAL_CATEGORIES = [
    ('tech_login', "Account & Login"),
    ('tech_browser', "Website & Browser"),
    ('tech_checkout', "Shopping Cart & Checkout"),
    ('tech_payment', "Payments & Confirmation"),
    ('tech_security', "Account Security"),
    ('tech_other', "Other Technical Issues"),
]
DEFAULT_TO = 'info@petsmartnigeria.com'


class PetmartEnquiry(models.Model):
    """A message sent through the Contact Us or Technical Support form.

    Each one emails the company (address in Settings > Technical > System parameters,
    key petmart.enquiry_email) and sends the sender an automatic acknowledgement."""
    _name = 'petmart.enquiry'
    _description = 'Website enquiry'
    _inherit = ['mail.thread']
    _order = 'create_date desc, id desc'
    _rec_name = 'subject'

    kind = fields.Selection([('contact', "Contact Us"), ('technical', "Technical Support")],
                            required=True, default='contact', tracking=True)
    category = fields.Selection(CONTACT_CATEGORIES + TECHNICAL_CATEGORIES, required=True, tracking=True)
    subject = fields.Char(required=True)
    contact_name = fields.Char("Full name", required=True)
    business_name = fields.Char(required=True)
    email = fields.Char(required=True)
    phone = fields.Char("Telephone / WhatsApp", required=True)
    reference = fields.Char("Order / invoice reference")
    device = fields.Char("Device and browser")
    message = fields.Text(required=True)
    privacy_ack = fields.Boolean("Privacy Policy acknowledged")
    partner_id = fields.Many2one('res.partner', "Signed-in customer", readonly=True)
    ip_address = fields.Char("Sent from (IP)", readonly=True)
    attachment_ids = fields.Many2many('ir.attachment', string="Attachments")
    state = fields.Selection([('new', "New"), ('progress', "In progress"), ('done', "Done")],
                             default='new', required=True, tracking=True)
    notify_email = fields.Char(compute='_compute_notify_email')

    def _compute_notify_email(self):
        address = self.env['ir.config_parameter'].sudo().get_param('petmart.enquiry_email') or DEFAULT_TO
        for enquiry in self:
            enquiry.notify_email = address

    @api.model
    def _category_label(self, key):
        return dict(self._fields['category'].selection).get(key, key)

    def _send_emails(self):
        """Notification to the company (with the attachments) + acknowledgement to the sender."""
        notify = self.env.ref('petmart_wholesale.mail_enquiry_notify')
        thanks = self.env.ref('petmart_wholesale.mail_enquiry_thanks')
        for enquiry in self:
            notify.send_mail(enquiry.id, email_values={'attachment_ids': [(6, 0, enquiry.attachment_ids.ids)]})
            thanks.send_mail(enquiry.id)

    def action_progress(self):
        self.state = 'progress'

    def action_done(self):
        self.state = 'done'
