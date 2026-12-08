import re

from odoo import api, fields, models
from odoo.fields import Domain

# The six blocks of the Resource Center page (client's brief, Dec 2026)
RESOURCE_CATEGORIES = [
    ('catalogues', "Product Catalogues"),
    ('guides', "Product Information & Guides"),
    ('brands', "Brand Resources"),
    ('business', "Business & Retail Guides"),
    ('training', "Training & Education"),
    ('marketing', "Marketing & Promotional Materials"),
]
RESOURCE_TYPES = [
    ('catalogue', "Catalogue / Brochure"),
    ('guide', "Guide / Specification Sheet"),
    ('presentation', "Presentation"),
    ('video', "Video"),
    ('image', "Image / Graphic"),
    ('document', "Document"),
    ('link', "Website Link"),
]
TYPE_ICONS = {'catalogue': 'clipboard', 'guide': 'info', 'presentation': 'clipboard-check', 'video': 'chat',
              'image': 'paw', 'document': 'invoice', 'link': 'globe'}
PER_PAGE = 12


class PetmartResource(models.Model):
    """A document, video or link in the website's Resource Center (/resource-center).
    Staff add them under Website > Resource Center; only published ones are shown."""
    _name = 'petmart.resource'
    _description = 'Resource Center item'
    _order = 'sequence, create_date desc, id desc'

    name = fields.Char("Title", required=True)
    description = fields.Text("Short description")
    category = fields.Selection(RESOURCE_CATEGORIES, required=True, default='catalogues')
    resource_type = fields.Selection(RESOURCE_TYPES, string="Type", required=True, default='document')
    brand_id = fields.Many2one('petmart.brand', "Brand", ondelete='set null')
    product_category_id = fields.Many2one('product.public.category', "Product category", ondelete='set null')
    file = fields.Binary("File", attachment=True, help="PDF, image, Word, Excel or PowerPoint file.")
    file_name = fields.Char()
    url = fields.Char("Video or web link", help="YouTube/Vimeo video or the manufacturer's page. Used when there is no file.")
    restricted = fields.Boolean("Approved customers only",
                                help="Listed for everyone, but only approved wholesale customers can open or download it.")
    educational = fields.Boolean("Show the educational disclaimer", default=True,
                                 help="Adds the short 'general information only' disclaimer under this resource.")
    is_published = fields.Boolean("Published", default=True)
    sequence = fields.Integer(default=10)
    embed_url = fields.Char(compute='_compute_embed_url')

    @api.depends('url')
    def _compute_embed_url(self):
        for resource in self:
            url = resource.url or ''
            youtube = re.search(r'(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([\w-]{11})', url)
            vimeo = re.search(r'vimeo\.com/(?:video/)?(\d+)', url)
            if youtube:
                resource.embed_url = 'https://www.youtube-nocookie.com/embed/%s' % youtube.group(1)
            elif vimeo:
                resource.embed_url = 'https://player.vimeo.com/video/%s' % vimeo.group(1)
            else:
                resource.embed_url = False

    def _type_icon(self):
        return TYPE_ICONS.get(self.resource_type, 'invoice')

    @api.model
    def _website_library(self, params):
        """Search for the Resource Center page. params: request parameters
        (q, category, brand, pcat, type, page). Returns everything the template needs."""
        Resource = self.sudo()
        base = Domain('is_published', '=', True)
        domain = base
        q = (params.get('q') or '').strip()[:100]
        if q:
            domain &= Domain('name', 'ilike', q) | Domain('description', 'ilike', q) \
                | Domain('brand_id.name', 'ilike', q) | Domain('product_category_id.name', 'ilike', q)
        selected = {}
        for key, field, valid in (('category', 'category', dict(RESOURCE_CATEGORIES)),
                                  ('type', 'resource_type', dict(RESOURCE_TYPES))):
            if params.get(key) in valid:
                selected[key] = params[key]
                domain &= Domain(field, '=', params[key])
        for key, field in (('brand', 'brand_id'), ('pcat', 'product_category_id')):
            value = params.get(key) or ''
            if value.isdigit():
                selected[key] = int(value)
                domain &= Domain(field, '=', int(value))
        try:
            page = max(int(params.get('page') or 1), 1)
        except ValueError:
            page = 1
        published = Resource.search(base)
        total = Resource.search_count(domain)
        return {
            'resources': Resource.search(domain, limit=PER_PAGE * page),
            'total': total,
            'more': total > PER_PAGE * page,
            'page': page,
            'q': q,
            'selected': selected,
            'filtering': bool(q or selected),
            'any_published': bool(published),
            # filter choices: only values used by published resources
            'categories': [c for c in RESOURCE_CATEGORIES if c[0] in set(published.mapped('category'))],
            'types': [t for t in RESOURCE_TYPES if t[0] in set(published.mapped('resource_type'))],
            'brands': published.brand_id.sorted('name'),
            'pcats': published.product_category_id.sorted('name'),
        }
