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
