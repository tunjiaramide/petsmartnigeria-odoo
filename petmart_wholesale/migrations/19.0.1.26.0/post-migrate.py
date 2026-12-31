from odoo import SUPERUSER_ID, api

from odoo.addons.petmart_wholesale.hooks import _set_bank_details


def migrate(cr, version):
    """The client's bank account for Wire Transfer."""
    _set_bank_details(api.Environment(cr, SUPERUSER_ID, {}))
