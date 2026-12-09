import re
from datetime import timedelta

from odoo import fields
from odoo.http import Controller, request, route

MAX_PER_HOUR = 30  # per IP address: a real visitor changes their choice a few times at most


class PetmartCookieConsent(Controller):

    @route('/petmart/cookie-consent', type='jsonrpc', auth='public', website=True, methods=['POST'], sitemap=False)
    def cookie_consent(self, consent_id=None, action=None, functional=False, analytics=False, marketing=False, **kw):
        """Store the visitor's cookie choice (petmart_wholesale cookie_consent.js)."""
        if not isinstance(consent_id, str) or not re.fullmatch(r'[A-Za-z0-9-]{8,64}', consent_id):
            return {'ok': False}
        if action not in ('accept_all', 'reject', 'custom'):
            return {'ok': False}
        Consent = request.env['petmart.cookie.consent'].sudo()
        ip = request.httprequest.remote_addr
        since = fields.Datetime.now() - timedelta(hours=1)
        if Consent.search_count([('ip_address', '=', ip), ('create_date', '>=', since)]) >= MAX_PER_HOUR:
            return {'ok': False}
        user = request.env.user
        Consent.create({
            'consent_id': consent_id,
            'action': action,
            'functional': functional is True,
            'analytics': analytics is True,
            'marketing': marketing is True,
            'policy_version_id': request.env['petmart.policy.version']._current_versions(['cookie']).id or False,
            'user_id': False if user._is_public() else user.id,
            'ip_address': ip,
            'user_agent': (request.httprequest.user_agent.string or '')[:250],
        })
        return {'ok': True}
