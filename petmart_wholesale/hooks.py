import re

from odoo import SUPERUSER_ID, api


def _rename_delivery_method(env):
    """PETSMART charges for goods only; staff price delivery after the order and send it to the
    customer. Odoo's free delivery method stays (checkout needs one) but no longer reads as free."""
    carrier = env.ref('delivery.free_delivery_carrier', raise_if_not_found=False)
    if carrier:
        carrier.name = 'Delivery fee to be confirmed by PETS-MART'


COMPANY_DETAILS = {
    'name': 'Pets-Mart Ltd',
    'street': '3 Abiola Segun Ajayi St',
    'city': 'Victoria Island',
    'phone': '+234 803-305-9367',
    'email': 'info@PetsMartNigeria.com',
}


def _set_company_details(env):
    """Name, address, phone and email of the company: shown on the Contact us page (the
    header's Help link) and on invoices and other documents."""
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        return
    values = dict(COMPANY_DETAILS)
    nigeria = env.ref('base.ng', raise_if_not_found=False)
    if nigeria:
        values['country_id'] = nigeria.id
        lagos = env['res.country.state'].search([('country_id', '=', nigeria.id), ('name', '=ilike', 'lagos')], limit=1)
        if lagos:
            values['state_id'] = lagos.id
    company.write(values)


BANK_DETAILS = """<p><b>Bank:</b> Fidelity Bank<br>
<b>Account name:</b> PETS-MART LTD<br>
<b>Account number:</b> 5620152536</p>"""


def _set_bank_details(env):
    """Bank account shown to customers who pay by bank transfer (order page and invoice).
    Left alone when staff already entered an account number. Does not switch the provider on."""
    provider = env.ref('payment.payment_provider_transfer', raise_if_not_found=False)
    if provider and not re.search(r'\d{10}', re.sub(r'[\s-]', '', provider.pending_msg or '')):
        provider.pending_msg = BANK_DETAILS


def post_init_hook(env):
    """One-time shop configuration for a wholesale (B2B) site."""
    # Anyone can browse the catalogue; prices and ordering are unlocked per customer on approval
    # (see website._petmart_can_order). Visitors can register themselves.
    env['website'].search([]).write({'ecommerce_access': 'everyone', 'auth_signup_uninvited': 'b2c'})

    # Lots / expiration dates and lot numbers on delivery slips (stock + product_expiry).
    settings = env['res.config.settings'].create({
        'group_stock_production_lot': True,
        'group_lot_on_delivery_slip': True,
        # product sizes (variants): shows the Attributes & Variants tab on the product form
        'group_product_variant': True,
    })
    settings.execute()

    # No overselling on products that existed before this module was installed.
    env['product.template'].with_context(active_test=False).search([]).write({'allow_out_of_stock_order': False})

    _rename_delivery_method(env)
    _set_company_details(env)
    _set_bank_details(env)
