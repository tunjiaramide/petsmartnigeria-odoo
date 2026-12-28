/* PETSMART homepage: "Add to Cart" on product cards (uses the standard shop route). */
document.addEventListener('click', async (ev) => {
    const btn = ev.target.closest('.pm-add');
    if (!btn || btn.disabled) {
        return;
    }
    btn.disabled = true;
    const label = btn.textContent;
    btn.textContent = 'Adding…';
    try {
        const response = await fetch('/shop/cart/add', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                jsonrpc: '2.0',
                method: 'call',
                params: {
                    product_template_id: parseInt(btn.dataset.productTemplateId, 10),
                    product_id: parseInt(btn.dataset.productId, 10),
                    quantity: 1,
                },
            }),
        });
        const data = await response.json();
        if (data.error) {
            throw new Error(data.error.data ? data.error.data.message : 'error');
        }
        window.location.href = '/shop/cart';
    } catch (e) {
        btn.textContent = label;
        btn.disabled = false;
    }
});

/* Shop brand filter: "Find a brand" box and the "+ N more" link. */
document.addEventListener('input', (ev) => {
    const body = ev.target.closest('[data-pm-brandfilter]');
    if (!body || !ev.target.matches('input[type="search"]')) {
        return;
    }
    const term = ev.target.value.trim().toLowerCase();
    let shown = 0;
    body.querySelectorAll('.pm-brandlist > li').forEach((item) => {
        const match = item.querySelector('span').textContent.toLowerCase().includes(term);
        item.classList.toggle('d-none', !match);
        shown += match ? 1 : 0;
    });
    body.classList.toggle('is-searching', Boolean(term));
    body.querySelector('.pm-brandfilter__none').classList.toggle('d-none', shown > 0);
});
document.addEventListener('click', (ev) => {
    const more = ev.target.closest('.pm-brandfilter__more');
    if (!more) {
        return;
    }
    const open = more.closest('[data-pm-brandfilter]').classList.toggle('is-open');
    more.textContent = open ? more.dataset.less : more.dataset.more;
});

/* Footer menus: a heading click opens its menu (upward when there is room above), a second
   click closes it. Only one menu is open at a time; outside click or Escape closes it. */
const pmFooterClose = (except) => {
    document.querySelectorAll('.pm-fnav__btn[aria-expanded="true"]').forEach((btn) => {
        if (btn !== except) {
            btn.setAttribute('aria-expanded', 'false');
            document.getElementById(btn.getAttribute('aria-controls')).hidden = true;
        }
    });
};
document.addEventListener('click', (ev) => {
    const btn = ev.target.closest('.pm-fnav__btn');
    if (!btn) {
        if (!ev.target.closest('.pm-fnav__menu')) {
            pmFooterClose(null);
        }
        return;
    }
    pmFooterClose(btn);
    const menu = document.getElementById(btn.getAttribute('aria-controls'));
    const open = btn.getAttribute('aria-expanded') !== 'true';
    btn.setAttribute('aria-expanded', String(open));
    menu.hidden = !open;
    if (open && getComputedStyle(menu).position === 'absolute') {
        // Upward menu hidden under the sticky header: scroll up just enough to show all of it,
        // or open it downward when the page cannot scroll that far.
        menu.classList.remove('is-down');
        const header = document.querySelector('header#top');
        const limit = (header ? Math.max(header.getBoundingClientRect().bottom, 0) : 0) + 8;
        const hidden = limit - menu.getBoundingClientRect().top;
        if (hidden > 0) {
            if (window.scrollY >= hidden) {
                window.scrollBy({ top: -hidden, behavior: 'smooth' });
            } else {
                menu.classList.add('is-down');
            }
        }
    }
});
document.addEventListener('keydown', (ev) => {
    if (ev.key === 'Escape') {
        const open = document.querySelector('.pm-fnav__btn[aria-expanded="true"]');
        pmFooterClose(null);
        if (open) {
            open.focus();
        }
    }
});

/* Page kits (Help Center + Legal pages). Sections open through their own Bootstrap
   toggle buttons, so the same code works in the website editor. */
