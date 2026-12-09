"""Business > Wholesale Program (/wholesale-program). Source: client's WHOLESALE_PROGRAM.docx (Dec 2026).
Client's notes: six benefits in three columns, eligible business types with icons, four numbered
steps, FAQ accordions, "Open a Wholesale Account" / "Become a Wholesale Partner" -> registration,
"Sign In" -> login. Wholesale prices stay hidden until an account is approved (petmart_wholesale)."""
from kit import banner, buttons, benefit_cards, icon_tiles, journey, qa_accordion, cta_band

PAGE = dict(
    url='/wholesale-program',
    name='Wholesale Program',
    seo_title='Wholesale Program for Pet Businesses – PETS-MART Nigeria',
    description='Open a PETS-MART wholesale account: competitive wholesale pricing on trusted pet brands for pet shops, veterinary clinics, breeders, groomers and distributors across Nigeria.',
    page_class='pm-business',
    body=banner('Business', 'Your Trusted Wholesale Partner in Pet Care',
                'Globally trusted pet brands. Local availability. Competitive prices.',
                'We supply pet retailers, veterinary clinics, breeders and other pet-related businesses across Nigeria.',
                'paw', [('Business', None), ('Wholesale Program', None)],
                extra=buttons([('Open a Wholesale Account', '/web/signup'), ('Sign In', '/web/login', 'ghost')]))
    + benefit_cards('Why Partner with PETS-MART?', [
        ('percent', 'Competitive Wholesale Pricing', 'Better margins and greater value for your business.'),
        ('box', 'Extensive Product Range', 'Trusted international pet brands and essential supplies - all on one platform.'),
        ('pin', 'Local Stock Availability', 'Access available inventory directly from our central warehouse.'),
        ('bag', 'Where Pet Businesses Shop', 'A dedicated wholesale platform for pet businesses.'),
        ('cart', 'Easy Online Ordering', 'Browse products, check availability and place orders online.'),
        ('headset', 'Dedicated Business Support', 'Professional assistance to help your business grow.'),
    ])
    + icon_tiles('Who Can Open a Wholesale Account?', [
        ('bag', 'Pet shops and retailers'),
        ('pill', 'Veterinary clinics and hospitals'),
        ('paw', 'Professional breeders'),
        ('scissors', 'Pet grooming businesses'),
        ('globe', 'Online pet retailers'),
        ('truck', 'Pet product distributors'),
    ], sub='Exclusively available to eligible pet-related businesses.')
    + journey('How to Get Started', [
        ('Register', 'Complete the online registration form.'),
        ('Get Verified', 'Our team reviews your business details.'),
        ('Access Pricing', 'Sign in after approval.'),
        ('Place Orders', 'Purchase directly through the website.'),
    ])
    + qa_accordion('Frequently Asked Questions', 'wp-faq', [
        ('Can individuals purchase from this website?', '<p>No. This platform is exclusively for approved wholesale and business customers.</p>'),
        ('How do I access wholesale prices?', '<p><a href="/web/signup">Create a wholesale account</a> and sign in once approved.</p>'),
        ('Do you deliver outside Lagos?', '<p>Yes. Delivery charges depend on the destination and order requirements. See <a href="/shipping-delivery">Shipping &amp; Delivery</a>.</p>'),
        ('How do I check product availability?', '<p>Product availability is displayed on the website.</p>'),
        ('How do I place a wholesale order?', '<p>All wholesale orders must be placed through our online platform.</p>'),
    ])
    + '<div class="container"><p class="pm-qa-more"><a href="/faq">See all frequently asked questions</a></p></div>'
    + cta_band('Let’s Grow Your Pet Business Together.',
               'Partner with PETS-MART and stock brands your customers will love.',
               ('Become a Wholesale Partner', '/web/signup'), 'banners/cta-collie.jpg', 'Border Collie with a food bowl'),
)
