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


# The client's own map drawing, traced from their About Us design (Dec 2026)
NIGERIA_MAP = '''<svg class="pm-ngmap" viewBox="165 95 1300 785" role="img" aria-label="Map of Nigeria: orders are distributed nationwide from Lagos"><path class="pm-ngmap__land" d="M212 621C212 618 211 609 210 603C210 597 209 591 209 585C208 579 206 573 206 567C206 561 206 555 207 549C207 543 208 537 210 531C212 525 214 519 219 514C223 510 230 508 235 504C239 500 243 495 246 490C249 485 249 479 252 474C255 469 260 465 265 461C270 458 277 455 281 451C284 446 284 440 286 435C288 429 289 423 292 418C295 414 300 410 303 406C306 401 309 395 309 390C310 384 308 377 305 371C302 365 297 361 293 356C289 351 284 347 282 342C281 336 284 329 285 323C286 317 288 311 289 305C291 298 292 293 293 287C293 281 292 274 294 269C295 264 298 259 302 254C306 250 312 247 316 242C321 238 326 234 329 230C333 225 336 220 339 215C341 210 343 205 344 200C346 195 347 189 349 184C352 179 355 174 360 170C364 166 369 162 375 159C380 156 386 153 392 150C398 148 404 146 410 146C415 145 421 146 427 146C433 145 439 146 445 146C451 145 457 145 463 144C469 144 474 143 480 142C486 141 491 140 497 139C502 138 508 137 514 136C519 135 525 134 530 133C536 132 542 131 548 132C554 132 560 133 566 134C572 135 579 137 585 138C591 140 597 141 602 143C608 145 613 147 618 150C623 152 628 154 633 157C638 160 643 163 648 166C653 168 657 171 662 174C667 176 672 180 678 181C683 182 689 181 695 180C701 178 708 175 714 173C720 170 725 167 730 165C736 163 741 162 747 161C752 159 758 158 763 157C769 157 775 157 781 157C787 158 794 159 800 161C806 162 812 164 818 166C824 167 829 170 835 171C840 173 846 174 851 175C857 177 862 178 868 179C874 180 879 181 885 182C891 182 896 183 902 184C908 184 914 185 920 184C926 183 932 181 938 179C944 176 950 172 956 169C961 167 966 164 971 161C976 159 981 157 986 155C992 153 997 151 1002 149C1008 148 1013 147 1019 146C1024 145 1030 144 1036 144C1042 144 1048 144 1054 144C1060 143 1066 144 1072 144C1078 144 1084 144 1090 145C1096 145 1102 146 1108 146C1114 147 1121 147 1127 148C1133 149 1139 150 1145 151C1151 153 1157 154 1162 156C1168 157 1173 159 1179 161C1184 162 1190 163 1196 164C1202 164 1207 165 1214 164C1220 162 1226 160 1232 157C1238 154 1244 151 1249 148C1254 145 1259 142 1264 140C1269 138 1274 136 1280 134C1285 132 1290 130 1295 128C1300 127 1306 124 1312 124C1318 124 1324 124 1330 126C1336 128 1342 132 1347 135C1353 139 1357 144 1361 149C1365 154 1368 159 1372 165C1375 170 1378 176 1381 181C1384 186 1386 192 1389 197C1393 202 1397 206 1402 210C1407 213 1414 213 1420 216C1426 219 1432 221 1436 226C1440 231 1442 238 1442 245C1443 251 1441 260 1440 266C1439 273 1438 279 1435 284C1432 290 1427 295 1422 299C1417 304 1411 307 1406 310C1401 313 1395 315 1390 318C1384 321 1377 323 1373 327C1368 331 1365 335 1361 340C1358 345 1354 351 1352 356C1350 362 1349 368 1348 374C1346 379 1345 385 1343 390C1341 395 1339 400 1336 405C1334 410 1331 415 1327 420C1324 424 1319 428 1315 432C1310 436 1304 439 1299 443C1295 447 1290 451 1287 456C1285 462 1286 468 1286 474C1285 480 1286 486 1285 492C1283 497 1279 501 1276 506C1272 511 1269 515 1266 520C1263 525 1262 530 1259 535C1256 540 1253 545 1249 549C1245 553 1239 557 1234 560C1229 564 1223 566 1217 570C1212 573 1207 576 1203 581C1199 586 1198 592 1195 598C1193 603 1192 609 1189 614C1187 620 1185 624 1182 629C1180 634 1177 639 1175 644C1172 649 1170 654 1167 659C1164 664 1162 669 1159 674C1155 678 1152 683 1148 687C1144 692 1140 696 1135 700C1131 704 1126 708 1120 711C1115 714 1109 717 1103 719C1097 720 1089 719 1083 718C1077 717 1070 716 1064 714C1058 712 1053 708 1047 706C1042 704 1037 702 1031 701C1025 700 1019 702 1013 702C1007 701 1001 700 995 699C989 699 983 699 977 700C971 701 965 704 959 707C954 710 949 715 944 718C939 721 934 724 929 726C924 729 919 731 914 733C909 735 903 736 898 738C893 740 888 742 883 746C879 749 874 753 870 758C867 763 865 770 862 776C860 782 858 788 855 793C853 799 849 803 846 807C842 812 839 817 835 821C830 825 826 830 821 833C816 836 810 840 803 841C797 843 790 842 783 842C777 842 771 840 765 840C759 840 752 839 747 841C742 843 738 849 733 852C728 854 723 856 717 856C711 856 705 854 699 853C692 851 686 849 680 849C674 849 668 851 662 852C656 854 651 856 646 857C640 858 634 859 628 858C622 858 616 856 609 855C603 853 597 850 591 848C586 845 581 843 576 840C571 837 566 835 561 831C556 828 552 825 547 821C543 817 539 812 535 807C531 803 528 797 524 792C520 787 516 782 513 777C509 772 506 767 503 762C499 757 496 752 492 748C488 744 483 739 478 736C474 732 468 729 462 726C457 723 451 722 446 719C440 717 435 715 431 712C426 710 422 706 420 704"/><g class="pm-ngmap__route"><path d="M300 600Q390 370 583 260"/><path d="M583 260Q730 262 862 293"/><path d="M862 293Q1000 325 1126 382"/><path d="M1126 382Q1075 540 946 632"/><path d="M946 632Q860 700 759 762"/><path d="M759 762Q680 690 583 616"/><path d="M583 616Q440 600 325 638"/></g><g class="pm-ngmap__dots"><circle cx="583" cy="260" r="25"/><circle cx="862" cy="293" r="25"/><circle cx="1126" cy="382" r="25"/><circle cx="583" cy="616" r="25"/><circle cx="946" cy="632" r="23"/><circle cx="759" cy="762" r="25"/></g><circle class="pm-ngmap__lagos" cx="276" cy="649" r="43"/><text class="pm-ngmap__city" x="278" y="762">Lagos</text><text class="pm-ngmap__name" x="742" y="516">NIGERIA</text></svg>'''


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
