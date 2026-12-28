from odoo import fields, http
from odoo.http import request

from odoo.addons.website_blog.controllers.main import WebsiteBlog


def sitemap_articles(env, rule, qs):
    """Published articles, under their own address."""
    domain = env['website'].get_current_website().website_domain()
    for post in env['blog.post'].sudo().search(list(domain) + env['blog.post']._petmart_visible_domain()):
        if not qs or qs.lower() in post.website_url:
            yield {'loc': post.website_url, 'lastmod': post.write_date.date()}


class PetmartBlog(WebsiteBlog):
    """PETS-MART Blog: own first page, list pages and article page; articles at /blog/<web address>."""

    def _petmart_swap(self, response, template, **values):
        """Show Odoo's page values with our own template (redirects pass through)."""
        if getattr(response, 'template', None):
            response.template = template
            response.qcontext.update(values)
        return response

    @http.route()
    def blog(self, blog=None, tag=None, page=1, search=None, **opt):
        Post = request.env['blog.post']
        website_domain = list(request.website.website_domain())
        if not blog and not tag and not search and page == 1 and not opt.get('date_begin') and not opt.get('state'):
            blogs = request.env['blog.blog'].search(website_domain, order='sequence, id')
            visible = website_domain + Post._petmart_visible_domain()
            featured = Post.search(visible + [('petmart_featured', '=', True)], limit=2, order='post_date desc, id')
            latest = Post.search(visible + [('id', 'not in', featured.ids)], limit=3, order='post_date desc, id desc')
            return request.render('petmart_wholesale.blog_landing', {
                'blogs': blogs, 'featured': featured, 'latest': latest,
            })
        response = super().blog(blog=blog, tag=tag, page=page, search=search, **opt)
        tag_record = request.env['blog.tag']
        if tag:
            tag_record = tag_record.browse(request.env['ir.http']._unslug(tag)[1] or 0).exists()
        return self._petmart_swap(response, 'petmart_wholesale.blog_list', pm_tag=tag_record)

    @http.route(['/blog/articles', '/blog/articles/page/<int:page>'], type='http', auth='public', website=True, sitemap=True)
    def petmart_all_articles(self, page=1, **opt):
        blogs = request.env['blog.blog'].search(request.website.website_domain(), order='sequence, id')
        values = self._prepare_blog_values(blogs=blogs, page=page)
        return request.render('petmart_wholesale.blog_list', dict(values, pm_tag=request.env['blog.tag']))

    @http.route(sitemap=False)
    def blog_post(self, blog, blog_post, **post):
        """Odoo's own address (/blog/<category>/<article>) leads to the article's web address."""
        if blog_post.petmart_slug:
            query = request.httprequest.query_string.decode()
            return request.redirect(blog_post.website_url + (f'?{query}' if query else ''), code=301)
        return self._petmart_article(blog_post, **post)

    @http.route('/blog/<string:slug>', type='http', auth='public', website=True, sitemap=sitemap_articles)
    def petmart_article(self, slug, **post):
        Post = request.env['blog.post']
        article = Post.search([('petmart_slug', '=', slug)] + list(request.website.website_domain()), limit=1)
        designer = request.env.user.has_group('website.group_website_designer')
        if article and (designer or (article.website_published and article.post_date <= fields.Datetime.now())):
            return self._petmart_article(article, **post)
        if article or Post.sudo().search_count([('petmart_slug', '=', slug)], limit=1):
            return request.redirect('/blog')      # a draft, or scheduled for later
        raise request.not_found()

    def _petmart_article(self, article, **post):
        response = super().blog_post(article.blog_id, article, **post)
        return self._petmart_swap(response, 'petmart_wholesale.blog_article')
