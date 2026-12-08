import base64
import time
from datetime import timedelta
from urllib.parse import urlencode

from odoo import fields, http
from odoo.http import request

from odoo.addons.petmart_wholesale.models.careers import CAREER_AREAS

MAX_CV_SIZE = 5 * 1024 * 1024   # client's brief: 5 MB
CV_TYPES = {                    # client's brief: PDF and DOCX; the file must really be one
    'pdf': (b'%PDF', 'application/pdf'),
    'docx': (b'PK\x03\x04', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'),
}
MIN_FILL_SECONDS = 5
MAX_PER_IP_PER_HOUR = 5
FIELDS = ['applicant_name', 'email', 'phone', 'location', 'qualification', 'experience_years', 'linkedin', 'cover_letter']
REQUIRED = ['applicant_name', 'email', 'phone']


class PetmartCareers(http.Controller):

    def _vacancy(self, vacancy_id):
        """An open vacancy, or None (unpublished, expired or unknown)."""
        try:
            vacancy = request.env['petmart.vacancy'].sudo().browse(int(vacancy_id)).exists()
        except (TypeError, ValueError):
            return None
        return vacancy if vacancy and vacancy.is_open else None

    @http.route('/careers/<string:slug>', type='http', auth='public', website=True, sitemap=False)
    def vacancy_page(self, slug, **kw):
        # "/careers/<title>-<id>"; vacancies are not readable by visitors, so read them here
        vacancy = self._vacancy(slug.rsplit('-', 1)[-1])
        if not vacancy:
            # expired, unpublished or unknown: back to the list rather than a dead page
            return request.redirect('/careers#current-vacancies')
        if slug != request.env['ir.http']._slug(vacancy).lstrip('/'):
            return request.redirect(vacancy.website_url, code=301)
        return request.render('petmart_wholesale.vacancy_page', {'vacancy': vacancy, 'main_object': vacancy})

    @http.route(['/careers/apply', '/careers/apply/<int:vacancy_id>'], type='http', auth='public', website=True, sitemap=False)
    def apply_form(self, vacancy_id=None, error=None, **kw):
        vacancy = self._vacancy(vacancy_id) if vacancy_id else None
        if vacancy_id and not vacancy:
            return request.redirect('/careers/apply')
        return request.render('petmart_wholesale.application_page', {
            'vacancy': vacancy,
            'areas': CAREER_AREAS,
            'error': error,
            'started': int(time.time()),
        })

    @http.route('/careers/apply/submit', type='http', auth='public', website=True, methods=['POST'], sitemap=False)
    def apply_submit(self, **post):
        vacancy = self._vacancy(post.get('vacancy_id')) if post.get('vacancy_id') else None
        back = '/careers/apply' + (f'/{vacancy.id}' if vacancy else '')

        def fail(code):
            return request.redirect(f'{back}?{urlencode({"error": code})}#pm-apply-form')

        # Spam checks (as on the Contact Us form): hidden "website" field must stay empty, the form
        # must not be sent instantly, one address may not flood the inbox. Robots get the normal
        # thank-you page so they learn nothing.
        try:
            started = float(post.get('started') or 0)
        except ValueError:
            started = 0
        if post.get('website') or time.time() - started < MIN_FILL_SECONDS:
            return request.redirect('/careers/thank-you')
        ip = request.httprequest.remote_addr
        Application = request.env['petmart.job.application'].sudo()
        if ip and Application.search_count([
                ('ip_address', '=', ip), ('create_date', '>', fields.Datetime.now() - timedelta(hours=1))]) >= MAX_PER_IP_PER_HOUR:
            return fail('busy')

        values = {name: (post.get(name) or '').strip()[:2000 if name == 'cover_letter' else 200] for name in FIELDS}
        area = post.get('area') if post.get('area') in dict(CAREER_AREAS) else False
        if any(not values[name] for name in REQUIRED) or '@' not in values['email'] or (not vacancy and not area):
            return fail('missing')
        if not post.get('privacy_ack'):
            return fail('privacy')

        upload = request.httprequest.files.get('cv')
        if not upload or not upload.filename:
            return fail('cv')
        data = upload.read(MAX_CV_SIZE + 1)
        extension = upload.filename.rsplit('.', 1)[-1].lower() if '.' in upload.filename else ''
        if len(data) > MAX_CV_SIZE:
            return fail('size')
        if extension not in CV_TYPES or not data.startswith(CV_TYPES[extension][0]):
            return fail('type')

        privacy = request.env['petmart.policy.version'].sudo()._current_versions(['privacy'])
        application = Application.create(dict(
            values,
            vacancy_id=vacancy.id if vacancy else False,
            area=area or (vacancy.area if vacancy else False),
            cv=base64.b64encode(data),
            cv_filename=upload.filename[-120:],
            privacy_accepted=True,
            privacy_version=privacy.version if privacy else False,
            keep_for_future=bool(post.get('keep_for_future')),
            ip_address=ip,
        ))
        application._send_emails()
        return request.redirect('/careers/thank-you')

    @http.route('/careers/thank-you', type='http', auth='public', website=True, sitemap=False)
    def thank_you(self, **kw):
        return request.render('petmart_wholesale.application_thanks_page')
