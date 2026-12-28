"""Page kits for the client's Help Center and Legal & Policies pages.

Content for each page lives in tools/pages/content/<key>.py as plain Python data;
`python tools/pages/build.py` turns it into petmart_theme/data/pages/<key>.xml.

Each generated file holds two records:
  * the page template (ir.ui.view): updated by every module upgrade until staff edit
    the page in the website editor; Odoo then keeps their own copy, which upgrades
    never overwrite;
  * the website.page (URL, SEO title, description), noupdate so staff changes to
    those survive upgrades.

Body text is written as small XHTML fragments (<p>, <ul>, <ol>, <b>, <a>), which are
copied into the page as they are.
"""
from xml.sax.saxutils import escape, quoteattr

PHONE = '+234 803-305-9367'
PHONE_TEL = 'tel:+2348033059367'
WHATSAPP = 'https://wa.me/2348033059367'
EMAIL = 'info@petsmartnigeria.com'


def icon(name, cls=''):
    """Icon from petmart_theme.icon (inline SVG)."""
    wrap = ' class=%s' % quoteattr(cls) if cls else ''
    return '<span%s><t t-call="petmart_theme.icon"><t t-set="name" t-value="&apos;%s&apos;"/></t></span>' % (wrap, name)


def button(label, href, style='orange'):
    target = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return '<a class="pm-btn pm-btn--%s" href=%s%s>%s</a>' % (style, quoteattr(href), target, escape(label))


def buttons(items):
    """items: [(label, href, style?), ...]"""
    if not items:
        return ''
    return '<div class="pm-kit-actions">%s</div>' % ''.join(button(*i) for i in items)


def breadcrumb(trail):
    """trail: [(label, href or None), ...] after Home."""
    parts = ['<a href="/">Home</a>']
    for label, href in trail:
        parts.append('<a href=%s>%s</a>' % (quoteattr(href), escape(label)) if href else '<span>%s</span>' % escape(label))
    return '<nav class="pm-crumbs" aria-label="Breadcrumb">%s</nav>' % '<i aria-hidden="true">/</i>'.join(parts)


def banner(eyebrow, title, tagline='', intro='', icon_name=None, trail=None, extra='', photo=None, photo_alt=''):
    """Compact navy page header. photo: picture under static/src/img, fading into the navy on the right."""
    art = icon(icon_name, 'pm-kit-banner__icon') if icon_name else ''
    photo_html = img_tag(photo, photo_alt, 'pm-kit-banner__photo').replace(' loading="lazy"', '') if photo else ''
    return f'''<section class="pm-kit-banner{' pm-kit-banner--photo' if photo else ''}">{photo_html}
            <div class="container">
                {breadcrumb(trail or [])}
                <div class="pm-kit-banner__row">
                    {art}
                    <div class="pm-kit-banner__copy">
                        <p class="pm-kit-banner__eyebrow">{escape(eyebrow)}</p>
                        <h1>{escape(title)}</h1>
                        {f'<p class="pm-kit-banner__tagline">{escape(tagline)}</p>' if tagline else ''}
                        {f'<p class="pm-kit-banner__intro">{escape(intro)}</p>' if intro else ''}
                        {extra}
                    </div>
                </div>
            </div>
        </section>'''


