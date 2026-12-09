from odoo import api, fields, models


class PetmartCookieConsent(models.Model):
    """A visitor's cookie choice from the cookie banner or the Cookie Settings panel
    (client's Cookie Policy brief: "consent records retained securely"). One record per choice;
    `consent_id` is the random id kept in the visitor's consent cookie, so the history of one
    browser can be followed without knowing who the visitor is."""
    _name = 'petmart.cookie.consent'
    _description = 'Cookie consent record'
    _order = 'create_date desc, id desc'

    consent_id = fields.Char("Consent ID", index=True, readonly=True)
    action = fields.Selection([('accept_all', "Accept All"), ('reject', "Reject Non-Essential"),
                               ('custom', "Saved preferences")], readonly=True)
    functional = fields.Boolean(readonly=True)
    analytics = fields.Boolean("Analytics & performance", readonly=True)
    marketing = fields.Boolean("Marketing & advertising", readonly=True)
    policy_version_id = fields.Many2one('petmart.policy.version', "Cookie Policy version", readonly=True, ondelete='restrict')
    user_id = fields.Many2one('res.users', "Signed-in user", readonly=True, ondelete='set null')
    ip_address = fields.Char("IP address", readonly=True)
    user_agent = fields.Char("Browser", readonly=True)
    summary = fields.Char(compute='_compute_summary')

    @api.depends('functional', 'analytics', 'marketing')
    def _compute_summary(self):
        for record in self:
            allowed = [label for flag, label in ((record.functional, "Functional"), (record.analytics, "Analytics"),
                                                 (record.marketing, "Marketing")) if flag]
            record.summary = ', '.join(allowed) or "Strictly necessary only"
