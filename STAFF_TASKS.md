# Tasks for PETS-MART staff

Settings and content that PETS-MART staff manage themselves in Odoo (no developer needed).
Updated as each part of the website is built. Paths are Odoo menus; signed in as an administrator.

## To do now

| # | Task | Where in Odoo | Notes |
|---|------|---------------|-------|
| 1 | Add the official social media links (Facebook, Instagram, LinkedIn, YouTube, TikTok) | Website → Configuration → Settings → *Social Media* | Each icon in the footer appears only once its link is filled in. Paste the full address, e.g. `https://www.facebook.com/...` **Facebook, Instagram, LinkedIn and YouTube are done (Dec 2026); TikTok still to be added.** |
| 2 | Upload the first resources (catalogues, product guides, brand, training and marketing materials) | Website → Resource Center → New | Until then the page shows "Our resource library is being prepared". Only publish verified material PETS-MART is authorised to share. See *Resource Center* below. |
| 3 | Confirm the effective date and version of each legal page | **Website → Legal & Policies → Policy Versions**: open each policy's version 1.0 | Every policy starts as *Version 1.0, effective 8 December 2026* (placeholder). Correct the dates (legal review recommended). The pages and the customers' acceptance records use these. |
| 4 | Add the registered office address | Privacy Policy page → **Edit** → last section *Privacy and Data Protection Enquiries* | The client's text had the placeholder "[Insert Registered Business Address]"; it was left out. Add a line *Registered Office: …* once the address is confirmed (and in Legal Notices → Corporate Information if wanted). |
| 5 | Read through the 12 blog articles on the website | **/blog**, or **Website → Blog → Articles** | They are **published by the website update**. To hide one, switch **Published** off. *How to Start a Pet Shop* and *How Veterinary Clinics…* are marked as featured. See *Blog* below. |
| 6 | Supply the original photos | Send to the developer, or open the page → **Edit** → click the photo → **Replace** | **Careers** team photo and the top pictures of *Understanding Pet Food Labels* and *Premium vs. Super-Premium* were cut from the design mockups, so they are small. The **About Us** banner (warehouse with forklift) was also cut from the design and retouched where the client's red marks covered it: replace it with the original if it is found. |
| 7 | Brand logos: nothing to do | **Website → eCommerce → Brands** → **View** → logo box | **Done (Dec 2026)**: Gemon, Bugalugs and Animology are added by the website update. The Bugalugs and Animology files supplied are small (150 px): upload larger originals if available. |
| 8 | Recruitment email address: nothing to do for now | **Settings → Technical → System Parameters** → key `petmart.careers_email` | **Decided (Dec 2026): applications go to info@petsmartnigeria.com** (the default, no setting needed). To use another address later (e.g. careers@…), create this key with that address as its value. |
| 9 | Give the Recruitment role to whoever handles applications | **Settings → Users** → open the user → *PETSMART* section → **Careers: Recruitment** | Applications contain personal data and CVs: only this role and Odoo administrators can see them. |
| 10 | Switch on bank transfer | **Website → Configuration → Payment Providers → Wire Transfer**: check the account in the *Messages* tab → **Pending Message** (Fidelity Bank, PETS-MART LTD, 5620152536; filled in by the website update); then *State* = Enabled and **Published** | Bank transfer is **not offered at checkout until this is done**. The FAQ already describes it. Ask the accountant to set the bank **Journal** too, so payments are recorded in accounting. See *Bank transfers* below. |
| 11 | Tidy the stray shop categories made by the product import | **Website → eCommerce → Categories** | The import created extra top-level categories next to Dog, Cat, Bird, Fish and Pharmacy, e.g. *puppy supplies*, *DOG, food, Pregnancy, Puppy Food Wet*, *CAT, food, Wet Food*, *Adult Dry Cat Food*, *DETANGLING SPRAY*, *CAT/COLOGNE*, *Dod/tie-out/Cable*, *Kitten Milk*, *Dog/Puppy Milk*. For each one: put its products in the right category of the tree (product → *Sales* tab → *Categories*), then delete it. The category strip that showed them on /shop is switched off (Dec 2026). When importing products later, give the full path of an existing category (e.g. `Dog / Food / Wet Food`) rather than a list of words. |
| 12 | Merge the two "Size" attributes | **Website → eCommerce → Attributes** (or Sales → Configuration → Attributes) | The shop filters show both *size* and *Size*. Keep one (*Size*), move its values into it on the affected products, then delete the other. |
| 13 | Website name, homepage SEO and favicon: nothing to do | **Website → Configuration → Settings** (name, favicon); homepage → **Edit → Page → Properties / Optimize SEO** (title, description) | **Done by the theme update (Dec 2026):** website name *PETS-MART*, homepage title *PETS-MART Nigeria \| Wholesale Pet Products Distributor* with a matching description, and the heart-and-paw favicon. Staff can change any of them there; later updates keep staff changes. |
| 14 | Record the changed legal pages as new versions | **Website → Legal & Policies → Policy Versions → New** | The December 2026 corrections changed the **Terms of Service**, **Terms and Conditions of Sale**, **Cancellation, Returns & Refunds Policy** and **Shipping & Delivery Policy**. Add version 1.1 with the effective date for each (legal review recommended). |

