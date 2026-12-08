"""Legal & Policies > Cookie Policy (/cookie-policy). Source: client's Corrections.docx (Dec 2026).
Client's design: single-column accordion, all sections closed, navy / white / subtle grey, no decorative
graphics, print, administrator-editable. Cookie banner, preference centre and footer Cookie Settings link: step 15."""
from kit import banner, legal_body, legal_dates

SECTIONS = [
    ('Introduction',
     '<p>This Cookie Policy explains how PETS-MART uses cookies and similar technologies on www.petsmartnigeria.com.</p><p>Cookies may be used to support website functionality, enhance security, improve website performance and provide a more efficient wholesale purchasing experience.</p><p>This Cookie Policy should be read in conjunction with the PETS-MART <a href="/privacy-policy">Privacy Policy</a>.</p>'),
    ('What Are Cookies?',
     "<p>Cookies are small text files placed on a user's computer, mobile device or other internet-enabled device when visiting a website.</p><p>They enable websites to recognize devices, remember preferences, maintain login sessions and support various website functions.</p>"),
    ('How We Use Cookies',
     '<p>PETS-MART may use cookies and similar technologies to:</p><ul><li>Maintain secure wholesale account sessions.</li><li>Support account registration and authentication.</li><li>Remember shopping cart contents.</li><li>Facilitate order placement and checkout.</li><li>Remember website preferences.</li><li>Improve website functionality and performance.</li><li>Understand website usage and navigation patterns.</li><li>Detect fraudulent or unauthorized activities.</li><li>Support relevant marketing and promotional activities, where permitted.</li></ul>'),
    ('Types of Cookies We Use',
     "<h3>4.1 Strictly Necessary Cookies</h3><p>These cookies are essential for the proper operation and security of the website.</p><p>They may support:</p><ul><li>Account registration and login.</li><li>User authentication.</li><li>Shopping cart functionality.</li><li>Checkout and order processing.</li><li>Website security.</li><li>Fraud prevention.</li><li>Cookie preference management.</li></ul><p>These cookies do not require consent where they are strictly necessary to provide the requested website service.</p><h3>4.2 Functional Cookies</h3><p>Functional cookies enable the website to remember user preferences and provide enhanced functionality.</p><p>They may support:</p><ul><li>Website display preferences.</li><li>Previously selected settings.</li><li>Personalized website functionality.</li><li>Improved browsing experiences.</li></ul><p>Non-essential functional cookies are subject to the user's cookie preferences.</p><h3>4.3 Analytics and Performance Cookies</h3><p>These cookies help PETS-MART understand how visitors interact with the website and identify opportunities for improvement.</p><p>They may collect information concerning:</p><ul><li>Website traffic.</li><li>Frequently visited pages.</li><li>Navigation patterns.</li><li>Website loading times.</li><li>Technical errors.</li><li>Device and browser information.</li></ul><p>Non-essential analytics and performance cookies shall only be activated following appropriate user consent.</p><h3>4.4 Marketing and Advertising Cookies</h3><p>Where used, these cookies may support:</p><ul><li>Relevant product promotions.</li><li>Advertising campaign measurement.</li><li>Marketing performance analysis.</li><li>Personalized commercial content.</li><li>Relevant advertisements on third-party platforms.</li></ul><p>Marketing and advertising cookies shall only be activated following appropriate user consent.</p>"),
    ('First-Party and Third-Party Cookies',
     "<p>First-party cookies are cookies placed directly by the PETS-MART website.</p><p>Third-party cookies are cookies placed by independent service providers whose technologies or services may be integrated into the website.</p><p>These providers may include website technology providers, analytics services, payment platforms and marketing service providers.</p><p>Third-party technologies may also be subject to the respective providers' privacy and cookie policies.</p>"),
    ('Session and Persistent Cookies',
     "<p>Cookies may remain on a user's device for different periods.</p><p>Session cookies are temporary cookies that generally expire when the browsing session ends.</p><p>Persistent cookies remain on the device for a specified period or until manually deleted.</p><p>The duration of each cookie depends on its purpose, configuration and applicable service provider.</p>"),
    ('Similar Website Technologies',
     '<p>In addition to cookies, PETS-MART may use similar technologies, including:</p><ul><li>Local storage.</li><li>Session storage.</li><li>Tracking pixels.</li><li>Website tags.</li><li>Other device-based identification technologies.</li></ul><p>Where these technologies perform functions similar to cookies, they shall be subject to the relevant privacy and consent requirements.</p>'),
    ('Cookie Consent',
     '<p>When visiting the website, users may be presented with a cookie consent notification allowing them to:</p><ul><li>Accept all cookies.</li><li>Reject non-essential cookies.</li><li>Customize cookie preferences.</li></ul><p>Strictly necessary cookies remain enabled to support essential website functionality.</p><p>Non-essential cookies shall not be activated before the required consent has been obtained.</p><p>Consent choices shall not be preselected, and continued browsing alone shall not constitute consent to non-essential cookies.</p>'),
    ('Managing Cookie Preferences',
     '<p>Users may review, modify or withdraw their cookie consent at any time through the Cookie Settings feature available on the website.</p><p>Withdrawing consent shall not affect the lawfulness of processing carried out before consent was withdrawn.</p><p>Users may also manage or delete cookies through their internet browser settings.</p>'),
    ('Disabling or Deleting Cookies',
     '<p>Most internet browsers allow users to:</p><ul><li>View stored cookies.</li><li>Delete existing cookies.</li><li>Block selected cookies.</li><li>Block third-party cookies.</li><li>Restrict future cookie storage.</li></ul><p>Disabling strictly necessary cookies through browser settings may affect website functionality, including account access, shopping cart management, checkout and order placement.</p><p>Rejecting non-essential cookies shall not prevent access to essential wholesale purchasing functions.</p>'),
    ('Cookies and Personal Information',
     '<p>Certain cookies and similar technologies may collect or process information that constitutes personal data.</p><p>Such information shall be processed in accordance with the PETS-MART <a href="/privacy-policy">Privacy Policy</a> and relevant Nigerian data protection requirements.</p>'),
    ('Cookie Inventory and Retention',
     '<p>Information concerning the cookies used on this website, including their names, providers, purposes, categories and retention periods, shall be available through the Cookie Settings feature or an associated cookie information table.</p><p>The cookie inventory may be updated as website technologies and service providers change.</p>'),
    ('Third-Party Websites',
     '<p>The PETS-MART website may contain links to independent third-party websites, manufacturers, suppliers and external service providers.</p><p>PETS-MART does not control the cookies or similar technologies independently deployed by external websites.</p><p>Users are encouraged to review the respective privacy and cookie policies of those websites.</p>'),
    ('Amendments to this Cookie Policy',
     '<p>PETS-MART reserves the right to review, amend and update this Cookie Policy from time to time.</p><p>The current version shall be published on the website.</p>'),
    ('Related Legal Policies',
     '<p>This Cookie Policy should be read in conjunction with:</p><ul><li><a href="/privacy-policy">Privacy Policy</a></li><li><a href="/terms-of-service">Terms of Service</a></li><li><a href="/legal-notices">Legal Notices</a></li></ul>'),
    ('Contact Information',
     '<p>For enquiries concerning cookies, website technologies or privacy preferences, please contact:</p><h3>PETS-MART</h3><p>Email: <a href="mailto:info@petsmartnigeria.com">info@petsmartnigeria.com</a></p><p>Telephone: <a href="tel:+2348033059367">+234 803-305-9367</a></p><p>Website: www.petsmartnigeria.com</p><p>© 2026 PETS-MART LTD. All rights reserved.</p>'),
]

PAGE = dict(
    url='/cookie-policy',
    name='Cookie Policy',
    seo_title='Cookie Policy – PETS-MART Nigeria',
    description='How www.petsmartnigeria.com uses cookies and similar technologies, the types of cookies, consent and how to manage your preferences.',
    page_class='pm-legal-page',
    body=banner('Legal & Policies', 'Cookie Policy', 'PETS-MART | Website Cookies & Privacy Preferences', '', None,
                [('Legal & Policies', None), ('Cookie Policy', None)],
                extra=legal_dates('8 December 2026', '8 December 2026', '1.0'))
    + legal_body(SECTIONS, 'cp', toc=False),
)
