"""Help Center > Contact Us (/contact-us; the old /contactus redirects here).
Source: client's Corrections.docx (Dec 2026). Client's design notes: three contact blocks (Email Us,
Call or WhatsApp, Live Chat -> WhatsApp Support as chosen), the six enquiry categories, the enquiry form
right below them, business support hours (Saturday 10am to 2pm)."""
from kit import (banner, help_blocks, reach_cards, enquiry_form, info_band, text_section, doc_buttons,
                 EMAIL, PHONE, PHONE_TEL, WHATSAPP)

BLOCKS = [
    dict(id='business-general-enquiries', icon='mail', title='Business & General Enquiries',
         summary='About PETS-MART, our products and services.',
         buttons=doc_buttons(['Contact Business Support']),
         body='<p>Contact our business support team for information about PETS-MART, our product portfolio, wholesale services and general business enquiries.</p><p>Email: info@petsmartnigeria.com</p><p>Telephone: +234 803-305-9367</p>'),
    dict(id='wholesale-accounts-registration', icon='user-plus', title='Wholesale Accounts & Registration',
         summary='Opening or managing a wholesale account.',
         buttons=doc_buttons(['Open a Wholesale Account', 'Account & Registration']),
         body='<p>Require assistance opening a wholesale account or managing an existing account?</p><p>Our team can assist with:</p><ul><li>Wholesale account registration</li><li>Application status and approval</li><li>Business verification</li><li>Account access</li><li>Updating registered business information</li></ul>'),
    dict(id='orders-payments', icon='cart', title='Orders & Payments',
         summary='Ordering, payments, invoices and pricing.',
         buttons=doc_buttons(['Ordering & Payments']),
         body='<p>Contact our team for assistance with:</p><ul><li>Wholesale ordering</li><li>Order enquiries and amendments</li><li>Payment confirmation</li><li>Invoices and purchase records</li><li>Reordering</li><li>Wholesale pricing enquiries</li></ul><p>Existing customers should provide their registered business name and relevant order or invoice reference number when contacting us.</p><p>All wholesale orders must be placed through our official website.</p>'),
    dict(id='shipping-delivery', icon='truck', title='Shipping & Delivery',
         summary='Delivery arrangements and shipment updates.',
         buttons=doc_buttons(['Shipping & Delivery']),
         body='<p>Our team can assist with:</p><ul><li>Delivery arrangements</li><li>Shipping quotations</li><li>Order dispatch enquiries</li><li>Shipment updates</li><li>Insurance quotations</li></ul><p>All wholesale orders are dispatched from our central warehouse in Lagos through third-party logistics and transportation companies.</p><p>Please provide your order or invoice reference number when making shipment-related enquiries.</p>'),
    dict(id='product-brand-enquiries', icon='box', title='Product & Brand Enquiries',
         summary='Availability, catalogues and brand materials.',
         buttons=doc_buttons(['Browse Products', 'Resource Center']),
         body='<p>Contact us for information regarding:</p><ul><li>Product availability</li><li>Product specifications</li><li>Brand catalogues</li><li>New product requests</li><li>Product training resources</li><li>Brand-approved marketing materials</li></ul><p>For current wholesale prices and product availability, please sign in to your approved wholesale account.</p>'),
    dict(id='partnerships-business-opportunities', icon='globe', title='Partnerships & Business Opportunities',
         summary='New stores, distribution and supplier partnerships.',
         buttons=doc_buttons(['Business Enquiries']),
         body='<p>PETS-MART welcomes enquiries from businesses interested in establishing mutually beneficial commercial relationships.</p><p>Contact us regarding:</p><ul><li>Opening a new pet store</li><li>Wholesale distribution opportunities</li><li>Retail business expansion</li><li>Manufacturer and supplier partnerships</li><li>Brand representation</li><li>Commercial collaborations</li></ul><p>Kindly provide a brief introduction to your business and the nature of your proposed partnership.</p>'),
]

NETWORK_BODY = '<p>PETS-MART supplies pet retailers, veterinary clinics, breeders and other pet-related businesses across Nigeria through its centralized wholesale distribution operations.</p><p>Our website is exclusively dedicated to business-to-business transactions.</p><p>Website: www.petsmartnigeria.com</p><p>Email: info@petsmartnigeria.com</p><p>Telephone: +234 803-305-9367</p>'

PAGE = dict(
    url='/contact-us',
    name='Contact Us',
    seo_title='Contact Us – PETS-MART Nigeria',
    description='Contact PETS-MART, wholesale distributor of pet products in Nigeria: email, telephone and WhatsApp business support, and an online enquiry form.',
    page_class='pm-help pm-contact',
    body=banner('Help Center', 'Contact Us', 'Connecting Businesses. Building Partnerships.',
                'Whether you are an existing wholesale customer, a prospective business partner or preparing to establish a pet business, our team is here to assist you.',
                'headset', [('Help Center', None), ('Contact Us', None)])
    + reach_cards([
        ('mail', 'Email Us', 'Send your enquiries to', EMAIL, 'mailto:' + EMAIL),
        ('phone', 'Call or WhatsApp', 'Speak with our business support team', PHONE, PHONE_TEL),
        ('chat', 'WhatsApp Support', 'Chat with our team on WhatsApp', 'Chat With Us', WHATSAPP),
    ])
    + help_blocks(BLOCKS, heading='Contact Topics', sub='Select a topic to see how we can help.')
    + enquiry_form('contact')
    + info_band('clock', 'Business Support Hours', [
        'Monday – Friday: 9:00 AM – 5:00 PM (WAT)',
        'Saturday: 10:00 AM – 2:00 PM (WAT)',
    ])
    + text_section('Our Distribution Network', NETWORK_BODY, subtitle='Based in Lagos. Supplying Businesses Nationwide.'),
)
