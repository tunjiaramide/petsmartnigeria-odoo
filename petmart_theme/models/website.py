import base64

from odoo import api, models
from odoo.tools import file_open

# Site identity, set by _petmart_setup_identity on install and on every module update, but only
# where the value is still Odoo's default, so anything staff change afterwards is kept.
SITE_NAME = 'PETS-MART'
HOME_SEO = {
    'website_meta_title': 'PETS-MART Nigeria | Wholesale Pet Products Distributor',
    'website_meta_description': 'Wholesale pet food, supplies and veterinary products for pet shops, vets and pet businesses '
                                'across Nigeria. Trusted global brands, nationwide delivery.',
    'website_meta_keywords': 'wholesale pet products Nigeria, pet food distributor Nigeria, pet supplies wholesale Lagos, '
                             'veterinary products Nigeria, B2B pet supplies, pet shop supplier Nigeria',
}
ODOO_DEFAULT_HOME_DESCRIPTION = 'This is the homepage of the website'

# Animals shown in the header mega menu, in this order (xml ids in data/categories.xml).
NAV_CATEGORIES = ('cat_dog', 'cat_cat', 'cat_bird', 'cat_fish', 'cat_pharmacy')


# Links behind the footer icons (Website > Configuration > Settings > Social Media).
SOCIAL_FIELDS = ('social_facebook', 'social_instagram', 'social_linkedin', 'social_youtube', 'social_tiktok')


class Website(models.Model):
    _inherit = 'website'

    def write(self, vals):
        # "www.facebook.com/..." typed without https:// would open as a page of our own site
        vals = dict(vals)
        for name in SOCIAL_FIELDS:
            link = (vals.get(name) or '').strip()
            if link and '://' not in link:
                vals[name] = 'https://' + link.lstrip('/')
        return super().write(vals)

    def _petmart_category_url(self, name):
        """Shop URL of one of the theme's categories (e.g. 'cat_dog').

        Staff can delete a category in the back end; the header, footer and
        homepage must keep working, so a missing one falls back to the shop."""
        category = self.env.ref('petmart_theme.%s' % name, raise_if_not_found=False)
        if not category:
            return '/shop'
        return '/shop/category/%s' % self.env['ir.http']._slug(category.sudo())

    def _petmart_nav_categories(self):
        """Top-level categories of the header mega menu. Their groups and
        sub-categories are read from the category tree, so staff edits show up
        in the menu without a code change."""
        categories = self.env['product.public.category'].sudo()
        for name in NAV_CATEGORIES:
            category = self.env.ref('petmart_theme.%s' % name, raise_if_not_found=False)
            if category:
                categories |= category.sudo()
        return categories

    @api.model
    def _petmart_setup_identity(self):
        """Favicon, website name and homepage SEO. A data <record> on website.default_website only
        works on a fresh install: Odoo marks that record "noupdate", so module updates skip it (this
        is why the live site kept Odoo's favicon). This runs on every update instead, and only
        replaces values that are still Odoo's defaults."""
        with file_open('web/static/img/favicon.ico', 'rb') as f:
            odoo_favicon = f.read()
        with file_open('petmart_theme/static/src/img/brand/favicon.png', 'rb') as f:
            our_favicon = base64.b64encode(f.read())
        for website in self.sudo().search([]):
            if not website.favicon or base64.b64decode(website.favicon) == odoo_favicon:
                website.favicon = our_favicon
            if website.name in ('My Website', 'My Website 1', False):
                website.name = SITE_NAME
        pages = self.env['website.page'].sudo().with_context(active_test=False).search([('url', '=', '/')])
        for page in pages:
            if not page.website_meta_title and page.website_meta_description in (False, '', ODOO_DEFAULT_HOME_DESCRIPTION):
                page.write(HOME_SEO)
