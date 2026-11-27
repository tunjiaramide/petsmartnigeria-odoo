from odoo import SUPERUSER_ID, api

# Client corrections (November 2026) to the shop category tree. Categories are "noupdate" data,
# so on an existing database they are changed here. Products are never deleted: a product in a
# removed category is moved up into the category above it (shown in the second column below).

# category to remove (with everything under it): category its products move to (None: no move)
REMOVE = {
    # Dog > Supplies
    'cat_dog_supplies_gifts_books': 'cat_dog_supplies',
    'cat_dog_supplies_memorials_keepsakes': 'cat_dog_supplies',
    'cat_dog_supplies_technology': 'cat_dog_supplies',
    # Dog > Treats
    'cat_dog_treats_bones_bully_sticks_natural_chews': 'cat_dog_treats',
    'cat_dog_treats_dehydrated_treats': 'cat_dog_treats',
    'cat_dog_treats_freeze_dried_treats': 'cat_dog_treats',
    'cat_dog_treats_jerky_treats': 'cat_dog_treats',
    'cat_dog_treats_rawhide_free_treats': 'cat_dog_treats',
    'cat_dog_treats_soft_chewy_treats': 'cat_dog_treats',
    'cat_dog_treats_veterinary_diet_treats': 'cat_dog_treats',
    # Cat > Supplies
    'cat_cat_supplies_gifts_books': 'cat_cat_supplies',
    'cat_cat_supplies_memorials_keepsakes': 'cat_cat_supplies',
    'cat_cat_supplies_technology': 'cat_cat_supplies',
    'cat_cat_supplies_wall_shelves': 'cat_cat_supplies',
    'cat_cat_supplies_window_perches': 'cat_cat_supplies',
    # Bird > Supplies
    'cat_bird_supplies_litter_nesting': 'cat_bird_supplies',
    # Fish > Supplies (its sub-categories are moved under Fish & Treats first, see migrate)
    'cat_fish_supplies': 'cat_fish_food_treats',
    # Pharmacy
    'cat_pharmacy_health_conditions_behaviour_anxiety': 'cat_pharmacy_health_conditions',
    'cat_pharmacy_medications_vaccines_antibiotics': 'cat_pharmacy_medications_vaccines',
    'cat_pharmacy_medications_vaccines_antifungal': 'cat_pharmacy_medications_vaccines',
    'cat_pharmacy_medications_vaccines_devices_supplies': 'cat_pharmacy_medications_vaccines',
    'cat_pharmacy_medications_vaccines_pain_relief': 'cat_pharmacy_medications_vaccines',
    # whole animals taken off the site (their products are unpublished first, see migrate)
    'cat_small_pet': None,
    'cat_reptile': None,
    'cat_horse': None,
}
ANIMALS_REMOVED = ['cat_small_pet', 'cat_reptile', 'cat_horse']

# the old combined categories become "Leashes"; Collars and Harnesses are new (data file)
RENAME = {
    'cat_dog_supplies_leashes_collars_harnesses': 'Leashes',
    'cat_cat_supplies_leashes_collars': 'Leashes',
    'cat_bird_food': 'Bird Food',
    'cat_fish_food_treats': 'Fish & Treats',
}

# new in the data file: a category staff already made by hand under the same parent is merged in
NEW = ['cat_dog_supplies_collars', 'cat_dog_supplies_harnesses', 'cat_cat_supplies_collars', 'cat_pharmacy_treatment_anti_itch']


def _ref(env, name):
    return env.ref('petmart_theme.%s' % name, raise_if_not_found=False)


def _remove(env, category, move_to):
    """Delete `category` and everything under it; its products go to `move_to` (if given)."""
    Category = env['product.public.category']
    tree = Category.search([('id', 'child_of', category.id)])
    if move_to:
        products = env['product.template'].with_context(active_test=False).search(
            [('public_categ_ids', 'in', tree.ids)])
        products.write({'public_categ_ids': [(4, move_to.id)]})
    tree.unlink()


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})

    # Bird > Food: one "Bird Food" category, no sub-categories (staff-made ones included)
    bird_food = _ref(env, 'cat_bird_food')
    if bird_food:
        for child in bird_food.child_id:
            _remove(env, child, bird_food)

    # Fish: Supplies' sub-categories (Aquariums, Filters, ...) move under Fish & Treats, after
    # Betta, Cichlid, ...; the empty Supplies group is then removed below
    fish_supplies, fish_treats = _ref(env, 'cat_fish_supplies'), _ref(env, 'cat_fish_food_treats')
    if fish_supplies and fish_treats:
        start = max(fish_treats.child_id.mapped('sequence') or [0]) + 1
        for offset, child in enumerate(fish_supplies.child_id.sorted(lambda c: (c.sequence, c.name))):
            child.write({'parent_id': fish_treats.id, 'sequence': start + offset})

    # Small Pet, Reptile, Horse: their products are unpublished, unless they are also
    # in a category that stays (then they stay on the site under that one)
    removed = env['product.public.category']
    for name in ANIMALS_REMOVED:
        animal = _ref(env, name)
        if animal:
            removed |= removed.search([('id', 'child_of', animal.id)])
    if removed:
        products = env['product.template'].with_context(active_test=False).search(
            [('public_categ_ids', 'in', removed.ids)])
        products.filtered(lambda p: not (p.public_categ_ids - removed)).write({'is_published': False})

    for name, target in REMOVE.items():
        category = _ref(env, name)
        if not category:
            continue
        move_to = _ref(env, target) if target else None
        if target and not move_to:
            move_to = category.parent_id  # target deleted by staff: keep products one level up
        _remove(env, category, move_to)

    for name, label in RENAME.items():
        category = _ref(env, name)
        if category:
            category.name = label

    for name in NEW:
        category = _ref(env, name)
        if not category:
            continue
        twins = env['product.public.category'].search([
            ('id', '!=', category.id), ('parent_id', '=', category.parent_id.id), ('name', '=ilike', category.name)])
        for twin in twins:
            _remove(env, twin, category)
