from odoo import api, fields, models

# The Legal & Policies pages (petmart_theme). Their dates and version shown on the website
# come from the current petmart.policy.version record.
POLICIES = [
    ('tos', "Terms of Service"),
    ('tcs', "Terms and Conditions of Sale"),
    ('refund', "Cancellation, Refund & Returns Policy"),
    ('shipping', "Shipping & Delivery Policy"),
    ('privacy', "Privacy Policy"),
    ('cookie', "Cookie Policy"),
    ('notices', "Legal Notices"),
    ('disclaimer', "Website & Newsletter Disclaimer"),
]
# What customers accept (client's "Mandatory Customer Acknowledgements", Dec 2026)
ACCEPTED_AT = {
    'registration': ('tos', 'tcs', 'privacy'),
    'checkout': ('tos', 'tcs', 'refund', 'shipping'),
}
INSURANCE = [
    ('quote', "Requested an insurance quotation"),
    ('none', "Proceed without insurance"),
]


class PetmartPolicyVersion(models.Model):
    """One published version of a legal policy. The newest version whose effective date has
    come is the current one: its dates and number are shown on the policy page and recorded
    when customers accept it. Old versions are kept as the version history."""
    _name = 'petmart.policy.version'
    _description = 'Legal policy version'
    _order = 'policy, effective_date desc, id desc'
    _rec_name = 'display_name'

    policy = fields.Selection(POLICIES, required=True)
    version = fields.Char(required=True, default='1.0')
    effective_date = fields.Date(required=True, default=fields.Date.context_today)
    updated_date = fields.Date("Last updated", required=True, default=fields.Date.context_today)
    note = fields.Text("What changed")
    is_current = fields.Boolean("Current", compute='_compute_is_current')

    @api.depends('policy', 'version')
    def _compute_display_name(self):
        labels = dict(POLICIES)
        for record in self:
            record.display_name = "%s %s" % (labels.get(record.policy, ''), record.version or '')

    def _compute_is_current(self):
        current = self._current_versions([key for key, _label in POLICIES])
        for record in self:
            record.is_current = record in current

    @api.model
    def _current_versions(self, policies):
        """The current version of each policy key in `policies` (those that have one)."""
        today = fields.Date.context_today(self)
        Version = self.sudo()  # also read for signed-out visitors (policy pages, registration)
        result = Version.browse()
        for policy in policies:
            result |= Version.search([('policy', '=', policy), ('effective_date', '<=', today)], limit=1)
        return result

    @api.model
    def _website_dates(self, policy):
        version = self._current_versions([policy])
        return version and {
            'effective': _long_date(version.effective_date),
            'updated': _long_date(version.updated_date),
            'version': version.version,
        }


def _long_date(day):
    return '%d %s' % (day.day, day.strftime('%B %Y'))


class PetmartPolicyAcceptance(models.Model):
    """A customer's acceptance of the legal policies: at registration or when confirming
    an order. Kept as proof of which versions were accepted, when and from where."""
    _name = 'petmart.policy.acceptance'
    _description = 'Policy acceptance record'
    _order = 'create_date desc, id desc'

    partner_id = fields.Many2one('res.partner', "Customer", required=True, index=True, ondelete='restrict')
    user_id = fields.Many2one('res.users', "Signed-in user", ondelete='set null')
    order_id = fields.Many2one('sale.order', "Order", index=True, ondelete='set null')
    context = fields.Selection([('registration', "Account registration"), ('checkout', "Order confirmation")],
                               "Accepted at", required=True)
    version_ids = fields.Many2many('petmart.policy.version', string="Policy versions accepted")
    statements = fields.Text("Statements confirmed")
    insurance = fields.Selection(INSURANCE, "Shipment insurance")
    ip_address = fields.Char("IP address")

    @api.model
    def _record(self, context, partner, statements, order=None, insurance=None, ip_address=None):
        return self.sudo().create({
            'partner_id': partner.id,
            'user_id': self.env.user.id if not self.env.user._is_public() else False,
            'order_id': order.id if order else False,
            'context': context,
            'version_ids': [fields.Command.set(self.env['petmart.policy.version']._current_versions(ACCEPTED_AT[context]).ids)],
            'statements': '\n'.join(statements),
            'insurance': insurance or False,
            'ip_address': ip_address or False,
        })
