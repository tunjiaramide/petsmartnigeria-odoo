import base64

from odoo import fields, http
from odoo.exceptions import AccessError, MissingError
from odoo.http import content_disposition, request

from odoo.addons.sale.controllers.portal import CustomerPortal

MAX_FILES = 3
MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PROOFS = 10            # per order
PROOF_TYPES = [            # the file must really be one of these: (first bytes, extensions, type)
    (b'%PDF', ('pdf',), 'application/pdf'),
    (b'\x89PNG', ('png',), 'image/png'),
    (b'\xff\xd8\xff', ('jpg', 'jpeg'), 'image/jpeg'),
]


class PetmartBankTransfer(CustomerPortal):

    # Orders waiting for a bank transfer are listed under Orders, not Quotations
    def _prepare_quotations_domain(self, partner):
        return super()._prepare_quotations_domain(partner) + [('petmart_invoice_number', '=', False)]

    def _prepare_orders_domain(self, partner):
        return [
            ('partner_id', 'child_of', [partner.commercial_partner_id.id]),
            '|', ('state', '=', 'sale'), '&', ('state', '=', 'sent'), ('petmart_invoice_number', '!=', False),
        ]

    def _transfer_order(self, order_id, access_token):
        """The order, when this visitor may see it and it is paid by bank transfer; else None."""
        try:
            order = self._document_check_access('sale.order', order_id, access_token=access_token)
        except (AccessError, MissingError):
            return None
        return order if order._petmart_transfer_state() else None

    @http.route('/my/orders/<int:order_id>/invoice', type='http', auth='public', website=True, sitemap=False)
    def petmart_transfer_invoice(self, order_id, access_token=None, **kw):
        order = self._transfer_order(order_id, access_token)
        if not order:
            return request.redirect('/my')
        response = self._show_report(model=order, report_type='pdf', download=True,
                                     report_ref='petmart_wholesale.action_report_transfer_invoice')
        response.headers['Content-Disposition'] = content_disposition(f'Invoice {order.petmart_invoice_number}.pdf')
        return response

    @http.route('/my/orders/<int:order_id>/proof', type='http', auth='public', website=True, methods=['POST'], sitemap=False)
    def petmart_transfer_proof(self, order_id, access_token=None, **post):
        order = self._transfer_order(order_id, access_token)
        if not order:
            return request.redirect('/my')

        def back(result):
            return request.redirect(order.get_portal_url(query_string=f'&proof={result}', anchor='pm-transfer'))

        if order._petmart_transfer_state() not in ('awaiting', 'rejected') or len(order.petmart_proof_ids) >= MAX_PROOFS:
            return back('already')
        try:
            amount = float((post.get('amount') or '').replace(',', '').strip())
            paid_on = fields.Date.to_date(post.get('payment_date'))
        except ValueError:
            return back('missing')
        if not 0 < amount < 10 ** 12 or not paid_on:
            return back('missing')
        if paid_on > fields.Date.context_today(order):
            return back('date')

        uploads = [f for f in request.httprequest.files.getlist('proof') if f and f.filename]
        if not uploads or len(uploads) > MAX_FILES:
            return back('file')
        files = []
        for upload in uploads:
            data = upload.read(MAX_FILE_SIZE + 1)
            extension = upload.filename.rsplit('.', 1)[-1].lower()
            mimetype = next((m for start, exts, m in PROOF_TYPES if data.startswith(start) and extension in exts), None)
            if not mimetype or len(data) > MAX_FILE_SIZE:
                return back('file')
            files.append({'name': upload.filename, 'datas': base64.b64encode(data), 'mimetype': mimetype})

        proof = request.env['petmart.payment.proof'].sudo().create({
            'order_id': order.id,
            'amount': amount,
            'payment_date': paid_on,
            'payer_name': (post.get('payer_name') or '').strip()[:120],
            'note': (post.get('note') or '').strip()[:1000],
        })
        proof.attachment_ids = request.env['ir.attachment'].sudo().create(
            [dict(f, res_model='petmart.payment.proof', res_id=proof.id) for f in files])
        proof._send_received_emails()
        return back('sent')
