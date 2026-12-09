"""Company > Careers (/careers). Source: client's Corrections.docx (Dec 2026).
Client's design: simple, elite and professional; navy and white, minimal orange; a team photograph
(or any photo until one is supplied). Vacancies are managed in Website > Careers > Vacancies and listed
live by petmart_wholesale.careers_vacancies; "Apply Now" / "Submit Your CV" open the application form
(/careers/apply), which emails the recruitment address and acknowledges the applicant."""
from kit import banner, buttons, split_section, check_list, icon_tiles, closing_band, icon

PAGE = dict(
    url='/careers',
    name='Careers',
    seo_title='Careers at PETS-MART | Pet Industry Jobs in Nigeria',
    description='Explore career opportunities at PETS-MART, a nationwide wholesale pet products distributor in Nigeria. Discover available vacancies and submit your career application.',
    page_class='pm-company pm-careers',
    body=banner('Company', 'Careers', 'Build Your Future with PETS-MART',
                'Grow your career. Make an impact. Be part of a growing pet industry.',
                'user', [('Company', None), ('Careers', None)],
                extra=buttons([('View Current Vacancies', '#current-vacancies'), ('Submit Your CV', '/careers/apply', 'ghost')]))
    + '''<section class="container pm-kit-section">
            <div class="pm-careers-lead">
                <p>At PETS-MART, we believe that the success of our organization is driven by the quality, dedication and professionalism of our people.</p>
                <p>We are committed to building a team of talented, motivated and forward-thinking individuals who share our passion for excellence and the growth of the pet industry in Nigeria.</p>
            </div>
        </section>'''
    + split_section('Why Work with Us?',
                    '<p>We strive to create a professional working environment that encourages:</p>'
                    + check_list(['Continuous learning and training.', 'Teamwork and collaboration.', 'Innovation and initiative.',
                                  'Accountability and integrity.', 'Excellence in customer service.']),
                    'categories/pharmacy.jpg', 'PETS-MART veterinary professional with healthcare products')
    + icon_tiles('Explore Career Opportunities', [
        ('pill', 'Veterinary Medicine and Animal Health'),
        ('percent', 'Sales and Business Development'),
        ('box', 'Product Management and Marketing'),
        ('truck', 'Warehouse and Inventory Management'),
        ('cart', 'Procurement and Supply Chain Management'),
        ('invoice', 'Finance and Accounting'),
        ('headset', 'Customer Service and Administration'),
        ('globe', 'Information Technology and E-commerce'),
        ('shield', 'Regulatory Affairs and Compliance'),
    ], sub='We welcome qualified and motivated individuals across various areas of our business, including:')
    + '''<section class="container pm-kit-section" id="current-vacancies">
            <div class="pm-kit-heading"><h2>Current Vacancies</h2>
                <p>Explore our current employment opportunities and apply for positions that match your qualifications, experience and career interests.</p></div>
            <t t-call="petmart_wholesale.careers_vacancies"/>
        </section>'''
    + f'''<section class="container pm-kit-section">
            <div class="pm-careers-cv">
                <div class="pm-careers-cv__copy">
                    <h2>General Career Applications</h2>
                    <p><b>Can't find a suitable vacancy?</b></p>
                    <p>We welcome applications from qualified individuals interested in future employment opportunities with PETS-MART.</p>
                    <p>Submit your CV and professional information for consideration when suitable opportunities become available.</p>
                </div>
                {buttons([('Submit Your CV', '/careers/apply')])}
            </div>
        </section>'''
    + f'''<section class="container pm-kit-section">
            <div class="pm-mvs">
                <div class="pm-mv">{icon('clipboard-check', 'pm-mv__icon')}<h2>Our Recruitment Principles</h2>
                    <p>PETS-MART is committed to fair, professional and merit-based recruitment.</p>
                    <p>Employment decisions are based on relevant qualifications, experience, competence, professional conduct and organizational requirements.</p></div>
                <div class="pm-mv pm-mv--navy">{icon('alert', 'pm-mv__icon')}<h2>Recruitment Fraud Notice</h2>
                    <p>PETS-MART does not request payment from applicants at any stage of its recruitment process.</p>
                    <p>Applicants are advised to exercise caution regarding unauthorized recruitment advertisements or communications claiming to represent PETS-MART.</p></div>
            </div>
        </section>'''
    + closing_band('Grow with Us',
                   ['Join a team committed to professionalism, innovation and excellence in the Nigerian pet industry.'],
                   ['Your next career opportunity could begin here.'],
                   [('Explore Career Opportunities', '#current-vacancies', 'orange')],
                   '<b>PETS-MART — Where Pet Businesses Shop.</b>'),
)
