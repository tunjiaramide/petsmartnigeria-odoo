"""Legal & Policies > Cancellation, Refund & Returns Policy (/refund-returns-policy). Source: client's Corrections.docx (Dec 2026).
Client renamed the link from "Refund & Returns Policy". Three compact summary blocks as requested. Numbered sections, all closed, with a contents list; staff edit the text in the website editor; dates
and version come from Website > Legal & Policies > Policy Versions. Checkout / registration acceptance comes in step 14."""
from kit import banner, legal_body, policy_dates

SECTIONS = [
    ('General Policy',
     "<p>PETS-MART operates exclusively as a business-to-business (B2B) wholesale distribution platform.</p><p>All sales are final. Products dispatched in good condition and in accordance with the customer's confirmed order are not eligible for return, exchange or refund.</p><p>By completing a purchase, customers acknowledge and agree to this Refund &amp; Returns Policy.</p>"),
    ('Order Cancellation Policy',
     '<p>Customers are responsible for carefully reviewing their orders before submission and payment.</p><p>Cancellation requests must be communicated to PETS-MART before order processing and dispatch. Acceptance of any cancellation request is subject to the processing status of the order and approval by PETS-MART.</p><p>Once an order has been processed and dispatched, it cannot be cancelled, rejected, returned or refunded.</p><p>PETS-MART reserves the right to cancel orders due to stock discrepancies, pricing errors, unconfirmed payments, suspected fraudulent activity or other legitimate operational reasons. Where PETS-MART cancels a paid order, any payment received for unfulfilled products shall be refunded or otherwise resolved by mutual agreement.</p>'),
    ('No-Return Policy',
     '<p>PETS-MART does not accept returns of correctly supplied products dispatched in good condition.</p><p>Returns will not be accepted on grounds including:</p><ul><li>Change of mind.</li><li>Incorrect product selection by the customer.</li><li>Incorrect quantities ordered by the customer.</li><li>Overstocking.</li><li>Low customer demand.</li><li>Unsold inventory.</li><li>Changes in business circumstances.</li><li>Delayed delivery by third-party logistics companies.</li><li>Improper storage or handling after dispatch.</li></ul><p>Customers are responsible for carefully reviewing their orders before completing their purchases.</p>'),
    ('No-Refund Policy',
     '<p>PETS-MART operates a strict no-refund policy for correctly fulfilled orders dispatched in good condition.</p><p>Customers are advised to verify product descriptions, specifications, quantities, prices and other applicable charges before confirming their orders and making payment.</p>'),
    ('Opened, Used or Altered Products',
     '<p>PETS-MART does not accept returns, exchanges or refund requests for products that have been:</p><ul><li>Opened or partially used.</li><li>Repackaged or relabelled.</li><li>Tampered with.</li><li>Improperly stored or handled.</li><li>Damaged after dispatch.</li><li>Altered from their original condition.</li></ul><p>This policy applies regardless of whether the products remain commercially saleable.</p>'),
    ('Unsold Stock & Expiry Management',
     "<p>PETS-MART does not accept returns, exchanges or refund requests for unsold inventory.</p><p>Customers are responsible for managing their inventory, monitoring product expiry dates, maintaining appropriate storage conditions and determining purchase quantities based on their business requirements and anticipated sales demand.</p><p>Products that expire while in the customer's possession due to inadequate stock rotation, overstocking or insufficient sales are not eligible for return or refund.</p><p>Customers requiring specific product expiry-date information are encouraged to request such information before completing their purchases.</p>"),
    ('Product Condition Before Dispatch',
     '<p>PETS-MART takes appropriate measures to ensure that products are inspected and dispatched in good condition.</p><p>Upon request, photographs and videos of the goods can be provided before dispatch.</p><p>Customers requiring photographic or video confirmation should communicate their request before transportation arrangements are finalized.</p>'),
    ('Goods Lost or Damaged During Transportation',
     '<p>PETS-MART utilizes third-party logistics and transportation companies for the delivery of wholesale orders.</p><p>PETS-MART shall not be held responsible for goods lost, stolen, damaged or otherwise compromised during transportation after being dispatched in good condition.</p><p>Transportation-related complaints should be reported promptly to the respective logistics or transport company.</p><p>Customers are advised to inspect their shipments upon receipt and retain relevant photographs, videos, delivery receipts and transportation documents.</p>'),
    ('Shipment Insurance',
     '<p>Customers who wish to protect their goods against transportation-related risks may request an insurance quotation before dispatch.</p><p>The cost of shipment insurance shall be borne by the customer.</p><p>Insurance coverage is subject to the terms, conditions, exclusions and limitations of the applicable insurance policy.</p><p>Where a customer does not request insurance before dispatch, it will be understood that the customer has elected to proceed without insurance and accepts the associated transportation risks, including loss, theft and damage in transit.</p>'),
    ('Delayed Deliveries',
     '<p>Delivery dates and timelines communicated to customers are estimates provided by third-party logistics or transportation companies and do not constitute guaranteed or binding delivery commitments.</p><p>PETS-MART shall not be liable for any delivery delays or resulting losses, damages, costs or expenses arising from circumstances beyond its reasonable control, including but not limited to adverse weather conditions, poor road conditions, vehicle breakdowns, traffic disruptions, road closures, security incidents, industrial action, government restrictions, delays attributable to third-party logistics providers, and other unforeseen logistical or operational disruptions beyond its reasonable control.</p><p>Dispatched orders cannot be cancelled, rejected, returned or refunded solely on the grounds of delayed delivery. Such delays shall not, in themselves, entitle customers to compensation, discounts, reimbursement or other financial concessions from PETS-MART.</p>'),
    ('Incorrect or Missing Products',
     '<p>If a customer believes that an order contains incorrect or missing products due to an error attributable to PETS-MART, the customer should promptly contact our business support team.</p><p>The following information should be provided:</p><ul><li>Registered business name.</li><li>Order or invoice reference number.</li><li>Details of the reported discrepancy.</li><li>Relevant photographs or videos.</li><li>Supporting delivery documentation, where applicable.</li></ul><p>All reported discrepancies will be investigated. Where an error attributable to PETS-MART is established, an appropriate resolution will be determined in accordance with the circumstances.</p>'),
    ('Customer Responsibilities',
     '<p>Customers are responsible for:</p><ul><li>Reviewing and confirming order details before purchase.</li><li>Providing accurate billing and delivery information.</li><li>Requesting shipment insurance before dispatch, where required.</li><li>Inspecting goods upon receipt.</li><li>Maintaining appropriate product storage and handling conditions.</li><li>Monitoring inventory and product expiry dates.</li><li>Promptly reporting order discrepancies.</li></ul>'),
    ('Policy Amendments',
     '<p>PETS-MART reserves the right to review, amend or update this policy from time to time in accordance with its business requirements and applicable laws.</p><p>The applicable policy shall be the version in effect at the time of purchase.</p>'),
    ('Contact Information',
     '<p>For enquiries regarding this policy or discrepancies relating to your wholesale order, please contact our business support team.</p><p>Email: <a href="mailto:info@petsmartnigeria.com">info@petsmartnigeria.com</a></p><p>Telephone: <a href="tel:+2348033059367">+234 803-305-9367</a></p><p>Website: www.petsmartnigeria.com</p><p>PETS-MART — Where Pet Businesses Shop.</p>'),
]

PAGE = dict(
    url='/refund-returns-policy',
    name='Cancellation, Refund & Returns Policy',
    seo_title='Refund & Returns Policy – PETS-MART Nigeria',
    description='PETS-MART wholesale cancellation, refund and returns policy: order cancellation, no-return and no-refund terms, transit damage, insurance and discrepancies.',
    page_class='pm-legal-page',
    body=banner('Legal & Policies', 'Cancellation, Refund & Returns Policy', '', 'How order cancellations, returns, refunds and order discrepancies are handled for wholesale purchases.', None,
                [('Legal & Policies', None), ('Cancellation, Refund & Returns', None)],
                extra=policy_dates('refund'))
    + legal_body(SECTIONS, 'refund',
                 summary=[('All Sales Are Final', 'Correctly supplied products dispatched in good condition cannot be returned, exchanged or refunded.'),
                          ('Cancel Before Dispatch', 'Cancellation requests must reach us before your order is processed and dispatched.'),
                          ('Report Discrepancies Promptly', 'Tell us about incorrect or missing products as soon as you receive your order.')],
                 related=[('Terms & Conditions of Sale', '/terms-and-conditions-of-sale'), ('Shipping & Delivery', '/shipping-delivery')]),
)
