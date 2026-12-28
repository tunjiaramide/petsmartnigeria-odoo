import base64
import json
import re

from lxml import html as lxml_html
from markupsafe import Markup

from odoo import api, fields, models, tools
from odoo.exceptions import ValidationError
from odoo.tools import file_open
from odoo.tools.json import scriptsafe as json_scriptsafe

# Client's short disclaimers (Website & Newsletter Disclaimer brief, Dec 2026)
NEWSLETTER_DISCLAIMER = (
    "Information provided in this newsletter is intended for general informational, educational and promotional "
    "purposes only and does not constitute professional veterinary, medical, nutritional or business advice. "
    "Product information, pricing, promotions and availability may change without prior notice. PETS-MART does not "
    "guarantee the accuracy, completeness or specific outcomes associated with the information provided. Users are "
    "encouraged to independently verify information and seek appropriate professional guidance."
)


# The client's six categories (blog brief, December 2026): key, name, icon, subcategories
BLOG_CATEGORIES = [
    ('business', 'Pet Business & Retail Growth', 'chart', ['Starting a Pet Business', 'Veterinary Practice Growth', 'Sales & Marketing']),
    ('nutrition', 'Product Knowledge & Pet Nutrition', 'bowl', ['Pet Food', 'Therapeutic Diets', 'Nutritional Supplements']),
    ('vet', 'Veterinary & Pet Health Insights', 'medical', ['Preventive Healthcare', 'Parasite Control', 'Life-Stage Nutrition']),
    ('inventory', 'Inventory & Merchandising', 'box', ['Inventory Management', 'Expiry Management', 'Retail Merchandising']),
    ('brand', 'Brand Spotlight & New Arrivals', 'gift', ['Brand Education', 'Product Launches', 'New Products']),
    ('news', 'Industry News & Market Insights', 'bars', ['Nigerian Pet Industry', 'Market Trends', 'Business Opportunities']),
]
RESERVED_SLUGS = {'tag', 'page', 'articles', 'post', 'feed'}
WORDS_PER_MINUTE = 220


class BlogBlog(models.Model):
    """A blog is a category of the PETS-MART Blog."""
    _inherit = 'blog.blog'

    petmart_icon = fields.Selection([
        ('chart', "Growth chart"), ('bowl', "Food bowl"), ('medical', "Medical"), ('box', "Box"), ('gift', "Gift"),
        ('bars', "Bar chart"), ('paw', "Paw"), ('book', "Book"), ('users', "People"), ('truck', "Delivery"),
    ], "Icon", default='paw', help="Shown on the category card of the blog's first page.")
    petmart_subcategory_ids = fields.One2many('blog.tag', 'petmart_blog_id', "Subcategories")

    @api.model
    def _petmart_setup_blog(self):
        """Create the client's categories and subcategories, once. Staff own them afterwards."""
        params = self.env['ir.config_parameter'].sudo()
        if params.get_param('petmart.blog_categories_done'):
            return
        first = self.env.ref('website_blog.blog_blog_1', raise_if_not_found=False)
        for sequence, (key, name, icon, subcategories) in enumerate(BLOG_CATEGORIES, 1):
            vals = {'name': name, 'petmart_icon': icon, 'sequence': sequence, 'subtitle': False}
            blog = self.search([('name', '=', name)], limit=1)
            if not blog and key == 'business' and first and first.name in ('Our blog', 'PETS-MART Blog'):
                blog = first      # the blog made by the Blog app becomes the first category
            if blog:
                blog.write(vals)
            else:
                blog = self.create(vals)
            self.env['ir.model.data']._update_xmlids([
                {'xml_id': f'petmart_wholesale.blog_category_{key}', 'record': blog, 'noupdate': True}])
            for tag_name in subcategories:
                self.env['blog.tag']._petmart_get(tag_name).petmart_blog_id = blog
        params.set_param('petmart.blog_categories_done', '1')


class BlogTag(models.Model):
    _inherit = 'blog.tag'

    petmart_blog_id = fields.Many2one(
        'blog.blog', "Subcategory of", ondelete='set null', index='btree_not_null',
        help="Choose a category to list this tag as one of its subcategories on the blog's first page. "
             "Leave empty for an ordinary tag.")

    @api.model
    def _petmart_get(self, name):
        return self.search([('name', '=ilike', name)], limit=1) or self.create({'name': name})


