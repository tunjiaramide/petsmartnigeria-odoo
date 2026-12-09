from odoo import http
from odoo.http import request


class PetmartResourceCenter(http.Controller):
    """Files of the Resource Center (/resource-center). The page itself is a website page
    (petmart_theme); its library block is petmart_wholesale.resource_library."""

    @http.route('/resource-center/file/<int:resource_id>', type='http', auth='public', website=True, sitemap=False)
    def resource_file(self, resource_id, download=None, **kw):
        resource = request.env['petmart.resource'].sudo().browse(resource_id).exists()
        if not resource or not resource.is_published:
            raise request.not_found()
        if resource.restricted and not request.website._petmart_can_order():
            return request.redirect(request.website._petmart_unlock_url())
        if not resource.file:
            if resource.url:
                return request.redirect(resource.url, local=False)
            raise request.not_found()
        stream = request.env['ir.binary']._get_stream_from(resource, 'file', filename=resource.file_name or resource.name,
                                                           filename_field='file_name')
        return stream.get_response(as_attachment=bool(download))
