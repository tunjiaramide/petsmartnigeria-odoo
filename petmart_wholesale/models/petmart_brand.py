from odoo import api, fields, models
from odoo.tools.misc import file_open
import base64

# The client's Our Brands page (Dec 2026): 7 international and 4 proprietary brands, in their order.
# (brand name as in the brand list, group, logo file under static/src/img/brands or None)
SHOWCASE = [
    ('Royal Canin', 'international', 'royal-canin.png'),
    ('Boreal', 'international', 'boreal.png'),
    ('Gemon', 'international', 'gemon.png'),
    ("Leo's", 'international', 'leos.png'),
    ('FM Brown', 'international', 'fm-browns.png'),
    ('Bugalugs', 'international', 'bugalugs.png'),
    ('Animology', 'international', 'animology.png'),
    ('Primoscience', 'proprietary', 'primoscience.png'),
    ('Spektrum Cat Litter', 'proprietary', 'spektrum.png'),
    ('Fluracare', 'proprietary', 'fluracare.png'),
    ('Nutroplan', 'proprietary', 'nutroplan.png'),
]


class PetmartBrand(models.Model):
    _name = 'petmart.brand'
    _description = 'Product brand'
    _order = 'name'

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
    product_ids = fields.One2many('product.template', 'petmart_brand_id', string='Products')
    product_count = fields.Integer(compute='_compute_product_count')
    logo = fields.Image(max_width=800, max_height=400,
                        help="Original logo (PNG or JPG, ideally on a white or transparent background). Shown on the Our Brands page.")
    showcase = fields.Selection([('international', 'International brands'), ('proprietary', 'Proprietary brands')],
                                string='Our Brands page',
                                help="Show this brand's logo on the Our Brands page (/our-brands), in this row. Leave empty to hide it there.")
    showcase_sequence = fields.Integer('Order on Our Brands', default=10,
                                       help="Position in its row on the Our Brands page (lowest first).")

    _name_uniq = models.Constraint('unique (name)', "This brand already exists.")

    def _compute_product_count(self):
        counts = dict(self.env['product.template']._read_group(
            [('petmart_brand_id', 'in', self.ids)], ['petmart_brand_id'], ['__count']))
        for brand in self:
            brand.product_count = counts.get(brand, 0)

    @api.model
    def _petmart_setup_showcase(self):
        """Put the client's brands on the Our Brands page. Only fills what is still empty, so staff
        changes (other brands, order, logos) are kept on later updates."""
        if self.with_context(active_test=False).search_count([('showcase', '!=', False)]):
            return
        for sequence, (name, group, logo) in enumerate(SHOWCASE, 1):
            brand = self.with_context(active_test=False).search([('name', '=ilike', name)], limit=1) \
                or self.create({'name': name})
            values = {'showcase': group, 'showcase_sequence': sequence, 'active': True}
            if logo and not brand.logo:
                with file_open(f'petmart_wholesale/static/src/img/brands/{logo}', 'rb') as f:
                    values['logo'] = base64.b64encode(f.read())
            brand.write(values)

    @api.model
    def _petmart_fill_logos(self):
        """Add the supplied logos to showcase brands that have none (called once, by migrations)."""
        for name, _group, logo in SHOWCASE:
            # every spelling (GEMON, Gemon): the one on the page is not always the first found
            brands = self.with_context(active_test=False).search([('name', '=ilike', name)]).filtered(lambda b: not b.logo)
            if logo and brands:
                with file_open(f'petmart_wholesale/static/src/img/brands/{logo}', 'rb') as f:
                    brands.write({'logo': base64.b64encode(f.read())})