class BlogPost(models.Model):
    _inherit = 'blog.post'

    petmart_slug = fields.Char(
        "Web address", copy=False, index=True,
        help="The end of the article's address: www.petsmartnigeria.com/blog/<web address>. Filled in from the title. "
             "Do not change it after the article has been published: links to the old address would stop working.")
    petmart_image = fields.Image(
        "Featured image", max_width=1600, max_height=1600,
        help="Shown at the top of the article, on the article cards and when the article is shared.")
    petmart_image_alt = fields.Char("Image description", help="Describes the picture for blind visitors and search engines.")
    petmart_featured = fields.Boolean("Featured article", help="Show it under Featured Articles on the blog's first page.")
    petmart_author = fields.Char("Shown author", default='PETS-MART LTD')
    petmart_author_role = fields.Char("Author's field", help="Optional, shown after the author's name.")
    petmart_read_time = fields.Char("Reading time", help="For example: 5–7 min read. Worked out from the length when empty.")
    petmart_topic_cards = fields.Html("Topic buttons", sanitize=False, translate=False, copy=False,
                                      help="Optional buttons under the featured image that jump to a section.")
    petmart_related_ids = fields.Many2many(
        'blog.post', 'petmart_blog_post_related_rel', 'post_id', 'related_id', "Related articles",
        help="Shown at the end of the article. When empty, articles with the same category or tags are shown.")

    petmart_disclaimer = fields.Boolean(
        "Show the educational disclaimer", default=True,
        help="Adds the short 'general information only' disclaimer, with a link to the full Website & Newsletter "
             "Disclaimer, under the article. Keep it on for educational, veterinary, product and informational posts.")

    # ------------------------------------------------------------------ web address
    @api.depends('petmart_slug')
    def _compute_website_url(self):
        super()._compute_website_url()
        for post in self:
            if post.id and post.petmart_slug:
                post.website_url = f'/blog/{post.petmart_slug}'

    @api.constrains('petmart_slug')
    def _check_petmart_slug(self):
        for post in self.filtered('petmart_slug'):
            if post.petmart_slug != self._petmart_clean_slug(post.petmart_slug):
                raise ValidationError(self.env._(
                    "The web address can only have lower-case letters, numbers and hyphens, and cannot end with a number."))
            if self.with_context(active_test=False).search_count(
                    [('petmart_slug', '=', post.petmart_slug), ('id', '!=', post.id)], limit=1):
                raise ValidationError(self.env._("Another article already uses the web address %s.", post.petmart_slug))

    @api.model
    def _petmart_clean_slug(self, text):
        slug = self.env['ir.http']._slugify(text or '')
        # "/blog/<something>-<number>" is how Odoo addresses a category
        return f'{slug}-article' if re.search(r'(^|-)\d+$', slug) or slug in RESERVED_SLUGS else slug

    def _petmart_unique_slug(self, text):
        base = slug = self._petmart_clean_slug(text) or 'article'
        n = 2
        while self.sudo().with_context(active_test=False).search_count(
                [('petmart_slug', '=', slug), ('id', 'not in', self.ids)], limit=1):
            slug = f'{base}-v{n}'
            n += 1
        return slug

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('content'):
                vals['content'] = self._petmart_anchor_headings(vals['content'])
        posts = super().create(vals_list)
        for post in posts.filtered(lambda p: not p.petmart_slug):
            post.petmart_slug = post._petmart_unique_slug(post.name)
        return posts

    def write(self, vals):
        if vals.get('content'):
            vals = dict(vals, content=self._petmart_anchor_headings(vals['content']))
        renamed = self.browse()
        if vals.get('name') and 'petmart_slug' not in vals:
            # the address follows the title until the article is first published
            renamed = self.filtered(
                lambda p: not p.published_date and p.petmart_slug == p._petmart_unique_slug(p.name))
        res = super().write(vals)
        for post in renamed:
            post.petmart_slug = post._petmart_unique_slug(post.name)
        for post in self.filtered(lambda p: not p.petmart_slug):
            post.petmart_slug = post._petmart_unique_slug(post.name)
        return res

    # ------------------------------------------------------------------ "In this article"
    @api.model
    def _petmart_parse(self, content):
        try:
            return lxml_html.fragment_fromstring(str(content or ''), create_parent='div')
        except (ValueError, TypeError):
            return None

    @api.model
    def _petmart_anchor_headings(self, content):
        """Give every main heading an id, so that "In this article" can link to it."""
        root = self._petmart_parse(content)
        if root is None:
            return content
        used, changed = set(), False
        for heading in root.iter('h2'):
            anchor = heading.get('id')
            if not anchor or anchor in used:
                base = anchor = 'sec-' + (self.env['ir.http']._slugify(heading.text_content()) or 'section')
                n = 2
                while anchor in used:
                    anchor = f'{base}-{n}'
                    n += 1
                heading.set('id', anchor)
                changed = True
            used.add(anchor)
        if not changed:
            return content
        return (root.text or '') + ''.join(lxml_html.tostring(child, encoding='unicode') for child in root)

    def _petmart_toc(self):
        """[(anchor, heading)] of the main headings; class pm-no-toc leaves one out."""
        root = self._petmart_parse(self.content)
        if root is None:
            return []
        return [(h.get('id'), h.text_content().strip()) for h in root.iter('h2')
                if h.get('id') and h.text_content().strip() and 'pm-no-toc' not in (h.get('class') or '')]

    # ------------------------------------------------------------------ display helpers
    def _petmart_read_label(self):
        if self.petmart_read_time:
            return self.petmart_read_time
        root = self._petmart_parse(self.content)
        words = len(root.text_content().split()) if root is not None else 0
        return self.env._("%s min read", max(1, round(words / WORDS_PER_MINUTE)))

    def _petmart_summary(self):
        return self.teaser_manual or self.subtitle or self.teaser

    def _petmart_image_url(self, width=1600):
        """Address of the featured image ('' when there is none)."""
        self.ensure_one()
        if self.petmart_image:
            unique = int((self.write_date or fields.Datetime.now()).timestamp())
            return f'/web/image/blog.post/{self.id}/petmart_image/{width}x0?unique={unique}'
        cover = json.loads(self.cover_properties or '{}').get('background-image', 'none')
        return cover[4:-1].strip('"\'') if cover.startswith('url(') else ''

    @api.model
    def _petmart_visible_domain(self):
        return [('website_published', '=', True), ('post_date', '<=', fields.Datetime.now())]

    def _petmart_related(self, limit=3):
        """The chosen related articles, topped up with the same category, the same tags, then the latest."""
        self.ensure_one()
        visible = self._petmart_visible_domain() + [('id', '!=', self.id)]
        found = self.petmart_related_ids.filtered_domain(visible)
        for extra in ([('blog_id', '=', self.blog_id.id)], [('tag_ids', 'in', self.tag_ids.ids)], []):
            if len(found) >= limit:
                break
            found |= self.search(visible + extra + [('id', 'not in', found.ids)], limit=limit - len(found), order='post_date desc')
        return found[:limit]

    def _petmart_breadcrumb(self):
        return [('Home', '/'), ('Blog', '/blog'), (self.blog_id.name, self.env['ir.http']._url_for(
            f"/blog/{self.env['ir.http']._slug(self.blog_id)}")), (self.name, self.website_url)]

    def _petmart_structured_data(self):
        """BlogPosting and BreadcrumbList for search engines."""
        self.ensure_one()
        base = self.get_base_url()
        image = self._petmart_image_url()
        company = self.env.company.sudo()
        publisher = {'@type': 'Organization', 'name': 'PETS-MART', 'url': base,
                     'logo': {'@type': 'ImageObject', 'url': f'{base}/logo.png?company={company.id}'}}
        article = {
            '@context': 'https://schema.org', '@type': 'BlogPosting',
            'headline': self.name[:110],
            'description': self.website_meta_description or self.subtitle or '',
            'mainEntityOfPage': base + self.website_url,
            'datePublished': self.post_date and self.post_date.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'dateModified': max(self.write_date, self.post_date or self.write_date).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'author': {'@type': 'Organization', 'name': self.petmart_author or 'PETS-MART LTD', 'url': base},
            'publisher': publisher,
            'articleSection': self.blog_id.name,
            'keywords': ', '.join(self.tag_ids.mapped('name')),
        }
        if image:
            article['image'] = [image if image.startswith('http') else base + image]
        crumbs = {
            '@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': n, 'name': name, 'item': base + url}
                                for n, (name, url) in enumerate(self._petmart_breadcrumb(), 1)],
        }
        return Markup(json_scriptsafe.dumps([article, crumbs]))

    def _default_website_meta(self):
        res = super()._default_website_meta()
        image = self._petmart_image_url(1200)
        if image:
            res['default_opengraph']['og:image'] = res['default_twitter']['twitter:image'] = image
        return res

    # ------------------------------------------------------------------ the client's first articles
    @api.model
    def _petmart_import_articles(self, folder):
        """Load the client's articles, published. Each one is loaded once: articles that staff
        edited or deleted are never touched again."""
        params = self.env['ir.config_parameter'].sudo()
        done = set((params.get_param('petmart.blog_articles_loaded') or '').split(','))
        with file_open(f'{folder}/articles.json', 'r') as f:
            articles = json.load(f)
        new = [a for a in articles if a['slug'] not in done]
        placeholder = re.compile(r'\{\{(brand|cat):(\w+)\}\}')

        def address(match):
            kind, key = match.groups()
            record = self.env.ref(('petmart_wholesale.' if kind == 'brand' else 'petmart_theme.') + key, raise_if_not_found=False)
            if not record:
                return '/shop'
            return f'/shop?brand={record.id}' if kind == 'brand' else f"/shop/category/{self.env['ir.http']._slug(record)}"

        Tag = self.env['blog.tag']
        for article in new:
            if self.with_context(active_test=False).search_count([('petmart_slug', '=', article['slug'])], limit=1):
                continue
            with file_open(f"{folder}/{article['slug']}.html", 'r') as f:
                content = placeholder.sub(address, f.read())
            with file_open(article['cover'], 'rb') as f:
                image = base64.b64encode(f.read())
            tags = Tag.browse()
            for name in article['subcategories'] + article['tags']:
                tags |= Tag._petmart_get(name)
            blog = self.env.ref(f"petmart_wholesale.blog_category_{article['category']}", raise_if_not_found=False)
            self.create({
                'name': article['name'],
                'petmart_slug': article['slug'],
                'subtitle': article['subtitle'],
                'teaser_manual': article['teaser'],
                'blog_id': (blog or self.env['blog.blog'].search([], limit=1)).id,
                'tag_ids': [(6, 0, tags.ids)],
                'content': content,
                'petmart_topic_cards': article['topic_cards'],
                'petmart_image': image,
                'petmart_image_alt': article['cover_alt'],
                'petmart_featured': article['featured'],
                'petmart_author': article['author'],
                'petmart_author_role': article['author_role'],
                'petmart_read_time': article['read_time'],
                'website_meta_title': article['meta_title'],
                'website_meta_description': article['meta_description'],
                'website_meta_keywords': article['meta_keywords'],
                'is_published': True,
            })
        for article in new:
            post = self.search([('petmart_slug', '=', article['slug'])], limit=1)
            post.petmart_related_ids = self.search([('petmart_slug', 'in', article['related'])])
        if new:
            params.set_param('petmart.blog_articles_loaded', ','.join(sorted((done | {a['slug'] for a in new}) - {''})))


class MailMail(models.Model):
    _inherit = 'mail.mail'

    def _prepare_outgoing_body(self):
        """Every Email Marketing mailing (newsletter) ends with the client's short disclaimer."""
        body = super()._prepare_outgoing_body()
        if body and self.mailing_id and self.mailing_id.mailing_type == 'mail':
            base_url = self.mailing_id.get_base_url()
            disclaimer = Markup(
                '<div style="max-width:600px;margin:24px auto 0;padding:12px 16px;border-top:1px solid #e1e8f5;'
                'font-family:Arial,sans-serif;font-size:11px;line-height:1.5;color:#5d6b8a;text-align:left;">'
                '<b>Disclaimer:</b> %s <a href="%s/website-newsletter-disclaimer" style="color:#1a47b8;">'
                'Read our full Website &amp; Newsletter Disclaimer.</a></div>'
            ) % (NEWSLETTER_DISCLAIMER, base_url)
            body = tools.mail.append_content_to_html(body, disclaimer, plaintext=False)
        return body
