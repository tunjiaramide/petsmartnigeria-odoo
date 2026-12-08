"""Help Center > Ordering & Payments. Source: client's Corrections.docx (Dec 2026).
Block headings follow the written content, not the mockup (client's instruction for Help Center pages)."""
from kit import banner, help_blocks, journey, notices, support_strip, doc_buttons

BLOCKS = [
    dict(id='placing-an-order', icon='cart', title='Placing an Order',
         summary='Step-by-step guide to ordering online.',
         buttons=doc_buttons(['Start Shopping']),
         body='<p>Ordering from PETS-MART is simple and convenient. Our online wholesale platform allows approved business customers to browse products, access wholesale prices and place orders directly.</p><h3>How to place an order</h3><ol><li>Sign in to your approved wholesale account.</li><li>Browse our product categories or search for specific products.</li><li>Select your preferred products and required quantities.</li><li>Add the products to your shopping cart.</li><li>Review your order, quantities and applicable charges.</li><li>Confirm your delivery information.</li><li>Proceed to checkout and follow the payment instructions.</li></ol><p>All wholesale orders must be placed through our official website, www.petsmartnigeria.com.</p><p>Our business support team is available to assist customers experiencing difficulties with online ordering.</p><h3>Product Availability</h3><p>Product availability reflects inventory at our central warehouse. Stock levels may change as orders are processed.</p><p>Adding products to your shopping cart does not guarantee stock reservation.</p>'),
    dict(id='order-management-reordering', icon='refresh', title='Order Management & Reordering',
         summary='Order history, reordering and amendments.',
         buttons=doc_buttons(['My Orders', 'Reorder']),
         body='<p>Your wholesale account allows you to manage your purchases conveniently from one platform.</p><h3>Order History</h3><p>Sign in to your account to access your previous orders and purchase details.</p><h3>Reordering</h3><p>Quickly replenish your inventory without having to search for each product individually.</p><ol><li>Navigate to the Reorder section.</li><li>Select a previous order or previously purchased products.</li><li>Adjust the required quantities.</li><li>Review current prices and product availability.</li><li>Add the selected products to your cart and proceed to checkout.</li></ol><p>All repeat orders are subject to current wholesale prices and stock availability.</p><h3>Order Amendments</h3><p>Customers are responsible for reviewing their orders carefully before submission.</p><p>If you need to amend an order, contact our business support team immediately. Amendments are subject to the processing status of the order.</p><p>Once an order has been dispatched, it cannot be amended or cancelled.</p>'),
    dict(id='wholesale-pricing-promotions', icon='percent', title='Wholesale Pricing & Promotions',
         summary='Wholesale prices, price changes and offers.',
         buttons=doc_buttons(['Shop Wholesale']),
         body='<p>PETS-MART offers competitive wholesale prices exclusively to approved business customers.</p><h3>Accessing Wholesale Prices</h3><p>Customers must sign in to their approved wholesale accounts to view applicable wholesale prices and place orders.</p><h3>Price Changes</h3><p>Wholesale prices may change due to exchange rate fluctuations, manufacturer pricing, importation costs, transportation costs and other market conditions.</p><p>Customers should always refer to the current prices displayed on our website before placing an order.</p><h3>Promotions &amp; Special Offers</h3><p>From time to time, PETS-MART may offer promotional prices, discounts and special wholesale offers on selected products.</p><p>All promotions are subject to applicable terms, validity periods and product availability.</p><h3>Taxes &amp; Additional Charges</h3><p>Applicable taxes, delivery fees and other charges will be communicated during checkout or on the relevant invoice.</p><p>For orders requiring special transportation arrangements, delivery charges may be confirmed separately.</p>'),
    dict(id='payment-methods-confirmation', icon='card', title='Payment Methods & Confirmation',
         summary='How to pay and how payment is confirmed.',
         buttons=doc_buttons(['Contact Payment Support']),
         body='<p>All wholesale orders must be paid in full before processing and dispatch.</p><h3>Making a Payment</h3><p>Follow the official payment instructions provided during checkout or on your order invoice.</p><p>Where payment is made by bank transfer:</p><ol><li>Transfer the correct amount to the designated PETS-MART bank account.</li><li>Include your order number as the payment reference where possible.</li><li>Provide proof of payment if requested.</li><li>Allow our team to verify and confirm receipt of payment.</li></ol><p>An order is not considered paid until the funds have been received and verified by PETS-MART.</p><h3>Credit Facilities</h3><p>PETS-MART operates a strictly non-credit policy. Credit facilities are not available, regardless of order volume, purchase frequency or length of business relationship.</p><h3>Payment Verification</h3><p>Proof of transfer alone does not constitute confirmation of payment. Orders will only proceed once payment has been verified.</p><h3>Unconfirmed Payments</h3><p>If your payment has not been confirmed, contact our business support team with your order number, payment date, amount paid and proof of payment.</p>'),
    dict(id='invoices-purchase-records', icon='invoice', title='Invoices & Purchase Records',
         summary='How invoices are issued and kept.',
         buttons=doc_buttons(['My Orders']),
         body='<p>PETS-MART provides invoices for wholesale purchases to support accurate business accounting and record-keeping.</p><h3>Order Information</h3><p>Customers should ensure that their registered business name, billing information and contact details are accurate before placing an order.</p><h3>Invoices</h3><p>Your invoice will contain the relevant purchase information, including:</p><ul><li>Order or invoice reference number</li><li>Business and billing information</li><li>Product descriptions</li><li>Quantities purchased</li><li>Applicable wholesale prices</li><li>Applicable taxes and additional charges</li><li>Total purchase amount</li></ul><h3>Invoice Enquiries</h3><p>If you require assistance with an invoice, payment record or purchase documentation, contact our business support team and provide the relevant order or invoice reference number.</p><p>Customers are encouraged to retain their invoices and payment records for future reference.</p>'),
    dict(id='order-payment-policies', icon='shield', title='Order & Payment Policies',
         summary='Key rules before you complete a purchase.',
         buttons=doc_buttons(['FAQs', 'Terms & Conditions']),
         body="<p>Please review the following policies before completing your wholesale purchase.</p><h3>Full Payment Required</h3><p>All orders must be fully paid for and payment verified before processing and dispatch.</p><h3>Order Accuracy</h3><p>Customers are responsible for confirming product selections, quantities, prices, billing information and delivery details before submitting an order.</p><h3>Order Cancellation</h3><p>Once an order has been dispatched, it cannot be cancelled or returned solely because of a change of mind or delayed delivery.</p><h3>Returns &amp; Refunds</h3><p>All sales are final. Products dispatched in good condition and in accordance with the customer's confirmed order are not eligible for return, exchange or refund, except where required by applicable law.</p><p>Unsold stock, opened products and partially used products are not eligible for return or refund, except where required by applicable law.</p><h3>Delivery Charges</h3><p>Delivery charges are separate from product prices unless expressly stated otherwise. Certain orders may require a separate delivery quotation.</p><h3>Payment Security</h3><p>Always make payments using the official payment instructions provided by PETS-MART.</p><p>Do not transfer funds to personal or unauthorized bank accounts. If you receive unfamiliar or suspicious payment instructions, contact PETS-MART for verification before making payment.</p><p>PETS-MART will never request your account password, banking PIN or one-time password (OTP).</p>"),
]

