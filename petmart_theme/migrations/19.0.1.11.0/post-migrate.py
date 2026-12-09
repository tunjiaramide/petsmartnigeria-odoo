from odoo import SUPERUSER_ID, api

# Client corrections (December 2026, after go-live) to the shop listing (/shop):
# - the category strip above the products ("Dog, Cat, Bird, ...") is switched off: the header menu
#   already does this job, and it also listed stray categories made by product imports;
# - the "Tags" filter in the left column is switched off: with one tag per product it was far too long.
# Both are Odoo shop options, so this runs once; staff can switch them back on in the website editor
# (Shop page > Edit > Categories / Tags). Website-specific copies made by the editor are included.
VIEWS = ['website_sale.products_categories_top', 'website_sale.filter_products_tags']


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    env['ir.ui.view'].with_context(active_test=False).search([('key', 'in', VIEWS)]).write({'active': False})