def support_strip(title='Need Assistance?', text='Our business support team is here to help.', phone=True, actions=None):
    """actions: [(label, href, style)] instead of the default Contact Us + Chat With Us."""
    phone_html = f'<a href="{PHONE_TEL}">{icon("phone")}{PHONE}</a>' if phone else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-support">
                {icon('headset', 'pm-kit-support__icon')}
                <div class="pm-kit-support__copy">
                    <h2>{escape(title)}</h2>
                    <p>{escape(text)}</p>
                </div>
                <div class="pm-kit-support__contact">
                    <a href="mailto:{EMAIL}">{icon('mail')}{EMAIL}</a>
                    {phone_html}
                </div>
                <div class="pm-kit-support__actions">
                    {''.join(button(*a) for a in actions) if actions else f'''<a class="pm-btn pm-btn--orange" href="/contact-us">Contact Us</a>
                    <a class="pm-btn pm-btn--ghost" href="{WHATSAPP}" target="_blank" rel="noopener">{icon('chat')}Chat With Us</a>'''}
                </div>
            </div>
            <p class="pm-kit-signoff"><b>PETS-MART — Where Pet Businesses Shop.</b><span>www.petsmartnigeria.com</span></p>
        </section>'''


# ---------------------------------------------------------------- Help Center kit

def help_blocks(blocks, heading='How Can We Help You?', sub='Select a category below.'):
    """Six (or any number of) clickable blocks; a click opens that block's panel under
    the grid and closes the others. blocks: [dict(id, title, summary, icon, body, buttons)]"""
    cards, panels = [], []
    for b in blocks:
        pid = 'pm-hc-%s' % b['id']
        cards.append(f'''<button type="button" class="pm-hc-card collapsed" data-bs-toggle="collapse" data-bs-target="#{pid}" aria-controls="{pid}" aria-expanded="false">
                    {icon(b['icon'], 'pm-hc-card__icon')}
                    <span class="pm-hc-card__title">{escape(b['title'])}</span>
                    <span class="pm-hc-card__summary">{escape(b['summary'])}</span>
                    <span class="pm-hc-card__go" aria-hidden="true">{icon('arrow-right')}</span>
                </button>''')
        panels.append(f'''<div id="{pid}" class="pm-hc-panel collapse" data-bs-parent="#pm-hc-panels">
                    <div class="pm-hc-panel__inner">
                        <h2>{escape(b['title'])}</h2>
                        {b['body']}
                        {buttons(b.get('buttons'))}
                    </div>
                </div>''')
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-heading"><h2>{escape(heading)}</h2><p>{escape(sub)}</p></div>
            <div class="pm-hc-grid">
                {''.join(cards)}
            </div>
            <div id="pm-hc-panels" class="pm-hc-panels">
                {''.join(panels)}
            </div>
        </section>'''


def journey(title, steps, cta=None, note=None):
    """Numbered steps band; the last step is orange. steps: titles or (title, description);
    cta: (label, href), note: XHTML."""
    def step(i, s):
        title, desc = (s, '') if isinstance(s, str) else s
        return f'<li><span>{i}</span><b>{escape(title)}</b>' + (f'<small>{escape(desc)}</small>' if desc else '') + '</li>'
    items = ''.join(step(i, s) for i, s in enumerate(steps, 1))
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-journey">
                <h2>{escape(title)}</h2>
                <ol>{items}</ol>
                {button(*cta) if cta else ''}
                {f'<p>{note}</p>' if note else ''}
            </div>
        </section>'''


def notices(items):
    """Soft orange band of key rules. items: [(title, text), ...]"""
    cells = ''.join(f'<div><b>{escape(t)}</b><p>{escape(x)}</p></div>' for t, x in items)
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-notices">
                {icon('info', 'pm-kit-notices__icon')}
                {cells}
            </div>
        </section>'''


def enquiry_form(kind):
    """The Contact Us (kind='contact') or Technical Support ('technical') form, from
    petmart_wholesale.enquiry_form; locked in the website editor."""
    return f'''<section class="container pm-kit-section">
            <t t-call="petmart_wholesale.enquiry_form"><t t-set="kind" t-value="&apos;{kind}&apos;"/></t>
        </section>'''


def reach_cards(cards, heading='How to Reach Us'):
    """Big contact cards. cards: [(icon, title, text, button label, href)]"""
    items = ''.join(f'''<div class="pm-reach">
                    {icon(ic, 'pm-reach__icon')}
                    <h3>{escape(t)}</h3>
                    <p>{escape(x)}</p>
                    {button(label, href)}
                </div>''' for ic, t, x, label, href in cards)
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-heading"><h2>{escape(heading)}</h2></div>
            <div class="pm-reach-grid">{items}</div>
        </section>'''


def info_band(icon_name, title, lines):
    """Navy band with an icon, a title and a few lines (e.g. business hours). lines: XHTML strings."""
    body = ''.join(f'<p>{l}</p>' for l in lines)
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-band">
                {icon(icon_name, 'pm-kit-band__icon')}
                <div><h2>{escape(title)}</h2>{body}</div>
            </div>
        </section>'''


