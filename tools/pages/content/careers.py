"""Company > Careers (/careers). Source: client's Corrections.docx (Dec 2026).
Client's design: simple, elite and professional; navy and white, minimal orange; a team photograph
(cropped from the client's design until the original photo is supplied). Vacancies are managed in Website > Careers > Vacancies and listed
live by petmart_wholesale.careers_vacancies; "Apply Now" / "Submit Your CV" open the application form
(/careers/apply), which emails the recruitment address and acknowledges the applicant."""
from kit import photo_hero, action_cards, icon_tiles, closing_band, icon

PAGE = dict(
    url='/careers',
    name='Careers',
    seo_title='Careers at PETS-MART | Pet Industry Jobs in Nigeria',
    description='Explore career opportunities at PETS-MART, a nationwide wholesale pet products distributor in Nigeria. Discover available vacancies and submit your career application.',
    page_class='pm-company pm-careers',
    body=photo_hero('Careers', 'Build Your Future with PETS-MART.',
                    'Grow your career. Make an impact. Be part of a growing pet industry.',
                    [('Company', None), ('Careers', None)],
                    [('View Current Vacancies', '#current-vacancies')],
                    'company/careers-team.jpg', 'Two PETS-MART team members in the warehouse')
    + '''<section class="container pm-kit-section">
            <div class="pm-careers-lead">
                <p>At PETS-MART, we believe that the success of our organization is driven by the quality, dedication and professionalism of our people.</p>
                <p>We are committed to building a team of talented, motivated and forward-thinking individuals who share our passion for excellence and the growth of the pet industry in Nigeria.</p>
            </div>
        </section>'''
    + icon_tiles('Why Work with Us?', [
        ('cap', 'Continuous learning and training'),
        ('users', 'Teamwork and collaboration'),
        ('bulb', 'Innovation and initiative'),
        ('shield', 'Accountability and integrity'),
        ('award', 'Excellence in customer service'),
    ], sub='We strive to create a professional working environment that encourages:')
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
    + action_cards([
        ('briefcase', 'Current Vacancies',
         '<p>Explore our current employment opportunities and apply for positions that match your qualifications, experience and career interests.</p>',
         'View Current Vacancies', '#current-vacancies'),
        ('cv', "Can't Find a Suitable Vacancy?",
         '<p>We welcome applications from qualified individuals interested in future employment opportunities with PETS-MART. Submit your CV and professional information for consideration when suitable opportunities become available.</p>',
         'Submit Your CV', '/careers/apply'),
    ])
    + '''<section class="container pm-kit-section" id="current-vacancies">
            <div class="pm-kit-heading"><h2>Open Positions</h2></div>
            <t t-call="petmart_wholesale.careers_vacancies"/>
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
