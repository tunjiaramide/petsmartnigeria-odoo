# Brands added in data/brands.xml in this version. Staff may already have typed one of them in
# Brands; creating it again would break the "brand already exists" rule and stop the update.
# A brand with the same name is adopted instead, so the data file leaves it alone.
NEW_BRANDS = {
    'brand_fluracare': 'Fluracare',
    'brand_spektrum_cat_litter': 'Spektrum Cat Litter',
    'brand_spektrum_dewormer': 'Spektrum Dewormer',
    'brand_the_animal_health_company': 'The Animal Health Company',
}


def migrate(cr, version):
    for xml_id, name in NEW_BRANDS.items():
        cr.execute("SELECT 1 FROM ir_model_data WHERE module = 'petmart_wholesale' AND name = %s", [xml_id])
        if cr.fetchone():
            continue
        cr.execute("SELECT id FROM petmart_brand WHERE lower(trim(name)) = lower(%s) ORDER BY id LIMIT 1", [name])
        row = cr.fetchone()
        if row:
            cr.execute("""
                INSERT INTO ir_model_data (module, name, model, res_id, noupdate)
                VALUES ('petmart_wholesale', %s, 'petmart.brand', %s, true)
            """, [xml_id, row[0]])
