import json

from odoo import api, fields, models, tools
from markupsafe import Markup

# Client's short disclaimers (Website & Newsletter Disclaimer brief, Dec 2026)
NEWSLETTER_DISCLAIMER = (
    "Information provided in this newsletter is intended for general informational, educational and promotional "
    "purposes only and does not constitute professional veterinary, medical, nutritional or business advice. "
    "Product information, pricing, promotions and availability may change without prior notice. PETS-MART does not "
    "guarantee the accuracy, completeness or specific outcomes associated with the information provided. Users are "
    "encouraged to independently verify information and seek appropriate professional guidance."
)


class BlogBlog(models.Model):
    _inherit = 'blog.blog'

    @api.model
    def _petmart_setup_blog(self):
        """Give the blog created by the Blog app its PETS-MART name and cover photo, unless staff
        already changed them."""
        blog = self.env.ref('website_blog.blog_blog_1', raise_if_not_found=False)
        if not blog:
            return
        if blog.name == 'Our blog':
            blog.write({
                'name': 'PETS-MART Blog',
                'subtitle': 'Product knowledge, pet care insights and business tips for pet retailers across Nigeria.',
            })
        if 'website_blog/static/src/img/cover_5.jpg' in (blog.cover_properties or ''):
            blog.cover_properties = json.dumps({
                'background-image': "url('/petmart_theme/static/src/img/banners/cta-collie.jpg')",
                'resize_class': 'o_record_has_cover o_half_screen_height',
                'opacity': '0.55',
            })


class BlogPost(models.Model):
    _inherit = 'blog.post'

    petmart_disclaimer = fields.Boolean(
        "Show the educational disclaimer", default=True,
        help="Adds the short 'general information only' disclaimer, with a link to the full Website & Newsletter "
             "Disclaimer, under the article. Keep it on for educational, veterinary, product and informational posts.")


class MailMail(models.Model):
    _inherit = 'mail.mail'

    def _prepare_outgoing_body(self):
        """Every Email Marketing mailing (newsletter) ends with the client's short disclaimer."""
        body = super()._prepare_outgoing_body()
        if body and self.mailing_id and self.mailing_id.mailing_type == 'mail':
            base_url = self.mailing_id.get_base_url()
            disclaimer = Markup(
                '<div style="max-width:600px;margin:24px auto 0;padding:12px 16px;border-top:1px solid #e1e8f5;'
                'font-family:Arial,sans-serif;font-size:11px;line-height:1.5;color:#5d6b8a;text-align:left;">'
                '<b>Disclaimer:</b> %s <a href="%s/website-newsletter-disclaimer" style="color:#1a47b8;">'
                'Read our full Website &amp; Newsletter Disclaimer.</a></div>'
            ) % (NEWSLETTER_DISCLAIMER, base_url)
            body = tools.mail.append_content_to_html(body, disclaimer, plaintext=False)
        return body
