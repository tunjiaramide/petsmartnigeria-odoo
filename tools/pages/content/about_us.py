"""Company > About Us (/about-us). Source: client's Corrections.docx (Dec 2026).
Client's design: visual corporate presentation (unlike the legal pages): open, vertically arranged
sections, outline icons, selected photographs, main statistic "600+ Business Partners", CTAs Open a
Wholesale Account (primary), Explore Our Brands (secondary), Contact Us; minimal animation, no accordions.
Photos are placeholders from the theme until actual PETS-MART photographs are supplied (staff replace
them in the website editor; see STAFF_TASKS.md)."""
from kit import (banner, buttons, intro_stat, split_section, mv_cards, benefit_cards, icon_tiles,
                 check_list, stat_band, check_grid, closing_band, NIGERIA_MAP, EMAIL, PHONE, PHONE_TEL)

PRIMARY = ('Open a Wholesale Account', '/web/signup')
BRANDS = ('Explore Our Brands', '/brands', 'line')

PAGE = dict(
    url='/about-us',
    name='About Us',
    seo_title='About PETS-MART | Wholesale Pet Products Distributor in Nigeria',
    description='PETS-MART is a nationwide wholesale pet products distributor in Nigeria, connecting international pet brands with over 600 business partners through its dedicated B2B platform.',
    page_class='pm-company',
    body=banner('Your Wholesale Distribution Partner', 'Connecting Global Pet Brands with Nigerian Businesses.', '',
                'Global trusted pet brands. Local availability. Competitive prices.',
                None, [('Company', None), ('About Us', None)],
                extra=buttons([PRIMARY]),
                photo='company/about-banner.jpg', photo_alt='Warehouse aisle with racks of pet food and a forklift')
    + intro_stat([
        'PETS-MART is an established wholesale distributor and importer of pet products in Nigeria, connecting internationally recognized brands with businesses across the Nigerian pet industry.',
        'Through our extensive product portfolio and nationwide distribution network, we support over 600 business partners, providing access to quality pet products at competitive wholesale prices.',
    ], '600+', 'Business Partners', 'across Nigeria')
    + split_section('Who We Are',
                    '<p>PETS-MART is a dedicated business-to-business (B2B) wholesale distribution company committed to supporting the growth and success of pet businesses across Nigeria.</p>'
                    '<p>We work with reputable international manufacturers, suppliers and brand owners to make quality pet nutrition, veterinary products, pet care essentials and accessories accessible to businesses nationwide.</p>'
                    '<p>Our business model is built on long-term partnerships, competitive pricing, product diversity and professional service.</p>',
                    'banners/cta-collie.jpg', 'Border Collie with a bowl of dog food')
    + mv_cards([
        ('target', 'Our Mission', 'To empower pet businesses across Nigeria by providing access to quality international pet brands, competitive wholesale prices and efficient distribution solutions.'),
        ('eye', 'Our Vision', "To be Nigeria's leading and most trusted wholesale distribution partner in the pet industry, setting the standard for product quality, accessibility, professionalism and business excellence."),
    ])
    + benefit_cards('Our Core Values', [
        ('shield', 'Integrity', 'We conduct our business with honesty, transparency and professionalism.'),
        ('clipboard-check', 'Quality', 'We are committed to sourcing products from reputable manufacturers and suppliers.'),
        ('headset', 'Customer Focus', 'We recognize that the success of our business is closely connected to the success of our customers.'),
        ('user', 'Professional Excellence', 'We continuously strive to improve our operations, services and business practices.'),
        ('gear', 'Innovation', 'We embrace technology and modern business solutions to enhance the wholesale purchasing experience.'),
        ('handshake', 'Long-Term Partnerships', 'We believe in building sustainable, mutually beneficial relationships with our customers, manufacturers and business partners.'),
    ])
    + icon_tiles('Who We Serve', [
        ('pill', 'Veterinary hospitals and clinics'),
        ('bag', 'Pet shops and specialty pet retailers'),
        ('paw', 'Professional breeders and kennels'),
        ('cart', 'Supermarkets and retail chains'),
        ('globe', 'Online pet stores and e-commerce businesses'),
        ('shield', 'Animal shelters and rescue organizations'),
        ('user-plus', 'Other eligible pet industry businesses'),
    ], sub='Our wholesale distribution network supports a diverse range of businesses and organizations, including:')
    + '<div class="container"><p class="pm-tiles-note">Our wholesale platform is exclusively designed for approved business customers.</p></div>'
    + split_section('Our Product Portfolio',
                    '<p>We offer an extensive selection of products across multiple categories, including:</p>'
                    + check_list(['Dog and cat nutrition', 'Nutritional supplements', 'Pet treats and rewards',
                                  'Cat litter and hygiene products', 'Grooming and pet care products', 'Bird and aquatic products',
                                  'Pet toys and accessories', 'Veterinary pharmaceuticals and healthcare products'], cols=2, wide_last=True)
                    + '<p>Our portfolio brings together internationally recognized brands and proprietary product lines, providing businesses with access to a diverse range of products through one wholesale platform.</p>',
                    'categories/toys.jpg', 'Dog and cat playing with pet toys', reverse=True,
                    extra=buttons([BRANDS]))
    + split_section('Our Global Partnerships',
                    '<p>We collaborate with established manufacturers, suppliers and brand owners across international markets.</p>'
                    '<p>These relationships enable us to introduce quality products, expand our portfolio and respond to the evolving needs of the Nigerian pet industry.</p>'
                    '<p>We remain committed to developing strong and sustainable partnerships with companies that share our commitment to quality, innovation and animal well-being.</p>',
                    'categories/dog-food.jpg', 'Dog beside a bowl of premium dog food')
    + stat_band('Our Nationwide Distribution Network', '600+', 'Business Partners across Nigeria', [
        'With a centralized warehouse and an extensive network of business customers, PETS-MART serves over 600 business partners across Nigeria.',
        'Our distribution model is designed to simplify wholesale procurement, consolidate purchasing requirements and improve access to a wide range of pet products.',
        'Through independent third-party logistics providers, we facilitate the distribution of wholesale orders to businesses nationwide.',
    ], art=NIGERIA_MAP)
    + '''<section class="container pm-kit-section">
            <div class="pm-platform">
                <div class="pm-platform__copy">
                    <h2>Our Digital Wholesale Platform</h2>
                    <p>Our dedicated B2B wholesale website, www.petsmartnigeria.com, is designed to simplify and modernize the wholesale purchasing experience.</p>
                    <p><b>Approved business customers can:</b></p>'''
    + check_list(['Browse our extensive product portfolio.', 'Access exclusive wholesale prices.', 'View current product availability.',
                  'Place wholesale orders online.', 'Access previous orders and purchase records.', 'Reorder products conveniently.',
                  'Discover new products and wholesale promotions.', 'Access product information and business resources.'], cols=2)
    + '''<p>Our platform brings wholesale purchasing, product information and account management together in one convenient digital environment.</p>'''
    + buttons([PRIMARY]) + '''
                </div>
            </div>
        </section>'''
    + split_section('Our Commitment to Quality and Regulatory Compliance',
                    '<p>PETS-MART recognizes the importance of product quality, safety and regulatory compliance within the pet industry.</p>'
                    '<p>We work with manufacturers and suppliers to meet relevant product registration, importation, documentation and regulatory requirements.</p>'
                    '<p>We are committed to responsible product sourcing, appropriate storage practices and continuous improvement across our operations.</p>',
                    'categories/pharmacy.jpg', 'Veterinarian with veterinary healthcare products', reverse=True)
    + check_grid('Why Partner with PETS-MART?', [
        'Access to internationally recognized pet brands.', 'Competitive wholesale prices.', 'Extensive product selection.',
        'Centralized wholesale purchasing.', 'Nationwide distribution coverage.', 'Dedicated B2B ordering platform.',
        'Product information and educational resources.', 'Long-term business partnership opportunities.',
    ])
    + closing_band('Growing Together', [
        'At PETS-MART, we believe wholesale distribution is about more than supplying products. It is about building partnerships, creating opportunities and supporting the sustainable growth of the pet industry.',
        'Whether you are opening a new pet store, expanding an established business or looking to diversify your product portfolio, PETS-MART is positioned to support your wholesale purchasing needs.',
    ], ['Opening a Pet Store? Start with Us.', 'Stock the Brands Your Customers Love.'],
        [('Open a Wholesale Account', '/web/signup', 'orange'), ('Explore Our Brands', '/brands', 'ghost'), ('Contact Us', '/contact-us', 'ghost')],
        f'<b>PETS-MART — Where Pet Businesses Shop.</b>'
        f'<span>www.petsmartnigeria.com</span>'
        f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
        f'<a href="{PHONE_TEL}">{PHONE}</a>'),
)