## Ongoing: how to manage things

### Deals page (/deals)
- **Put a product on the page:** **Website → eCommerce → Products** → open the product → *Sales* tab → *Categories* →
  add **Deals**. Keep its normal category (Dog, Cat...) as well. The product must be published.
- **The menu button** *Deals* is always shown. While no published product is in the category, the page is empty
  ("No product defined"), so keep at least one offer in it.
- **When the offer ends:** remove **Deals** from the product's categories.
- Adding a product to Deals does **not** change its price: set the offer price in the price lists.
- Don't delete the Deals category itself; renaming it is fine, but the menu button keeps the word *Deals*.

### Editing the text of the Help Center, Legal & Policies and Company pages
1. Open the page on the website while signed in, click **Edit** (top right).
2. Click any text to change it. On Help Center pages, click a block to open it, then edit the text inside.
   On Legal pages, click a section heading to open it; the editor's *Accordion* options can add, remove or move sections.
3. Click **Save**.

Good to know:
- Once a page has been edited and saved, it becomes the company's own copy: later developer updates to that
  page no longer reach it. While the developer is still building a page, tell them before editing it.
- The page title shown in Google (SEO title) and description: in the editor, **Site → Properties → SEO** (or the *Optimize SEO* button).
- Legal pages show "Effective date", "Last updated" and "Version" at the top. They are not edited on the page:
  see *Changing a legal policy* below.

### Changing a legal policy (version history and customer acceptance)
1. Edit the policy text on its page in the website editor (as above) and save.
2. Go to **Website → Legal & Policies → Policy Versions**, click **New**: choose the policy,
   enter the new version number (e.g. 1.1), the effective date and the last-updated date, and note what changed.
   Never delete or overwrite old versions: they are the version history.
3. From the effective date, the page shows the new version (within about an hour for signed-out visitors), and
   new registrations and orders record it.

