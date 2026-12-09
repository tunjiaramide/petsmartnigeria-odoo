/* Cookie consent banner and Cookie Preferences panel (views/cookie_templates.xml).
   - The choice is kept for a year in the "pm_cookie_consent" cookie, with the Cookie Policy version:
     the banner shows again when there is no choice yet or a new policy version takes effect.
   - Odoo's own optional cookies (visitor statistics, embedded third-party videos and maps, Google
     Analytics consent) follow the Analytics & Performance choice, through Odoo's "website_cookies_bar"
     cookie and its optionalCookiesAccepted / optionalCookiesDenied events.
   - Every choice is recorded on the server (/petmart/cookie-consent).
   - Any link to "#cookie-settings" (footer "Cookie Settings") opens the panel. */
import { registry } from '@web/core/registry';
import { rpc } from '@web/core/network/rpc';
import { Interaction } from '@web/public/interaction';

const COOKIE = 'pm_cookie_consent';
const ODOO_COOKIE = 'website_cookies_bar';
const ONE_YEAR = 365 * 24 * 60 * 60;
const CATEGORIES = ['functional', 'analytics', 'marketing'];
// optional cookies Odoo may have set, removed when consent is withdrawn
const OPTIONAL_COOKIES = ['odoo_utm_campaign', 'odoo_utm_source', 'odoo_utm_medium', 'seen_product_id'];

function readCookie(name) {
    const part = document.cookie.split('; ').find((p) => p.startsWith(name + '='));
    return part ? part.slice(name.length + 1) : null;
}

function writeCookie(name, value, maxAge) {
    const secure = location.protocol === 'https:' ? '; Secure' : '';
    document.cookie = `${name}=${value}; path=/; max-age=${maxAge}; SameSite=Lax${secure}`;
}

export function getCookieConsent() {
    try {
        return JSON.parse(decodeURIComponent(readCookie(COOKIE) || ''));
    } catch {
        return null;
    }
}

function newConsentId() {
    return (crypto.randomUUID && crypto.randomUUID()) || `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 12)}`;
}

class CookieConsent extends Interaction {
    static selector = '#pm-cookie-consent';
    dynamicSelectors = {
        ...this.dynamicSelectors,
        _cookiesbus: () => this.services.website_cookies?.bus,
    };
    dynamicContent = {
        _cookiesbus: {
            // e.g. "accept cookies to see this video" placeholders from Odoo
            't-on-cookiesBar.show': () => this.openPanel(),
        },
        '[data-pm-cc="accept"]': { 't-on-click': () => this.choose('accept_all', { functional: true, analytics: true, marketing: true }) },
        '[data-pm-cc="reject"]': { 't-on-click': () => this.choose('reject', { functional: false, analytics: false, marketing: false }) },
        '[data-pm-cc="customize"]': { 't-on-click': () => this.openPanel() },
        '[data-pm-cc="save"]': { 't-on-click': () => this.choose('custom', this.readSwitches()) },
        '[data-pm-cc="close"]': { 't-on-click': () => this.closePanel() },
        '.pm-cc__overlay': {
            't-on-click': (ev) => ev.target === ev.currentTarget && this.closePanel(),
            't-on-keydown': (ev) => ev.key === 'Escape' && this.closePanel(),
        },
    };

    setup() {
        this.banner = this.el.querySelector('.pm-cc__banner');
        this.overlay = this.el.querySelector('.pm-cc__overlay');
        this.panel = this.el.querySelector('.pm-cc__panel');
        this.policy = this.el.dataset.policy || '1';
        const consent = getCookieConsent();
        this.banner.hidden = !!(consent && String(consent.v) === this.policy);
    }

    start() {
        this.addListener(document, 'click', (ev) => {
            const link = ev.target.closest('a[href$="#cookie-settings"]');
            if (link) {
                ev.preventDefault();
                this.openPanel();
            }
        });
        if (location.hash === '#cookie-settings') {
            this.openPanel();
        }
    }

    readSwitches() {
        return Object.fromEntries(CATEGORIES.map((name) => [name, this.el.querySelector(`input[name="${name}"]`).checked]));
    }

    openPanel() {
        const consent = getCookieConsent() || {};
        for (const name of CATEGORIES) {
            this.el.querySelector(`input[name="${name}"]`).checked = !!consent[name];
        }
        this.lastFocus = document.activeElement;
        this.overlay.hidden = false;
        document.body.classList.add('pm-cc-open');
        this.panel.focus();
    }

    closePanel() {
        this.overlay.hidden = true;
        document.body.classList.remove('pm-cc-open');
        this.lastFocus?.focus?.();
    }

    choose(action, choice) {
        const previous = getCookieConsent();
        const consent = { v: this.policy, id: previous?.id || newConsentId(), ts: Date.now(), ...choice };
        writeCookie(COOKIE, encodeURIComponent(JSON.stringify(consent)), ONE_YEAR);
        // same format as Odoo's cookie bar, so Odoo's server and scripts follow the choice
        writeCookie(ODOO_COOKIE, `{"required": true, "optional": ${!!choice.analytics}, "ts": ${consent.ts}}`, ONE_YEAR);
        document.dispatchEvent(new Event(choice.analytics ? 'optionalCookiesAccepted' : 'optionalCookiesDenied'));
        this.banner.hidden = true;
        this.closePanel();
        rpc('/petmart/cookie-consent', { consent_id: consent.id, action, ...choice }).catch(() => {});
        if (previous?.analytics && !choice.analytics) {
            // consent withdrawn: remove what was set with it, and reload so nothing optional keeps running
            for (const name of OPTIONAL_COOKIES) {
                writeCookie(name, '', 0);
            }
            setTimeout(() => location.reload(), 400);
        }
    }
}

registry.category('public.interactions').add('petmart_wholesale.cookie_consent', CookieConsent);
