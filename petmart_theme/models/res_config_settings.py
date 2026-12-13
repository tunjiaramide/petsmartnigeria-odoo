from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    # Odoo keeps these links on the website but has no box for them in Settings;
    # the footer shows an icon for each one that is filled in (views/layout.xml)
    petmart_social_facebook = fields.Char('Facebook', related='website_id.social_facebook', readonly=False)
    petmart_social_instagram = fields.Char('Instagram', related='website_id.social_instagram', readonly=False)
    petmart_social_linkedin = fields.Char('LinkedIn', related='website_id.social_linkedin', readonly=False)
    petmart_social_youtube = fields.Char('YouTube', related='website_id.social_youtube', readonly=False)
    petmart_social_tiktok = fields.Char('TikTok', related='website_id.social_tiktok', readonly=False)
