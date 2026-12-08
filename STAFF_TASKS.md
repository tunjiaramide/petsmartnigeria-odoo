# Tasks for PETS-MART staff

Settings and content that PETS-MART staff manage themselves in Odoo (no developer needed).
Updated as each part of the website is built. Paths are Odoo menus; signed in as an administrator.

## To do now

| # | Task | Where in Odoo | Notes |
|---|------|---------------|-------|
| 1 | Add the official social media links (Facebook, Instagram, LinkedIn, YouTube) | Website → Configuration → Settings → *Social Media* | Each icon in the footer appears only once its link is filled in. Paste the full address, e.g. `https://www.facebook.com/...` |

## Ongoing: how to manage things

### Editing the text of the Help Center, Legal & Policies and Company pages
1. Open the page on the website while signed in, click **Edit** (top right).
2. Click any text to change it. On Help Center pages, click a block to open it, then edit the text inside.
   On Legal pages, click a section heading to open it; the editor's *Accordion* options can add, remove or move sections.
3. Click **Save**.

Good to know:
- Once a page has been edited and saved, it becomes the company's own copy: later developer updates to that
  page no longer reach it. While the developer is still building a page, tell them before editing it.
- The page title shown in Google (SEO title) and description: in the editor, **Site → Properties → SEO** (or the *Optimize SEO* button).
- Legal pages show "Effective date", "Last updated" and "Version" at the top. Update them whenever a policy changes.

### Discounts
- The 2% online-order discount (until 31 March 2027) is set up under **eCommerce → Discounts**, not by the developer.

## Earlier items still open
- Payment (Paystack): live keys are entered under **Website → Configuration → Payment Providers → Paystack** at launch;
  the webhook address must be added in the Paystack dashboard.
- Retailer and Distributor price lists are empty until PETS-MART supplies those prices.
