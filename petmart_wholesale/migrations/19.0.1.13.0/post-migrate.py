from odoo import SUPERUSER_ID, api

# Client corrections (November 2026). Brands are "noupdate" data: staff own them after install,
# so renames and removals on an existing database are done here.

# xml id: (new name, other names the same brand may have been typed under)
RENAME = {
    'brand_atlas_pet_food': ('Atlas', ['Atlas Pet Food']),
    'brand_noba_animal_co': ('Noba Animal Health (Canada Litter)', ['Noba Animal Co', 'Noba Animal Health']),
}

# taken off the brand list (archived: products and past orders keep their history)
REMOVE_XML_IDS = ['brand_fibre_cycle_breeder_celect', 'brand_wonderful_world_of_pets', 'brand_world_s_best_cat_litter']
REMOVE_NAMES = ['Fibre Cycle-Breeder Celect', 'Fibre Cycle-Breder Celect', 'Wonderful World of Pets', "World's Best Cat Litter"]

# duplicate spelling: its products move to the brand that stays
MERGE = {'Purelux': 'brand_pureluxe'}

COMPANY = {
    'name': 'Pets-Mart Ltd',
    'street': '3 Abiola Segun Ajayi St',
    'city': 'Victoria Island',
    'phone': '+234 803-305-9367',
    'email': 'info@PetsMartNigeria.com',
}


def _brands_named(env, names):
    Brand = env['petmart.brand'].with_context(active_test=False)
    brands = Brand
    for name in names:
        brands |= Brand.search([('name', '=ilike', name)])
    return brands


def _merge_into(keep, others):
    """Move the products of `others` to `keep`, then delete `others`."""
    others -= keep
    if not others:
        return
    products = keep.env['product.template'].with_context(active_test=False).search(
        [('petmart_brand_id', 'in', others.ids)])
    products.write({'petmart_brand_id': keep.id})
    others.unlink()


def _rename_brands(env):
    for xml_id, (name, old_names) in RENAME.items():
        brand = env.ref('petmart_wholesale.%s' % xml_id, raise_if_not_found=False)
        same = _brands_named(env, old_names + [name])
        keep = brand or same[:1]
        if not keep:
            continue
        _merge_into(keep, same)
        keep.write({'name': name, 'active': True})


def _remove_brands(env):
    brands = _brands_named(env, REMOVE_NAMES)
    for xml_id in REMOVE_XML_IDS:
        brands |= env.ref('petmart_wholesale.%s' % xml_id, raise_if_not_found=False) or brands.browse()
    brands.write({'active': False})
    for name, xml_id in MERGE.items():
        keep = env.ref('petmart_wholesale.%s' % xml_id, raise_if_not_found=False)
        if keep:
            _merge_into(keep, _brands_named(env, [name]))


def _company_details(env):
    """Shown on the Contact us page (the header's Help link) and on documents."""
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        return
    values = dict(COMPANY)
    nigeria = env.ref('base.ng', raise_if_not_found=False)
    if nigeria:
        values['country_id'] = nigeria.id
        lagos = env['res.country.state'].search([('country_id', '=', nigeria.id), ('name', '=ilike', 'lagos')], limit=1)
        if lagos:
            values['state_id'] = lagos.id
    company.write(values)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    _rename_brands(env)
    _remove_brands(env)
    _company_details(env)
