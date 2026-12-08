"""Legal & Policies > Legal Notices (/legal-notices). Source: client's Corrections.docx (Dec 2026).
Client's design: single-column accordion, all sections closed, navy / white / subtle grey, no decorative
graphics, print, administrator-editable. No acknowledgement checkbox needed for this page."""
from kit import banner, legal_body, legal_dates

SECTIONS = [
    ('Website Ownership and Operation',
     '<p>www.petsmartnigeria.com is owned and operated by PETS-MART LTD, a company registered in the Federal Republic of Nigeria.</p><p>PETS-MART operates an exclusive business-to-business (B2B) wholesale platform for the distribution of pet food, veterinary products, pet care products and related supplies.</p>'),
    ('Corporate Information',
     '<ul><li>Registered Company Name: PETS-MART LTD</li><li>Trading Name: PETS-MART</li><li>Country of Registration: Nigeria</li><li>Website: www.petsmartnigeria.com</li><li>Email: <a href="mailto:info@petsmartnigeria.com">info@petsmartnigeria.com</a></li><li>Telephone: <a href="tel:+2348033059367">+234 803-305-9367</a></li></ul>'),
    ('Business-to-Business Platform',
     '<p>This website is exclusively intended for legitimate businesses, veterinary establishments, pet retailers, breeders, distributors and other approved commercial customers.</p><p>Access to wholesale purchasing facilities is subject to account registration, verification and approval by PETS-MART.</p>'),
    ('Copyright and Intellectual Property',
     '<p>Website content, including text, graphics, photographs, designs, logos, product images, documents, catalogues, layouts, videos, marketing materials and other digital assets, is either owned by PETS-MART or sourced from manufacturers, suppliers, brand owners, business partners and other third-party rights holders.</p><p>All third-party materials remain the intellectual property of their respective owners. Their use on this website does not constitute a transfer of ownership or intellectual property rights to PETS-MART.</p><p>Unauthorized reproduction, modification, distribution, publication or commercial exploitation of protected content is prohibited without prior written authorization from the respective rights holder.</p><p>The availability of such materials on this website does not automatically grant customers or other third parties permission to reproduce, distribute or use them for commercial purposes.</p>'),
    ('Trademarks and Third-Party Brands',
     '<p>Third-party trademarks, brand names, logos, product packaging and associated intellectual property displayed on this website remain the property of their respective owners.</p><p>Their appearance on this website does not imply ownership of those trademarks by PETS-MART.</p>'),
    ('Product Information Disclaimer',
     '<p>PETS-MART makes reasonable efforts to ensure that product descriptions, specifications, ingredients, nutritional information, images and other product-related information are accurate.</p><p>Manufacturers may modify product formulations, packaging, specifications and labeling without prior notice.</p><p>Customers are responsible for reviewing the actual product packaging, manufacturer instructions and relevant documentation before use or resale.</p>'),
    ('Veterinary and Educational Disclaimer',
     '<p>Information provided on this website, including articles, product guides, training materials and educational resources, is intended for general informational and educational purposes only.</p><p>Such information does not constitute individualized veterinary, medical, nutritional, legal or other professional advice.</p><p>Customers should consult appropriately qualified professionals where necessary. Veterinary products must be used in accordance with approved labelling, professional guidance and relevant regulatory requirements.</p>'),
    ('Regulatory Compliance',
     '<p>PETS-MART conducts its business in accordance with relevant Nigerian regulatory requirements.</p><p>Customers are independently responsible for obtaining and maintaining any licences, permits, professional registrations or authorizations required for the purchase, storage, distribution, prescription, administration or resale of regulated products.</p>'),
    ('Accuracy and Availability of Information',
     '<p>Although reasonable efforts are made to maintain accurate and up-to-date website information, PETS-MART does not warrant that all information will always be complete, current, accurate or free from errors.</p><p>PETS-MART reserves the right to correct errors, update information, amend inaccuracies, and modify or remove website content at any time without prior notice.</p>'),
    ('External Links and Third-Party Content',
     '<p>This website may contain links to external websites, manufacturer resources and third-party platforms.</p><p>PETS-MART does not control and is not responsible for the accuracy, availability, security, privacy practices or content of independent third-party websites.</p>'),
    ('Limitation of Liability',
     '<p>PETS-MART shall not be liable for losses arising from unauthorized use of website content, reliance on general educational information, third-party content or misuse of products.</p><p>Liability relating to wholesale transactions shall be governed by the PETS-MART <a href="/terms-and-conditions-of-sale">Terms and Conditions of Sale</a>.</p>'),
    ('Privacy and Data Protection',
     '<p>Personal and business information collected through this website is processed in accordance with the PETS-MART <a href="/privacy-policy">Privacy Policy</a> and relevant data protection requirements, including the Nigeria Data Protection Act 2023.</p><p>Information concerning cookies and similar website technologies is provided in the <a href="/cookie-policy">Cookie Policy</a>.</p>'),
    ('Reporting Legal Concerns',
     '<p>Concerns relating to copyright infringement, trademark misuse, unauthorized content, inaccurate product information or other legal matters should be reported directly to PETS-MART.</p><p>Reports should include sufficient details to identify the matter and any relevant supporting documentation.</p>'),
    ('Governing Law and Jurisdiction',
     '<p>These Legal Notices shall be governed by and interpreted in accordance with the laws of the Federal Republic of Nigeria.</p><p>Disputes shall be subject to the jurisdiction of the competent courts of Nigeria.</p>'),
    ('Amendments to Legal Notices',
     '<p>PETS-MART reserves the right to amend or update these Legal Notices from time to time.</p><p>The current version shall be published on this website.</p>'),
    ('Related Legal Policies',
     '<p>These Legal Notices should be read in conjunction with the following:</p><ul><li><a href="/terms-of-service">Terms of Service</a></li><li><a href="/terms-and-conditions-of-sale">Terms and Conditions of Sale</a></li><li><a href="/privacy-policy">Privacy Policy</a></li><li><a href="/cookie-policy">Cookie Policy</a></li><li><a href="/refund-returns-policy">Cancellation, Returns &amp; Refunds Policy</a></li><li><a href="/shipping-delivery">Shipping &amp; Delivery Policy</a></li></ul>'),
    ('Legal and Corporate Enquiries',
     '<p>For legal, regulatory, intellectual property or corporate enquiries, please contact:</p><h3>PETS-MART</h3><p>Email: <a href="mailto:info@petsmartnigeria.com">info@petsmartnigeria.com</a></p><p>Telephone: <a href="tel:+2348033059367">+234 803-305-9367</a></p><p>Website: www.petsmartnigeria.com</p><p>© 2026 PETS-MART LTD. All rights reserved.</p>'),
]

PAGE = dict(
    url='/legal-notices',
    name='Legal Notices',
    seo_title='Legal Notices – PETS-MART Nigeria',
    description='Legal notices for www.petsmartnigeria.com: website ownership, corporate information, intellectual property, trademarks, disclaimers and legal enquiries.',
    page_class='pm-legal-page',
    body=banner('Legal & Policies', 'Legal Notices', 'PETS-MART | Official Legal Information', '', None,
                [('Legal & Policies', None), ('Legal Notices', None)],
                extra=legal_dates('8 December 2026', '8 December 2026', '1.0'))
    + legal_body(SECTIONS, 'ln', toc=False),
)