const pmOpenSection = (id) => {
    const target = id && document.getElementById(id);
    const btn = target && document.querySelector(`[data-bs-toggle="collapse"][data-bs-target="#${id}"]`);
    if (!btn) {
        return false;
    }
    if (btn.classList.contains('collapsed')) {
        btn.click();
    }
    (target.closest('.accordion-item') || btn).scrollIntoView({ behavior: 'smooth', block: 'start' });
    return true;
};
// Help Center: bring the opened panel into view (it sits under the grid of blocks)
document.addEventListener('shown.bs.collapse', (ev) => {
    if (ev.target.classList.contains('pm-hc-panel')) {
        const box = ev.target.getBoundingClientRect();
        if (box.top < 0 || box.top > window.innerHeight * 0.6) {
            ev.target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    }
});
// Contents list and in-page links (#tos-3, #pm-hc-reset-password) open their section
document.addEventListener('click', (ev) => {
    const link = ev.target.closest('.pm-kit a[href^="#"]');
    if (link && pmOpenSection(link.getAttribute('href').slice(1))) {
        ev.preventDefault();
        history.replaceState(null, '', link.getAttribute('href'));
    }
    const all = ev.target.closest('[data-pm-legal]');
    if (all) {
        const open = all.dataset.pmLegal === 'open';
        all.closest('.pm-legal-main, .pm-faq').querySelectorAll('.accordion-item:not([hidden]) .accordion-button').forEach((btn) => {
            if (btn.classList.contains('collapsed') === open) {
                btn.click();
            }
        });
    }
});
// Link from another page straight to a section: /terms-of-service#tos-4
// (Odoo may load this file after the page's load event, so also run straight away.)
const pmOpenFromHash = () => {
    if (location.hash.length > 1 && document.querySelector('.pm-kit')) {
        pmOpenSection(decodeURIComponent(location.hash.slice(1)));
    }
};
if (document.readyState === 'complete') {
    setTimeout(pmOpenFromHash, 300);
} else {
    window.addEventListener('load', pmOpenFromHash);
}

/* FAQ page: the search box shows only the questions whose question or answer contains
   every word typed; topics with no match are hidden. */
document.addEventListener('input', (ev) => {
    const box = ev.target.closest('.pm-faq-search input');
    const page = box && box.closest('.pm-faq-page');
    if (!page) {
        return;
    }
    const words = box.value.toLowerCase().split(/\s+/).filter(Boolean);
    let found = 0;
    page.querySelectorAll('.pm-faq-group').forEach((group) => {
        let inGroup = 0;
        group.querySelectorAll('.pm-faq-item').forEach((item) => {
            const text = item.textContent.toLowerCase();
            const match = words.every((w) => text.includes(w));
            item.hidden = !match;
            inGroup += match ? 1 : 0;
        });
        group.hidden = !inGroup;
        found += inGroup;
    });
    page.querySelectorAll('.pm-faq-browse').forEach((el) => { el.hidden = words.length > 0; });
    page.querySelector('.pm-faq-empty').hidden = found > 0;
    page.querySelector('.pm-faq-count').textContent = words.length
        ? `${found} question${found === 1 ? '' : 's'} found` : '';
});
document.addEventListener('keydown', (ev) => {
    if (ev.key === 'Enter' && ev.target.closest('.pm-faq-search input')) {
        ev.preventDefault();
        document.querySelector('.pm-faq').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
});

/* Reorder review (/reorder/<order>): quantity buttons, line totals, total units and subtotal. */
const pmReviewUpdate = (form) => {
    const symbol = form.dataset.symbol || '';
    const money = (v) => {
        const n = v.toLocaleString('en-NG', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        return form.dataset.position === 'after' ? `${n} ${symbol}` : `${symbol} ${n}`;
    };
    let units = 0;
    let subtotal = 0;
    form.querySelectorAll('.pm-review__row').forEach((row) => {
        const pick = row.querySelector('.pm-review__pick');
        const qty = row.querySelector('.pm-qty input');
        const total = row.querySelector('.pm-review__total');
        if (!qty) {
            total.textContent = '';
            return;
        }
        const n = Math.max(parseInt(qty.value, 10) || 0, 0);
        const line = n * parseFloat(row.dataset.price || 0);
        const on = pick.checked && n > 0;
        row.classList.toggle('is-unpicked', !on);
        total.textContent = money(line);
        if (on) {
            units += n;
            subtotal += line;
        }
    });
    form.querySelector('.pm-review__units').textContent = units;
    form.querySelector('.pm-review__subtotal').textContent = money(subtotal);
};
document.addEventListener('click', (ev) => {
    const btn = ev.target.closest('.pm-review .pm-qty__btn');
    if (!btn) {
        return;
    }
    const input = btn.parentElement.querySelector('input');
    const max = input.max === '' ? Infinity : parseInt(input.max, 10);
    input.value = Math.min(Math.max((parseInt(input.value, 10) || 0) + parseInt(btn.dataset.step, 10), 0), max);
    const pick = btn.closest('.pm-review__row').querySelector('.pm-review__pick');
    pick.checked = parseInt(input.value, 10) > 0;
    pmReviewUpdate(btn.closest('.pm-review'));
});
document.addEventListener('input', (ev) => {
    const form = ev.target.closest('.pm-review');
    if (form) {
        pmReviewUpdate(form);
    }
});
document.addEventListener('change', (ev) => {
    const form = ev.target.closest('.pm-review');
    if (form) {
        pmReviewUpdate(form);
    }
});
document.querySelectorAll('.pm-review').forEach(pmReviewUpdate);
// "Save to List": the new-list name box shows when "+ New list…" is chosen
document.addEventListener('change', (ev) => {
    const select = ev.target.closest('.pm-review__list');
    if (select) {
        const name = select.parentElement.querySelector('.pm-review__newname');
        name.classList.toggle('d-none', select.value !== '');
        if (select.value === '') {
            name.focus();
        }
    }
});

/* Blog article: "In this article" and the topic buttons scroll smoothly to their section. */
document.addEventListener('click', (ev) => {
    const link = ev.target.closest('.pm-article a[href^="#"]');
    const target = link && document.getElementById(decodeURIComponent(link.getAttribute('href').slice(1)));
    if (target) {
        ev.preventDefault();
        ev.stopPropagation();
        target.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
        history.replaceState(history.state, '', link.getAttribute('href'));
    }
}, true);
