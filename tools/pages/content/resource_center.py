"""Help Center > Resource Center (/resource-center). Source: client's Corrections.docx (Dec 2026).
Six bordered, clickable blocks with the client's text; each block's button filters the resource
library below it. The library (search, filters, view/download, approved-customers-only items) is
petmart_wholesale.resource_library; staff manage resources under Website > Resource Center."""
from kit import banner, help_blocks, support_strip

BLOCKS = [
    dict(id='catalogues', icon='clipboard', title='Product Catalogues',
         summary='Explore product ranges and brand brochures.',
         buttons=[('Browse Catalogues', '/resource-center?category=catalogues#pm-library')],
         body='<p>Explore our portfolio of globally trusted pet brands through available product catalogues and brand brochures.</p><p>Our product catalogues provide information on:</p><ul><li>Product ranges and varieties</li><li>Product specifications</li><li>Available packaging sizes</li><li>Product features and benefits</li><li>Manufacturer information</li></ul><p>Customers are encouraged to refer to our online wholesale store for current prices and product availability.</p>'),
    dict(id='guides', icon='info', title='Product Information & Guides',
         summary='Access product specifications and reference materials.',
         buttons=[('Explore Product Guides', '/resource-center?category=guides#pm-library')],
         body="<p>Access manufacturer-provided product information and reference materials to help you better understand the products you stock and recommend.</p><p>Available resources may include:</p><ul><li>Pet nutrition guides</li><li>Product specification sheets</li><li>Feeding guidelines</li><li>Nutritional information</li><li>Supplement information</li><li>Grooming product guides</li><li>Product storage and handling instructions</li></ul><p>Always refer to the manufacturer's approved product label and instructions before recommending or using any product.</p><p>Veterinary pharmaceuticals must be used in accordance with applicable regulations and professional veterinary guidance.</p>"),
    dict(id='brands', icon='paw', title='Brand Resources',
         summary='Discover our brands and manufacturer resources.',
         buttons=[('Explore Brand Resources', '/resource-center?category=brands#pm-library')],
         body='<p>Discover the brands distributed by PETS-MART and access available resources to improve your product knowledge.</p><p>Resources may include:</p><ul><li>Brand profiles</li><li>Manufacturer brochures</li><li>Product presentations</li><li>Brand educational materials</li><li>Official product videos</li><li>Manufacturer website links</li></ul><p>These resources are designed to help wholesale partners better understand the brands they stock and communicate product information accurately to their customers.</p>'),
    dict(id='business', icon='bag', title='Business & Retail Guides',
         summary='Practical resources to grow your business.',
         buttons=[('Explore Business Guides', '/resource-center?category=business#pm-library')],
         body='<p>Whether you are opening a new pet store or expanding an existing business, access practical resources designed to support your business operations and growth.</p><p>Topics may include:</p><ul><li>Starting a pet retail business</li><li>Selecting your opening inventory</li><li>Product assortment planning</li><li>Inventory management</li><li>Stock rotation and expiry management</li><li>Product merchandising</li><li>Retail pricing and margin management</li><li>Customer service</li><li>Business expansion</li></ul><p>These resources are provided for general business guidance and should be adapted to your individual business requirements.</p>'),
    dict(id='training', icon='clipboard-check', title='Training & Education',
         summary='Enhance your knowledge and expertise.',
         buttons=[('Explore Training Resources', '/resource-center?category=training#pm-library')],
         body='<p>Enhance your product knowledge and professional development through available educational resources from PETS-MART and its brand partners.</p><p>Resources may include:</p><ul><li>Product training presentations</li><li>Recorded training sessions</li><li>Pet nutrition education</li><li>Brand training materials</li><li>Educational videos</li><li>Webinars and seminars</li><li>Professional development resources</li></ul><p>Access to certain training materials or events may be restricted to eligible wholesale customers or qualified veterinary professionals.</p>'),
    dict(id='marketing', icon='percent', title='Marketing & Promotional Materials',
         summary='Access brand-approved marketing assets.',
         buttons=[('Explore Marketing Resources', '/resource-center?category=marketing#pm-library')],
         body='<p>Access available brand-approved marketing resources to support product awareness, merchandising and promotional activities within your business.</p><p>Resources may include:</p><ul><li>Product images</li><li>Digital promotional banners</li><li>Social media graphics</li><li>Product posters</li><li>Promotional flyers</li><li>In-store merchandising materials</li><li>Brand-approved marketing content</li></ul><p>All marketing materials must be used in accordance with applicable brand guidelines, intellectual property rights and regulatory requirements.</p><p>Product claims, brand logos and approved marketing content must not be altered or misrepresented.</p><p>Certain materials may require prior authorization from PETS-MART or the respective brand owner.</p>'),
]

PAGE = dict(
    url='/resource-center',
    name='Resource Center',
    seo_title='Resource Center – PETS-MART Nigeria',
    description='Product catalogues, product guides, brand resources, business guides, training and marketing materials for PETS-MART wholesale partners.',
    page_class='pm-help pm-resources',
    body=banner('Help Center', 'Resource Center', 'Knowledge. Resources. Business Growth.',
                'Access valuable product information, industry insights, educational materials and business resources designed to support your pet business.',
                'clipboard', [('Help Center', None), ('Resource Center', None)])
    + help_blocks(BLOCKS, heading='Browse Resources', sub='Select a category below.')
    + '''<section class="container pm-kit-section">
            <t t-call="petmart_wholesale.resource_library"/>
        </section>'''
    + support_strip('Need a Specific Resource?',
                    'If you require a product catalogue, technical document, training material or brand-approved marketing resource that is not currently available in our Resource Center, please contact our business support team.',
                    actions=[('Request a Resource', '/contact-us#pm-enquiry-form', 'orange'), ('Contact Us', '/contact-us', 'ghost')]),
)