PAGE = dict(
    url='/ordering-payments',
    name='Ordering & Payments',
    seo_title='Ordering & Payments – PETS-MART Nigeria',
    description='How to place wholesale orders with PETS-MART, reorder, pay, get invoices, and the order and payment policies for approved business customers.',
    page_class='pm-help',
    body=banner('Help Center', 'Ordering & Payments', 'Order with ease. Pay with confidence.',
                'Everything you need to know about placing orders, making payments and managing your purchases with PETS-MART.',
                'cart', [('Help Center', None), ('Ordering & Payments', None)])
    + help_blocks(BLOCKS)
    + journey('The Ordering Process', [
        ('Sign In', 'Access your approved wholesale account.'),
        ('Shop & Add to Cart', 'Select products and quantities.'),
        ('Review & Checkout', 'Confirm your order and delivery details.'),
        ('Make Payment', 'Follow the payment instructions.'),
        ('Confirmation', 'Your order proceeds once payment is verified.'),
    ])
    + notices([
        ('Full Payment Required', 'All orders must be paid in full before processing and dispatch.'),
        ('No Credit Facilities', 'Credit accounts are not offered.'),
        ('All Sales Are Final', 'Products dispatched in good condition are not returnable.'),
    ])
    + support_strip('Need Assistance With Your Order or Payment?',
                    'Our business support team is here to assist you with wholesale ordering, payment confirmation, invoices and other purchase-related enquiries.'),
)
