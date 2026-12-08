"""Help Center > Shipping & Delivery. Source: client's Corrections.docx (Dec 2026).
Client's design note: compact header, six blocks and a business support section only; block headings
from the written content; no wording implying guaranteed or reliable delivery. The footer's
"Shipping & Delivery Policy" link also opens this page (no separate policy text was supplied)."""
from kit import banner, help_blocks, support_strip, doc_buttons

BLOCKS = [
    dict(id='nationwide-delivery', icon='truck', title='Nationwide Delivery',
         summary='Our nationwide shipping arrangements.',
         buttons=doc_buttons([]),
         body='<p>PETS-MART supplies pet-related businesses across Nigeria through third-party logistics and transportation companies.</p><p>All wholesale orders are processed and dispatched from our central warehouse in Lagos.</p><p>Transportation arrangements depend on the delivery destination, order size, weight, volume and available logistics services.</p><p>Customers are responsible for providing accurate and complete delivery information when placing their orders.</p>'),
    dict(id='delivery-charges', icon='card', title='Delivery Charges',
         summary='Understand your shipping costs.',
         buttons=doc_buttons([]),
         body='<p>Delivery charges are separate from product prices unless expressly stated otherwise.</p><p>Shipping costs are determined by factors including:</p><ul><li>Delivery destination</li><li>Shipment weight and volume</li><li>Number and size of packages</li><li>Transportation requirements</li><li>Applicable third-party logistics charges</li></ul><p>For certain orders, particularly large-volume shipments, the website may display:</p><p><b>“Delivery fee to be confirmed by PETS-MART.”</b></p><p>In such cases, our team will communicate the applicable delivery charges before dispatch.</p>'),
    dict(id='dispatch-delivery-timelines', icon='clock', title='Dispatch & Delivery Timelines',
         summary='From our warehouse to your business.',
         buttons=doc_buttons([]),
         body='<p>Orders are prepared for dispatch following full payment and payment verification.</p><p>Delivery timelines depend on the destination, order size, transportation arrangements and the operations of the respective logistics company.</p><p>Upon dispatch, PETS-MART will provide the customer with the estimated delivery date communicated by the logistics or transport company.</p><p>Estimated delivery dates are indicative and are not guaranteed.</p><p>Third-party logistics companies may occasionally experience delays due to poor road conditions, adverse weather, vehicle breakdowns, traffic disruptions or other unforeseen circumstances.</p><p>PETS-MART shall not be held responsible for transportation delays arising from circumstances beyond its reasonable control.</p><p>Dispatched orders cannot be cancelled, rejected or returned solely on the grounds of delayed delivery.</p>'),
    dict(id='shipment-updates-tracking', icon='pin', title='Shipment Updates & Tracking',
         summary='Stay informed about your shipment.',
         buttons=doc_buttons([]),
         body='<p>Online shipment tracking is currently unavailable.</p><p>Once an order has been dispatched, both PETS-MART and the customer may follow up directly with the respective logistics or transport company for updates on the shipment.</p><p>Customers requiring assistance with shipment updates should provide their order or invoice reference number when contacting our business support team.</p>'),
    dict(id='shipment-insurance-transit-risks', icon='shield', title='Shipment Insurance & Transit Risks',
         summary='Understand your insurance options.',
         buttons=doc_buttons([]),
         body='<p>PETS-MART takes appropriate measures to ensure that goods are inspected and dispatched in good condition.</p><p>Upon request, photographs and videos of your goods can be provided before dispatch.</p><h3>Shipment Insurance</h3><p>Customers who wish to protect their goods against transportation-related risks may request an insurance quotation before dispatch.</p><p>Insurance charges are separate from product prices and delivery charges and shall be borne by the customer.</p><p>Insurance coverage is subject to the terms, conditions, exclusions and limitations of the applicable insurance policy.</p><h3>Uninsured Shipments</h3><p>Where a customer does not request insurance before dispatch, it will be understood that the customer has elected to proceed without insurance and accepts the associated transportation risks.</p><p>PETS-MART shall not be held responsible for goods lost, stolen, damaged or otherwise compromised during transportation after being dispatched in good condition.</p>'),
    dict(id='receiving-your-order', icon='clipboard-check', title='Receiving Your Order',
         summary='Inspect and verify your shipment.',
         buttons=doc_buttons([]),
         body="<p>Customers are advised to inspect their shipments upon receipt.</p><p>Please:</p><ul><li>Confirm the number of packages received.</li><li>Inspect the external condition of the packages.</li><li>Verify the products and quantities against your invoice.</li><li>Document any visible damage or discrepancies.</li><li>Retain relevant photographs, videos and transportation documents.</li></ul><h3>Transit-Related Damage or Loss</h3><p>Any loss or damage occurring during transportation should be reported promptly to the respective logistics company.</p><p>For insured shipments, customers should comply with the applicable insurance claims procedures and reporting requirements.</p><h3>Order Discrepancies</h3><p>If you believe there is a discrepancy attributable to PETS-MART, please contact our business support team with your invoice number, details of the discrepancy and relevant supporting evidence.</p><h3>Returns &amp; Refunds</h3><p>Products dispatched in good condition and in accordance with the customer's confirmed order are not eligible for return, exchange or refund.</p>"),
]

PAGE = dict(
    url='/shipping-delivery',
    name='Shipping & Delivery',
    seo_title='Shipping & Delivery – PETS-MART Nigeria',
    description='How PETS-MART dispatches wholesale orders across Nigeria: delivery charges, dispatch timelines, shipment updates, insurance and receiving your order.',
    page_class='pm-help',
    body=banner('Help Center', 'Shipping & Delivery', 'Nationwide Distribution. Convenient Shipping Options.',
                'Everything you need to know about the dispatch, transportation and delivery of your wholesale orders.',
                'box', [('Help Center', None), ('Shipping & Delivery', None)])
    + help_blocks(BLOCKS)
    + support_strip('Need Assistance With Your Shipment?',
                    'Contact our business support team for assistance with delivery arrangements, shipping charges, insurance quotations and shipment-related enquiries.'),
)
