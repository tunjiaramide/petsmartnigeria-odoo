import base64
import time
from datetime import timedelta
from urllib.parse import urlencode

from odoo import fields, http
from odoo.http import request

from odoo.addons.petmart_wholesale.models.enquiry import CONTACT_CATEGORIES, TECHNICAL_CATEGORIES

MAX_FILES = 3
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB each
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'pdf', 'doc', 'docx', 'xls', 'xlsx'}
MIN_FILL_SECONDS = 3          # faster than this is a robot
MAX_PER_IP_PER_HOUR = 5       # more than this from one address is flooding

FORMS = {
    # kind: (page the form lives on, categories, required fields)
    'contact': ('/contact-us', CONTACT_CATEGORIES,
                ['contact_name', 'business_name', 'email', 'phone', 'category', 'subject', 'message']),
    'technical': ('/technical-support', TECHNICAL_CATEGORIES,
                  ['business_name', 'contact_name', 'email', 'phone', 'category', 'message']),
}


class PetmartEnquiryController(http.Controller):

    def _back(self, page, **params):
        return request.redirect('%s?%s#pm-%s-form' % (
            page, urlencode(params), 'support' if page == '/technical-support' else 'enquiry'))

    @http.route('/petmart/enquiry', type='http', auth='public', website=True, methods=['POST'], sitemap=False)
    def enquiry_submit(self, **post):
        kind = post.get('kind') if post.get('kind') in FORMS else 'contact'
        page, categories, required = FORMS[kind]

        # Spam checks: hidden "website" field must stay empty, the form must not be sent
        # instantly, and one address may not flood the inbox. Robots get the normal
        # thank-you so they learn nothing.
        try:
            started = float(post.get('started') or 0)
        except ValueError:
            started = 0
        if post.get('website') or time.time() - started < MIN_FILL_SECONDS:
            return self._back(page, sent=kind)
        ip = request.httprequest.remote_addr
        Enquiry = request.env['petmart.enquiry'].sudo()
        if ip and Enquiry.search_count([
                ('ip_address', '=', ip), ('create_date', '>', fields.Datetime.now() - timedelta(hours=1))]) >= MAX_PER_IP_PER_HOUR:
            return self._back(page, error='busy')

        values = {name: (post.get(name) or '').strip() for name in
                  ['contact_name', 'business_name', 'email', 'phone', 'category', 'subject', 'reference', 'device', 'message']}
        if any(not values[name] for name in required) or values['category'] not in dict(categories) or '@' not in values['email']:
            return self._back(page, error='missing')
        if kind == 'contact' and not post.get('privacy_ack'):
            return self._back(page, error='privacy')

        files = [f for f in request.httprequest.files.getlist('attachments') if f and f.filename][:MAX_FILES]
        attachments = []
        for upload in files:
            data = upload.read()
            extension = upload.filename.rsplit('.', 1)[-1].lower() if '.' in upload.filename else ''
            if extension not in ALLOWED_EXTENSIONS or len(data) > MAX_FILE_SIZE:
                return self._back(page, error='file')
            attachments.append({'name': upload.filename, 'datas': base64.b64encode(data), 'mimetype': upload.mimetype})

        if kind == 'technical':
            values['subject'] = 'Technical support: %s' % Enquiry._category_label(values['category'])
        user = request.env.user
        enquiry = Enquiry.create(dict(
            values,
            kind=kind,
            privacy_ack=bool(post.get('privacy_ack')),
            ip_address=ip,
            partner_id=False if user._is_public() else user.partner_id.id,
        ))
        if attachments:
            enquiry.attachment_ids = request.env['ir.attachment'].sudo().create(
                [dict(a, res_model='petmart.enquiry', res_id=enquiry.id) for a in attachments])
        enquiry._send_emails()
        return self._back(page, sent=kind)

    @http.route('/contactus', type='http', auth='public', website=True, sitemap=False)
    def old_contact_page(self, **kw):
        """Odoo's own contact page is replaced by /contact-us (client's design, Dec 2026)."""
        return request.redirect('/contact-us', code=301)

    @http.route('/faqs', type='http', auth='public', website=True, sitemap=False)
    def faqs_alias(self, **kw):
        """The client's brief suggests /faqs; the page lives at /faq (footer link)."""
        return request.redirect('/faq', code=301)
