from odoo import http
from odoo.http import request


class PetmartDeals(http.Controller):

    @http.route('/deals', type='http', auth='public', website=True, sitemap=False)
    def deals(self, **kw):
        # short address for pages, emails and social posts; the category's own URL holds its id
        return request.redirect(request.website._petmart_category_url('cat_deals'))