def text_section(title, body, subtitle=''):
    """Plain editable text block. body: XHTML."""
    sub = f'<p class="pm-kit-text__sub">{escape(subtitle)}</p>' if subtitle else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-text"><h2>{escape(title)}</h2>{sub}{body}</div>
        </section>'''


# ---------------------------------------------------------------- Business pages kit

def benefit_cards(title, cards, sub=''):
    """Three-column cards. cards: [(icon, title, text)]"""
    items = ''.join(f'''<div class="pm-benefit">{icon(ic, 'pm-benefit__icon')}<h3>{escape(t)}</h3><p>{escape(x)}</p></div>'''
                    for ic, t, x in cards)
    sub_html = f'<p>{escape(sub)}</p>' if sub else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-heading"><h2>{escape(title)}</h2>{sub_html}</div>
            <div class="pm-benefits">{items}</div>
        </section>'''


def icon_tiles(title, tiles, sub=''):
    """Small icon + label tiles. tiles: [(icon, label)]"""
    items = ''.join(f'''<li>{icon(ic, 'pm-tiles__icon')}<span>{escape(t)}</span></li>''' for ic, t in tiles)
    sub_html = f'<p>{escape(sub)}</p>' if sub else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-heading"><h2>{escape(title)}</h2>{sub_html}</div>
            <ul class="pm-tiles">{items}</ul>
        </section>'''


def qa_accordion(title, uid, items):
    """Short questions and answers as an Odoo Accordion block (editable), closed.
    items: [(question, answer XHTML)]"""
    rows = ''.join(f'''<div class="accordion-item position-relative z-1" data-name="Accordion Item">
                        <button type="button" id="{uid}-{i}-btn" class="accordion-header accordion-button collapsed justify-content-between gap-2 bg-transparent fw-bold text-decoration-none text-reset transition-none" data-bs-target="#{uid}-{i}" aria-controls="{uid}-{i}" data-bs-toggle="collapse" aria-expanded="false"><span class="flex-grow-1">{escape(q)}</span></button>
                        <div id="{uid}-{i}" class="accordion-collapse collapse" role="region" aria-labelledby="{uid}-{i}-btn">
                            <div class="accordion-body">{a}</div>
                        </div>
                    </div>''' for i, (q, a) in enumerate(items, 1))
    return f'''<section class="container pm-kit-section pm-qa">
            <div class="pm-kit-heading"><h2>{escape(title)}</h2></div>
            <div class="s_accordion" data-name="Accordion">
                <div class="accordion pm-legal-accordion">{rows}</div>
            </div>
        </section>'''


def cta_band(title, text, cta, image, alt):
    """Navy closing band with a button and a photo. cta: (label, href); image: path under static/src/img."""
    return f'''<section class="container pm-kit-section">
            <div class="pm-cta-band">
                <div class="pm-cta-band__copy">
                    <h2>{escape(title)}</h2>
                    <p>{escape(text)}</p>
                    {button(*cta)}
                </div>
                <img class="pm-cta-band__img" src="/petmart_theme/static/src/img/{image}" alt={quoteattr(alt)} loading="lazy"/>
            </div>
        </section>'''


# ---------------------------------------------------------------- Company pages kit (About Us, ...)

def img_tag(image, alt, cls=''):
    """Photo from petmart_theme/static/src/img (staff replace it in the website editor)."""
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="/petmart_theme/static/src/img/{image}" alt={quoteattr(alt)} loading="lazy"/>'


def check_list(items, cols=1, wide_last=False):
    """Bulleted list with check icons. items: [text]. wide_last: the last item runs across all columns
    (for one long item in a two-column list)."""
    lis = ''.join(f'<li{" class=\"pm-check__wide\"" if wide_last and i == len(items) - 1 else ""}>'
                  f'{icon("check", "pm-check__icon")}<span>{escape(t)}</span></li>' for i, t in enumerate(items))
    return f'<ul class="pm-check pm-check--cols{cols}">{lis}</ul>'


def intro_stat(paras, stat, stat_label, stat_note=''):
    """Lead paragraphs beside a navy statistic card. paras: XHTML strings."""
    body = ''.join(f'<p>{x}</p>' for x in paras)
    note = f'<p>{escape(stat_note)}</p>' if stat_note else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-intro-stat">
                <div class="pm-intro-stat__copy">{body}</div>
                <div class="pm-stat-card"><b>{escape(stat)}</b><span>{escape(stat_label)}</span>{note}</div>
            </div>
        </section>'''


