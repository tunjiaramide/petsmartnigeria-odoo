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


def banner(eyebrow, title, tagline='', intro='', icon_name=None, trail=None, extra=''):
    """Compact navy page header."""
    art = icon(icon_name, 'pm-kit-banner__icon') if icon_name else ''
    return f'''<section class="pm-kit-banner">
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


def mv_cards(cards):
    """Side-by-side statement cards (mission / vision). cards: [(icon, title, text)]"""
    items = ''.join(f'''<div class="pm-mv{' pm-mv--navy' if i == 0 else ''}">{icon(ic, 'pm-mv__icon')}<h2>{escape(t)}</h2><p>{escape(x)}</p></div>'''
                    for i, (ic, t, x) in enumerate(cards))
    return f'<section class="container pm-kit-section"><div class="pm-mvs">{items}</div></section>'


def stat_band(title, stat, stat_label, paras, icon_name='truck'):
    """Navy band: big statistic on one side, title and paragraphs on the other."""
    body = ''.join(f'<p>{x}</p>' for x in paras)
    return f'''<section class="container pm-kit-section">
            <div class="pm-stat-band">
                <div class="pm-stat-band__stat">{icon(icon_name, 'pm-stat-band__icon')}<b>{escape(stat)}</b><span>{escape(stat_label)}</span></div>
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
