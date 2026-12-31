from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    """Bugalugs and Animology logos, and the Gemon logo the previous update did not set."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    env['petmart.brand']._petmart_fill_logos()