def split_section(title, body, image, alt, reverse=False, eyebrow='', extra=''):
    """Text beside a photo. body: XHTML."""
    eb = f'<span class="pm-kit-eyebrow">{escape(eyebrow)}</span>' if eyebrow else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-split{' pm-split--reverse' if reverse else ''}">
                <div class="pm-split__copy">{eb}<h2>{escape(title)}</h2>{body}{extra}</div>
                <div class="pm-split__media">{img_tag(image, alt)}</div>
            </div>
        </section>'''


def photo_hero(title, tagline, intro, trail, actions, image, alt):
    """White page header with a photo cut diagonally on the right and an orange edge (client's Careers design)."""
    return f'''<section class="pm-photo-hero">
            <div class="pm-photo-hero__media">{img_tag(image, alt).replace(' loading="lazy"', '')}</div>
            <div class="container">
                <div class="pm-photo-hero__copy">
                    {breadcrumb(trail)}
                    <h1>{escape(title)}</h1>
                    <p class="pm-photo-hero__tagline">{escape(tagline)}</p>
                    <p>{escape(intro)}</p>
                    {buttons(actions)}
                </div>
            </div>
        </section>'''


def action_cards(cards):
    """Two side-by-side cards with an icon, text and a button. cards: [(icon, title, body XHTML, label, href)]"""
    items = ''.join(f'''<div class="pm-choice{' pm-choice--blue' if i == 0 else ''}">{icon(ic, 'pm-choice__icon')}
                    <div><h2>{escape(t)}</h2>{body}{button(label, href, 'navy')}</div></div>'''
                    for i, (ic, t, body, label, href) in enumerate(cards))
    return f'<section class="container pm-kit-section"><div class="pm-choices">{items}</div></section>'


def mv_cards(cards):
    """Side-by-side statement cards (mission / vision). cards: [(icon, title, text)]"""
    items = ''.join(f'''<div class="pm-mv{' pm-mv--navy' if i == 0 else ''}">{icon(ic, 'pm-mv__icon')}<h2>{escape(t)}</h2><p>{escape(x)}</p></div>'''
                    for i, (ic, t, x) in enumerate(cards))
    return f'<section class="container pm-kit-section"><div class="pm-mvs">{items}</div></section>'


# Nigeria's outline (Natural Earth, public domain) with the distribution routes from Lagos, as in the client's design
NIGERIA_MAP = '''<svg class="pm-ngmap" viewBox="-6 -6 372 304" role="img" aria-label="Map of Nigeria: orders are distributed nationwide from Lagos"><path class="pm-ngmap__land" d="M326.1 7.4L330.8 13.8L335.8 20.7L339.7 26.1L342.5 40.1L342.8 42.8L343.0 44.0L343.3 45.1L343.6 47.0L345.9 47.8L350.1 48.2L353.2 49.6L355.0 51.8L355.2 52.2L356.1 54.0L356.4 55.2L356.1 58.9L355.5 63.6L354.4 66.6L355.0 70.8L354.8 72.5L354.4 73.7L352.5 75.1L349.9 76.5L343.8 80.5L342.0 81.0L339.5 81.1L337.2 82.1L334.6 84.3L328.9 92.3L324.0 100.3L322.3 107.0L320.4 113.4L316.1 117.4L315.5 119.7L315.4 121.0L315.2 124.1L314.7 129.1L314.0 131.6L313.3 132.3L308.7 133.8L306.1 135.7L304.5 139.4L303.9 143.4L302.9 147.9L302.4 151.9L301.7 154.0L300.2 156.1L297.8 158.5L295.8 159.8L290.5 160.6L287.7 165.9L285.4 170.0L285.4 171.7L283.1 180.2L279.3 186.7L279.0 188.9L279.0 190.8L274.1 196.5L272.9 198.1L271.6 200.3L272.8 202.4L274.2 204.4L274.4 205.0L272.2 206.8L268.4 209.9L266.1 211.8L265.6 212.9L265.2 217.6L264.6 218.8L263.0 220.6L260.8 222.5L258.5 224.0L255.9 225.0L253.4 225.4L252.0 224.8L251.3 223.3L249.9 217.6L249.1 216.3L247.5 215.2L244.3 212.0L241.1 208.8L237.2 206.6L236.4 206.8L235.7 207.4L234.6 210.6L233.6 211.8L231.5 212.2L227.9 212.2L225.3 211.7L224.8 211.1L224.2 209.7L223.5 208.6L220.4 210.9L215.5 214.4L213.9 215.0L212.7 215.7L211.1 219.0L209.2 222.5L206.6 224.4L204.2 225.9L202.7 227.3L200.7 228.9L196.7 232.9L191.4 238.2L189.5 241.0L187.7 245.1L186.6 249.6L185.5 254.6L183.7 262.6L181.2 267.1L179.0 270.7L177.3 273.5L176.5 275.8L176.1 275.8L175.3 276.7L172.8 276.1L171.7 274.1L170.1 273.7L167.5 270.8L166.9 271.3L169.7 278.8L168.7 281.8L160.8 281.8L154.1 282.8L149.5 282.7L147.1 281.7L146.1 278.8L145.7 279.1L145.5 280.6L144.0 281.8L138.8 282.1L136.5 280.1L134.6 278.0L132.6 277.0L132.9 277.9L135.2 280.0L135.0 283.1L130.8 286.6L128.1 286.8L126.5 285.3L125.6 282.8L125.2 279.1L124.1 276.7L123.5 276.7L124.0 278.9L124.2 280.7L124.2 284.4L126.2 287.3L123.2 288.2L121.9 288.2L119.5 288.3L119.0 287.2L118.6 284.8L117.9 284.2L117.2 288.2L115.6 288.5L114.4 288.5L109.6 289.4L108.6 289.2L108.3 288.5L108.9 287.3L108.8 285.5L107.1 286.9L106.8 289.7L105.9 290.2L103.0 289.8L99.9 288.3L98.0 286.9L94.8 284.8L88.5 279.1L87.5 276.5L85.7 273.3L84.4 270.1L82.5 264.6L83.1 264.2L84.5 264.7L85.2 263.9L82.6 263.3L82.1 262.6L81.9 260.7L82.0 258.4L84.1 257.5L86.0 257.1L86.9 255.7L87.4 254.3L82.5 256.4L78.0 254.0L77.0 252.5L77.5 251.3L79.7 251.2L82.8 251.3L84.6 250.1L83.5 249.8L81.5 249.8L80.7 249.1L80.8 247.3L80.2 247.7L79.3 249.2L76.2 250.4L74.4 249.2L74.3 246.6L73.9 245.5L72.4 244.6L67.0 237.7L60.3 232.0L54.3 228.0L45.2 226.2L26.3 226.2L25.2 225.7L26.4 224.8L28.0 224.2L34.1 221.0L33.1 220.6L26.8 222.6L24.6 222.7L21.8 226.6L5.1 227.2L3.2 227.4L3.2 225.7L4.0 220.6L4.6 218.6L5.2 217.1L4.5 215.3L3.9 212.9L3.6 209.1L4.4 207.9L4.6 206.5L4.5 204.2L4.5 196.6L4.9 195.8L5.5 195.2L5.5 194.2L4.5 192.2L3.5 190.0L3.6 186.8L3.2 183.7L2.5 182.3L3.0 177.0L3.3 170.3L3.1 167.3L3.7 165.2L4.0 160.1L3.9 155.0L5.2 147.0L8.8 146.7L13.2 146.0L15.1 142.8L16.2 138.9L15.9 134.9L16.7 133.7L18.5 131.5L21.6 128.5L21.5 125.1L22.4 124.1L23.8 123.3L26.0 122.9L28.4 121.3L29.7 118.4L31.0 113.7L28.9 110.4L29.0 109.7L29.8 108.0L31.0 106.2L32.0 105.7L34.3 106.1L34.7 106.0L35.1 105.4L36.6 100.3L36.4 98.9L34.3 95.4L33.9 93.0L33.6 89.3L33.1 86.1L32.5 84.9L31.3 83.9L30.8 83.2L26.3 76.6L26.4 73.5L28.3 69.5L29.5 67.6L31.2 66.5L31.5 65.6L31.0 64.5L30.2 63.7L30.0 61.9L30.2 60.7L30.8 59.4L30.6 56.7L30.6 52.4L30.9 46.3L31.0 42.6L34.6 39.8L39.9 35.2L42.6 30.5L44.1 26.8L45.9 14.8L47.1 14.0L48.7 13.5L54.0 9.1L58.1 7.4L61.2 6.5L65.9 5.7L68.8 6.0L74.1 6.2L78.3 5.8L81.8 3.4L83.4 2.7L85.7 2.3L95.9 5.5L106.2 8.6L108.1 8.3L109.6 8.7L112.2 10.4L116.0 13.9L118.2 16.2L119.3 17.6L124.6 25.3L126.5 27.2L128.5 28.3L130.5 28.6L132.1 28.5L133.5 27.6L135.5 25.9L138.5 25.1L141.0 25.3L153.7 18.4L155.0 18.3L158.7 18.8L162.8 19.8L173.5 26.7L182.2 31.3L188.4 32.8L195.6 33.9L207.9 34.2L217.2 24.4L220.6 22.3L224.7 20.4L226.1 20.1L233.4 18.6L247.7 17.4L261.1 17.9L263.7 18.3L269.4 19.6L278.2 22.7L282.0 25.8L288.0 26.3L292.2 25.7L293.6 22.7L297.9 18.7L301.0 17.1L304.3 15.0L309.6 12.5L313.9 11.3L317.7 8.4L320.8 7.4L326.1 7.4Z"/><path class="pm-ngmap__route" d="M23.1 222.9L38.5 197.1L78.2 26.7L175.4 58.5L312.6 63.6L292.7 142.5L186.4 121.5L144.9 146.7L145.2 225.0L130.7 273.9"/><g class="pm-ngmap__dots"><circle cx="38.5" cy="197.1" r="4"/><circle cx="78.2" cy="26.7" r="4"/><circle cx="175.4" cy="58.5" r="4"/><circle cx="312.6" cy="63.6" r="4"/><circle cx="292.7" cy="142.5" r="4"/><circle cx="186.4" cy="121.5" r="4"/><circle cx="144.9" cy="146.7" r="4"/><circle cx="145.2" cy="225.0" r="4"/><circle cx="130.7" cy="273.9" r="4"/></g><circle class="pm-ngmap__lagos" cx="23.1" cy="222.9" r="8"/><text class="pm-ngmap__name" x="215" y="112">NIGERIA</text><text class="pm-ngmap__city" x="21.1" y="247.9">Lagos</text></svg>'''


def stat_band(title, stat, stat_label, paras, icon_name='truck', art=''):
    """Navy band: big statistic on one side, title and paragraphs on the other. art: XHTML shown
    in place of the icon (e.g. NIGERIA_MAP)."""
    body = ''.join(f'<p>{x}</p>' for x in paras)
    return f'''<section class="container pm-kit-section">
            <div class="pm-stat-band{' pm-stat-band--art' if art else ''}">
                <div class="pm-stat-band__stat">{art or icon(icon_name, 'pm-stat-band__icon')}<b>{escape(stat)}</b><span>{escape(stat_label)}</span></div>
                <div class="pm-stat-band__copy"><h2>{escape(title)}</h2>{body}</div>
            </div>
        </section>'''


def check_grid(title, items, sub=''):
    """Cards with a check icon, four per row. items: [text]"""
    cards = ''.join(f'<li>{icon("check", "pm-check-grid__icon")}<span>{escape(t)}</span></li>' for t in items)
    sub_html = f'<p>{escape(sub)}</p>' if sub else ''
    return f'''<section class="container pm-kit-section">
            <div class="pm-kit-heading"><h2>{escape(title)}</h2>{sub_html}</div>
            <ul class="pm-check-grid">{cards}</ul>
        </section>'''


def closing_band(title, paras, taglines, actions, signoff):
    """Navy closing section: text, bold taglines, buttons and the contact sign-off.
    actions: [(label, href, style)]; signoff: XHTML."""
    body = ''.join(f'<p>{x}</p>' for x in paras)
    tags = ''.join(f'<b>{escape(t)}</b>' for t in taglines)
    return f'''<section class="container pm-kit-section">
            <div class="pm-closing">
                <h2>{escape(title)}</h2>{body}
                <p class="pm-closing__tags">{tags}</p>
                {buttons(actions)}
                <div class="pm-closing__signoff">{signoff}</div>
            </div>
        </section>'''


# ---------------------------------------------------------------- FAQ kit

def faq_search(placeholder='Search frequently asked questions…'):
    """Search box (filters the questions on the page as you type; see petmart.js)."""
    return f'''<div class="pm-faq-search o_not_editable" contenteditable="false">
                {icon('search')}
                <input type="search" placeholder={quoteattr(placeholder)} aria-label="Search frequently asked questions" autocomplete="off"/>
            </div>'''


def faq_topics(topics, heading='Browse by Topic'):
    """Tiles linking to each topic. topics: [(key, icon, title, short title, questions)]"""
    tiles = ''.join(f'''<a class="pm-faq-topic" href="#faq-{key}">{icon(ic, 'pm-faq-topic__icon')}<span>{escape(short)}</span></a>'''
                    for key, ic, _t, short, _q in topics)
    return f'''<section class="container pm-kit-section pm-faq-browse">
            <div class="pm-kit-heading"><h2>{escape(heading)}</h2></div>
            <div class="pm-faq-topics">{tiles}</div>
        </section>'''


def faq_popular(questions, heading='Popular Questions'):
    """Shortcuts that open a question in the full list. questions: [(number, question)]"""
    items = ''.join(f'''<li><a href="#faq-{n}"><span>{escape(q)}</span>{icon('arrow-right')}</a></li>''' for n, q in questions)
    return f'''<section class="container pm-kit-section pm-faq-browse">
            <div class="pm-kit-heading"><h2>{escape(heading)}</h2></div>
            <ul class="pm-faq-popular">{items}</ul>
        </section>'''


def faq_list(topics):
    """All questions, grouped by topic, each topic an Odoo Accordion block (staff can add,
    remove and move questions in the editor), all closed. Question ids: faq-<number>."""
    groups = []
    for key, ic, title, _short, questions in topics:
        items = ''.join(f'''<div class="accordion-item position-relative z-1 pm-faq-item" data-name="Accordion Item">
                        <button type="button" id="faq-{n}-btn" class="accordion-header accordion-button collapsed justify-content-between gap-2 bg-transparent fw-bold text-decoration-none text-reset transition-none" data-bs-target="#faq-{n}" aria-controls="faq-{n}" data-bs-toggle="collapse" aria-expanded="false"><span class="flex-grow-1">{escape(q)}</span></button>
                        <div id="faq-{n}" class="accordion-collapse collapse" role="region" aria-labelledby="faq-{n}-btn">
                            <div class="accordion-body">{answer}</div>
                        </div>
                    </div>''' for n, q, answer in questions)
        groups.append(f'''<div id="faq-{key}" class="pm-faq-group">
                    <h2 class="pm-faq-group__title">{icon(ic)}{escape(title)}</h2>
                    <div class="s_accordion" data-name="Accordion">
                        <div class="accordion pm-legal-accordion">{items}</div>
                    </div>
                </div>''')
    return f'''<section class="container pm-kit-section pm-faq">
            <div class="pm-legal-tools">
                <span class="pm-faq-count" aria-live="polite"></span>
                <button type="button" class="pm-legal-expand" data-pm-legal="open">Expand all</button>
                <button type="button" class="pm-legal-expand" data-pm-legal="close">Collapse all</button>
            </div>
            {''.join(groups)}
            <p class="pm-faq-empty" hidden="hidden">No questions match your search. Try another word, or <a href="/contact-us">contact our business support team</a>.</p>
        </section>'''


# Where the "Button:" lines of the client's documents lead
LINKS = {
    'Open a Wholesale Account': '/web/signup',
    'Open Wholesale Account': '/web/signup',
    'Sign In': '/web/login',
    'My Account': '/my',
    'Reset Password': '/web/reset_password',
    'Contact Business Support': '/contact-us#pm-enquiry-form',
    'Contact Payment Support': '/contact-us#pm-enquiry-form',
    'Business Enquiries': '/contact-us#pm-enquiry-form',
    'Contact Us': '/contact-us',
    'Account & Registration': '/account-registration',
    'Ordering & Payments': '/ordering-payments',
    'Shipping & Delivery': '/shipping-delivery',
    'Browse Products': '/shop',
    'Resource Center': '/resource-center',
    'Chat With Us': WHATSAPP,
    'Start Shopping': '/shop',
    'Shop Wholesale': '/shop',
    'My Orders': '/my/orders',
    'Reorder': '/reorder',
    'FAQs': '/faq',
    'Terms & Conditions': '/terms-and-conditions-of-sale',
    'Report a Technical Issue': '#pm-support-form',  # form section on /technical-support (step 6)
}


def doc_buttons(labels):
    """Buttons named in the client's document: first orange, the rest blue."""
    return [(label, LINKS[label], 'orange' if i == 0 else 'blue') for i, label in enumerate(labels)]


# ---------------------------------------------------------------- Legal kit

def legal_body(sections, uid, summary=None, related=None, toc=True):
    """Numbered sections as Odoo's own Accordion block (staff can add, remove and move
    sections in the editor), all closed, with a clickable contents list.
    sections: [(title, xhtml), ...]; summary: [(title, text), ...] compact blocks;
    toc=False: single column without the contents list."""
    toc_html = ''.join(f'<li><a href="#{uid}-{i}">{escape(t)}</a></li>' for i, (t, _) in enumerate(sections, 1))
    items = []
    for i, (title, body) in enumerate(sections, 1):
        items.append(f'''<div class="accordion-item position-relative z-1" data-name="Accordion Item">
                        <button type="button" id="{uid}-{i}-btn" class="accordion-header accordion-button collapsed justify-content-between gap-2 bg-transparent fw-bold text-decoration-none text-reset transition-none" data-bs-target="#{uid}-{i}" aria-controls="{uid}-{i}" data-bs-toggle="collapse" aria-expanded="false"><span class="flex-grow-1">{i}. {escape(title)}</span></button>
                        <div id="{uid}-{i}" class="accordion-collapse collapse" role="region" aria-labelledby="{uid}-{i}-btn">
                            <div class="accordion-body">{body}</div>
                        </div>
                    </div>''')
    summary_html = ''
    if summary:
        summary_html = '<div class="pm-legal-summary">%s</div>' % ''.join(
            f'<div><b>{escape(t)}</b><p>{escape(x)}</p></div>' for t, x in summary)
    related_html = ''
    if related:
        related_html = '<p class="pm-legal-related"><b>Related policies:</b> %s</p>' % ' · '.join(
            f'<a href={quoteattr(h)}>{escape(l)}</a>' for l, h in related)
    return f'''<section class="container pm-kit-section pm-legal">
            {summary_html}
            <div class="pm-legal-layout{'' if toc else ' pm-legal-layout--single'}">
                {f'<aside class="pm-legal-toc"><b>Contents</b><ol>{toc_html}</ol></aside>' if toc else ''}
                <div class="pm-legal-main">
                    <div class="pm-legal-tools">
                        <button type="button" class="pm-legal-expand" data-pm-legal="open">Expand all</button>
                        <button type="button" class="pm-legal-expand" data-pm-legal="close">Collapse all</button>
                        <button type="button" class="pm-legal-print" onclick="window.print()">{icon('printer')}Print</button>
                    </div>
                    <div class="s_accordion" data-name="Accordion">
                        <div class="accordion pm-legal-accordion">
                    {''.join(items)}
                        </div>
                    </div>
                    {related_html}
                </div>
            </div>
        </section>'''


def policy_dates(policy):
    """Effective date, last updated and version of a legal page, from its current
    petmart.policy.version (Website > Legal & Policies > Policy Versions)."""
    return f'<t t-call="petmart_wholesale.policy_dates"><t t-set="policy" t-value="{policy!r}"/></t>'


# ---------------------------------------------------------------- page wrapper

def page_xml(key, url, name, seo_title, description, body, page_class):
    """Full data file for one page."""
    view_id = 'page_%s' % key
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!-- GENERATED by tools/pages/build.py from tools/pages/content/{key}.py: edit that file, then rebuild. -->
<odoo>
    <template id="{view_id}" name={quoteattr('PETSMART page: ' + name)}>
        <t t-call="website.layout">
            <div id="wrap" class="pm-kit {page_class}">
        {body}
            </div>
        </t>
    </template>

    <!-- noupdate: staff changes to the URL, SEO title or description survive upgrades -->
    <data noupdate="1">
        <record id="{view_id}_page" model="website.page">
            <field name="url">{escape(url)}</field>
            <field name="view_id" ref="{view_id}"/>
            <field name="is_published">True</field>
            <field name="website_indexed">True</field>
            <field name="website_meta_title">{escape(seo_title)}</field>
            <field name="website_meta_description">{escape(description)}</field>
        </record>
    </data>
</odoo>
'''
