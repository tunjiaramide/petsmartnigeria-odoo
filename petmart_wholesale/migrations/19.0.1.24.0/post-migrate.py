from odoo import SUPERUSER_ID, api

OLD_CARRIER_NAMES = ('Delivery (cost sent to you after ordering)',)


def migrate(cr, version):
    """Client corrections, December 2026: supplied brand logos, and the delivery line reads as in the FAQ."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    env['petmart.brand']._petmart_fill_logos()
    carrier = env.ref('delivery.free_delivery_carrier', raise_if_not_found=False)
    if carrier and carrier.name in OLD_CARRIER_NAMES:
        carrier.name = 'Delivery fee to be confirmed by PETS-MART'
