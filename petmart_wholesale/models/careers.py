from odoo import api, fields, models

from odoo.addons.petmart_wholesale.models.enquiry import DEFAULT_TO

# Client's Careers brief (Dec 2026): vacancies published from the backend in a standard format,
# individual job pages, expired vacancies removed automatically, one application form for
# "Apply Now" and "Submit Your CV", automatic acknowledgement, applications kept privately.
EMPLOYMENT_TYPES = [
    ('full_time', "Full-time"),
    ('part_time', "Part-time"),
    ('contract', "Contract"),
    ('internship', "Internship"),
]
CAREER_AREAS = [
    ('vet', "Veterinary Medicine and Animal Health"),
    ('sales', "Sales and Business Development"),
    ('marketing', "Product Management and Marketing"),
    ('warehouse', "Warehouse and Inventory Management"),
    ('procurement', "Procurement and Supply Chain Management"),
    ('finance', "Finance and Accounting"),
    ('service', "Customer Service and Administration"),
    ('it', "Information Technology and E-commerce"),
    ('regulatory', "Regulatory Affairs and Compliance"),
    ('other', "Other"),
]


class PetmartVacancy(models.Model):
    _name = 'petmart.vacancy'
    _description = 'Job vacancy'
    _inherit = ['website.seo.metadata']
    _order = 'is_published desc, deadline, id desc'

    name = fields.Char("Job title", required=True)
    area = fields.Selection(CAREER_AREAS, "Career area")
    location = fields.Char(required=True, default="Lagos, Nigeria")
    employment_type = fields.Selection(EMPLOYMENT_TYPES, required=True, default='full_time')
    summary = fields.Text("Short summary", help="One or two sentences shown in the vacancy list on /careers.")
    description = fields.Html("Job description", sanitize_style=True)
    responsibilities = fields.Html(sanitize_style=True)
    qualifications = fields.Html(sanitize_style=True)
    experience = fields.Char("Experience required", help="e.g. Minimum 3 years in pharmaceutical or FMCG sales.")
    deadline = fields.Date("Application deadline",
                           help="The vacancy leaves the website automatically after this day.")
    is_published = fields.Boolean("Published on the website", copy=False)
    is_open = fields.Boolean("Open", compute='_compute_is_open', search='_search_is_open',
                             help="Published and the deadline has not passed.")
    application_ids = fields.One2many('petmart.job.application', 'vacancy_id', "Applications")
    application_count = fields.Integer(compute='_compute_application_count')
    website_url = fields.Char(compute='_compute_website_url')

    @api.depends('is_published', 'deadline')
    def _compute_is_open(self):
        today = fields.Date.context_today(self)
        for vacancy in self:
            vacancy.is_open = vacancy.is_published and (not vacancy.deadline or vacancy.deadline >= today)

    def _search_is_open(self, operator, value):
        if operator not in ('=', '!=') or not isinstance(value, bool):
            return NotImplemented
        today = fields.Date.context_today(self)
        domain = ['&', ('is_published', '=', True), '|', ('deadline', '=', False), ('deadline', '>=', today)]
        return domain if (operator == '=') == value else ['!'] + domain

    def _compute_application_count(self):
        counts = dict(self.env['petmart.job.application']._read_group(
            [('vacancy_id', 'in', self.ids)], ['vacancy_id'], ['__count']))
        for vacancy in self:
            vacancy.application_count = counts.get(vacancy, 0)

    def _compute_website_url(self):
        for vacancy in self:
            vacancy.website_url = f"/careers/{self.env['ir.http']._slug(vacancy)}" if vacancy.id else False

    @api.model
    def _open_vacancies(self):
        return self.sudo().search([('is_open', '=', True)])

    @api.model
    def _cron_unpublish_expired(self):
        """Daily: take vacancies whose deadline has passed off the website (the listing already hides them)."""
        today = fields.Date.context_today(self)
        self.search([('is_published', '=', True), ('deadline', '<', today)]).write({'is_published': False})

    def action_toggle_published(self):
        for vacancy in self:
            vacancy.is_published = not vacancy.is_published

    def action_view_applications(self):
        self.ensure_one()
        action = self.env['ir.actions.act_window']._for_xml_id('petmart_wholesale.petmart_job_application_action')
        action.update(domain=[('vacancy_id', '=', self.id)], context={'default_vacancy_id': self.id})
        return action

    def action_open_website(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_url', 'url': self.website_url, 'target': 'new'}

    def employment_type_label(self):
        return dict(EMPLOYMENT_TYPES).get(self.employment_type, '')


class PetmartJobApplication(models.Model):
    """An application sent from the Careers form: for a vacancy, or a general CV (no vacancy).
    Each one emails the recruitment address (Settings > Technical > System Parameters,
    key petmart.careers_email, default info@petsmartnigeria.com) with the CV attached and sends
    the applicant the client's acknowledgement. Only administrators and the "Careers" role see them."""
    _name = 'petmart.job.application'
    _description = 'Job application'
    _inherit = ['mail.thread']
    _order = 'create_date desc, id desc'
    _rec_name = 'applicant_name'

    vacancy_id = fields.Many2one('petmart.vacancy', "Vacancy", ondelete='set null', tracking=True,
                                 help="Empty for a general CV submission.")
    area = fields.Selection(CAREER_AREAS, "Area of interest")
    applicant_name = fields.Char("Full name", required=True)
    email = fields.Char(required=True)
    phone = fields.Char("Telephone / WhatsApp", required=True)
    location = fields.Char("Current location (city, state)")
    qualification = fields.Char("Highest qualification")
    experience_years = fields.Char("Years of relevant experience")
    linkedin = fields.Char("LinkedIn profile")
    cover_letter = fields.Text("Cover letter / message")
    cv = fields.Binary("CV", attachment=True, required=True)
    cv_filename = fields.Char("CV file name")
    privacy_accepted = fields.Boolean("Privacy Policy accepted", readonly=True)
    privacy_version = fields.Char("Privacy Policy version", readonly=True)
    keep_for_future = fields.Boolean("May be kept for future vacancies", readonly=True,
                                     help="The applicant agreed that the application may be kept for future vacancies. "
                                          "Without this consent, delete the application once this recruitment is finished.")
    ip_address = fields.Char("Sent from (IP)", readonly=True)
    state = fields.Selection([('new', "New"), ('review', "Under review"), ('shortlisted', "Shortlisted"),
                              ('closed', "Not selected / closed")], default='new', required=True, tracking=True)
    notify_email = fields.Char(compute='_compute_notify_email')
    position_label = fields.Char("Position", compute='_compute_position_label')

    def _compute_notify_email(self):
        address = self.env['ir.config_parameter'].sudo().get_param('petmart.careers_email') or DEFAULT_TO
        for application in self:
            application.notify_email = address

    @api.depends('vacancy_id', 'area')
    def _compute_position_label(self):
        areas = dict(CAREER_AREAS)
        for application in self:
            application.position_label = application.vacancy_id.name or (
                "General application" + (f" ({areas[application.area]})" if application.area else ""))

    def _send_emails(self):
        notify = self.env.ref('petmart_wholesale.mail_application_notify')
        thanks = self.env.ref('petmart_wholesale.mail_application_thanks')
        for application in self:
            cv = self.env['ir.attachment'].sudo().search([
                ('res_model', '=', self._name), ('res_id', '=', application.id), ('res_field', '=', 'cv')], limit=1)
            if cv:
                # a copy for the email; the stored CV stays private to the application
                cv = cv.copy({'res_field': False, 'name': application.cv_filename or cv.name})
            notify.send_mail(application.id, email_values={'attachment_ids': [(6, 0, cv.ids)]})
            thanks.send_mail(application.id)

    def action_review(self):
        self.state = 'review'

    def action_shortlist(self):
        self.state = 'shortlisted'

    def action_close(self):
        self.state = 'closed'