What customers accept (client's "Mandatory Customer Acknowledgements"):
- **Registration**: two required boxes (legitimate business; Terms of Service + Terms and Conditions of Sale,
  acknowledging the Privacy Policy) and the optional marketing consent.
- **Payment page**: two required boxes (order reviewed; Terms of Service, Terms and Conditions of Sale, Cancellation,
  Returns & Refunds Policy, Shipping & Delivery Policy) and a required shipment insurance choice. The payment
  button stays disabled until all are done.
- Every acceptance is stored with the date, IP address and policy versions: **Legal & Policies → Acceptance Records**
  (read-only), and on each sales order in the *Customer Acknowledgements* tab.

### About Us page (/about-us)
- All the text can be changed on the page itself: **Edit**, click the text, type, **Save**. This includes the
  "600+ Business Partners" figure, which appears twice (top of the page and the *Nationwide Distribution
  Network* band). Update both when the number grows.
- After the page has been edited in the website editor, later website updates from the developer no longer
  change its text (staff's version is kept).

### Our Brands page (/our-brands)
- The logos come from the brand list: **Website → eCommerce → Brands**, open a brand (**View** at the end of
  its row). There you can upload or replace the **logo**, choose the row (**Our Brands page**: International
  brands / Proprietary brands, or empty to hide it) and its **Order on Our Brands** (lowest first).
- Filter **On the Our Brands page** shows the brands currently on the page.
- Each logo opens that brand's products in the shop; **Explore All Brands** opens the A–Z brand directory (/brands).
- Spektrum: the page uses the "Spektrum Cat Litter" brand (its logo is the cat litter one). Gemon and Leo's
  were added to the brand list for this page; assign them to their products when those are added.
- The page text (titles, subtitles, band) can be edited on the page in the website editor.

### Careers (/careers): vacancies and applications
- **Publish a vacancy:** **Website → Careers → Vacancies → New**. Fill in the client's standard format: job
  title, location, employment type, job description, responsibilities, qualifications, experience required and
  application deadline (plus a one-line summary for the list), then **Publish on the website**. It appears under
  *Current Vacancies* on /careers with its own page and an **Apply Now** button.
- **Expiry is automatic:** the day after the deadline the vacancy disappears from the website (a daily job also
  unpublishes it in the backend; it shows an "Expired" ribbon). To reopen, move the deadline and publish again.
- **Applications:** **Website → Careers → Applications**. Each one shows the applicant's details, the CV (click
  to download), the cover letter and their consent. Move it through *Under review → Shortlist → Not selected /
  close*; notes and emails can be added at the bottom. Each application is also emailed (with the CV) to the
  recruitment address, and the applicant automatically receives the client's acknowledgement email.
- **Submit Your CV** (general applications) arrive without a vacancy; filter **General CVs** to see them.
- **Data retention:** applicants may tick "keep my application on file for future vacancies". For those who did
  not (filter **Not to be kept**), delete the application once that recruitment is finished.
- The form accepts PDF and Word (.docx) CVs up to 5 MB, and has spam protection (hidden trap field, timing check
  and a limit of 5 applications per hour from one connection).
- The two emails can be reworded in **Settings → Technical → Email Templates** ("PETSMART: application received"
  and "PETSMART: new job application").

### Blog (/blog) and disclaimers
- **Articles**: **Website → Blog → Articles** → **New**. Fill in the title, **Category**, *Subcategories and tags*,
  subtitle (introduction), **Featured image** and its description, author and reading time (worked out when empty). Then click
  **Go to Website** → **Edit** to write the text and add pictures. Use *Heading 2* for main sections: they make the
  "In this article" list by themselves.
- **Draft / publish / schedule**: an article is a draft until **Published** is on. To schedule it, set **Publishing date** to a
  future date and switch Published on: it appears at that time.
- **Featured articles**: tick **Featured article** (the two newest are shown on /blog). The newest others appear under *Latest Articles*.
- **Related articles** at the end: choose them, or leave empty and the website picks articles on the same topic.
- **SEO**: the *SEO* tab has the title, description and keywords; **Web address** is the end of the link. Do not change the web address
  after publishing.
- **Categories** and **Subcategories & Tags** are in the same **Website → Blog** menu. A tag with *Subcategory of* filled in is listed under that
  category on /blog.
- The Blog menu needs the *Website: Editor and Designer* right (**Settings → Users** → the user → *Website*). The store Editor role alone is not enough.
- Every article shows the client's educational disclaimer; untick **Show the educational disclaimer** for company news.
- **Newsletters**: every mailing sent from **Email Marketing** automatically ends with the client's newsletter
  disclaimer and a link to the full disclaimer. It is added when the mailing is sent, so it does not show in
  the mailing editor (send yourself a *Test* if you want to see it). Nothing to add by hand.
- Resource Center items have their own switch ("Show the educational disclaimer") on each resource.

### Cookie consent (banner, Cookie Settings, records)
- First-time visitors see the "Your Privacy Matters" banner (Reject Non-Essential / Accept All / Customize Preferences).
  Nothing non-essential runs until they choose. "Cookie Settings" in the footer reopens the preferences at any time.
- Every choice is recorded (date, choice, Cookie Policy version, IP address, browser):
  **Website → Legal & Policies → Cookie Consents** (read-only).
- When a new **Cookie Policy** version takes effect (see *Changing a legal policy*), every visitor is asked again.
- Leave **Website → Settings → Cookies Bar** switched on: it is what keeps Odoo's optional cookies off until consent.
  (The PETSMART banner replaces Odoo's own bar; the website keeps the client's Cookie Policy page.)
- **Keep the cookie list up to date**: the table in Cookie Policy section 12 lists every cookie the website uses.
  Before adding Google Analytics, a Facebook/Meta pixel, a chat widget or any other tracking or embedded tool,
  ask the developer to connect it to the right consent category, then add its cookies to that table (website editor).

### Bank transfers: invoices and proofs of payment
- A customer who chooses bank transfer at checkout gets an **invoice number** (e.g. PM-2026-00001), used as the payment reference,
  a PDF invoice and the bank details. The order waits as *Quotation Sent* in Odoo until the payment is verified.
- After paying, the customer opens the order in their account, clicks **I have made the payment** and uploads the proof.
  It arrives by email (same address as enquiries) and under **Website → Payment Proofs** (store Editors and administrators).
- **Check the bank account first**, never only the receipt. Then click **Payment received: confirm the order**. If something is wrong,
  write the reason and click **Not accepted**: the customer gets it by email and can send a new proof.
- This invoice is a request for payment. The accounting invoice is still made in Odoo from the sales order as usual.
- If the order's message history says the payment was *not recorded in accounting*, the accountant records it by hand
  (the bank journal is not set on Wire Transfer).

### Shipment insurance quotations
- When a customer chooses **Request an Insurance Quotation** at checkout, the sales order shows
  *Shipment insurance: Requested an insurance quotation* (also a column in the orders list, and a filter in
  Acceptance Records). Send the customer an insurance quotation and confirm cover **before dispatch**.
- *Proceed without insurance*: the customer accepted the transport risk under the Terms and Conditions of Sale.

### FAQs page (/faq)
- Questions are grouped in nine topics; each topic is an *Accordion* block in the website editor. Click a question
  to open it and edit the answer; use the Accordion options to add, remove or move questions.
- The six "Popular Questions" link to questions by number (e.g. question 48). If a popular question is deleted,
  ask the developer to update the list.
- **Confirm before publishing** (client's own review list): approval timeframe, minimum order value and quantities,
  accepted payment methods, deadline for reporting damaged, missing or incorrect goods, business support hours,
  and whether cart items reserve stock. Adjust the answers if anything differs.

### Resource Center (/resource-center)
- Add a resource: **Website → Resource Center → New**. Give a title, the category (one of the six blocks), the type,
  optionally a brand and product category, then either upload a file (PDF, image, Word, Excel, PowerPoint) or paste a link.
  YouTube and Vimeo links play on the page.
- **Approved customers only**: the resource is listed for everyone but only approved wholesale customers can open it.
- **Published** off hides it from the website without deleting it. Drag rows in the list to change the order.
- **Show the educational disclaimer** adds the short "general information only" note under guides and training material.
- Visitors who are not signed in may see a new resource up to an hour later (page cache); signed-in users see it at once.
- The text of the six blocks is edited in the website editor like the other Help Center pages; the library itself is locked.

### Contact Us and Technical Support messages
- Messages sent through the website forms arrive by email at **info@petsmartnigeria.com** (with any attached files)
  and are also listed in Odoo under **Website → Enquiries**. Reply to the email to answer the sender, then mark the
  enquiry *In progress* / *Done* there so the team can see what is still open.
- To change the receiving address: **Settings → Technical → System Parameters**, key `petmart.enquiry_email`
  (developer mode needed).
- The automatic acknowledgement email the sender receives, and the notification to the company, can be reworded
  under **Settings → Technical → Email Templates** ("PETSMART: enquiry received" / "PETSMART: new website enquiry").
- The company's outgoing email must be working for these emails to leave Odoo (Odoo.sh sends mail by default;
  if a custom mail server is set up, check it under **Settings → Technical → Outgoing Mail Servers**).
- The Saturday business hours (10:00 AM – 2:00 PM) and other text on the Contact Us page are edited in the website editor.
  The form itself is locked in the editor so it cannot be broken by accident.

### Discounts
- The 2% online-order discount (until 31 March 2027) is set up under **eCommerce → Discounts**, not by the developer.

## Earlier items still open
- Payment (Paystack): live keys are entered under **Website → Configuration → Payment Providers → Paystack** at launch;
  the webhook address must be added in the Paystack dashboard.
- Retailer and Distributor price lists are empty until PETS-MART supplies those prices.
