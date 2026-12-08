"""Help Center > Technical Support. Source: client's Corrections.docx (Dec 2026).
Client's design note: compact header, six blocks and a customer support footer only; no response or
resolution times advertised. The support request form (#pm-support-form) sits below the blocks."""
from kit import banner, help_blocks, support_strip, doc_buttons, enquiry_form

BLOCKS = [
    dict(id='account-access-login-issues', icon='login', title='Account Access & Login Issues',
         summary='Help with signing in and accessing your account.',
         buttons=doc_buttons(['Sign In', 'Reset Password']),
         body='<p>If you are experiencing difficulties accessing your wholesale account, please ensure that:</p><ul><li>You are using your registered email address and correct password.</li><li>Your wholesale account has been approved.</li><li>Your internet connection is stable.</li><li>You are accessing our official website, www.petsmartnigeria.com.</li></ul><p>If you have forgotten your password, select Forgot Password on the Sign In page and follow the password recovery instructions.</p><p>If you are still unable to access your account, contact our business support team.</p>'),
    dict(id='website-browser-issues', icon='globe', title='Website & Browser Issues',
         summary='Fix pages that do not load or respond.',
         buttons=doc_buttons([]),
         body='<p>For the best browsing experience, we recommend using an updated version of a supported web browser, such as Google Chrome, Safari, Microsoft Edge or Mozilla Firefox.</p><p>If the website is not loading correctly, pages appear incomplete or certain features are not responding, try the following:</p><ol><li>Refresh the affected page.</li><li>Check your internet connection.</li><li>Clear your browser cache and cookies.</li><li>Close and reopen your browser.</li><li>Try accessing the website using another browser or device.</li><li>Temporarily disable browser extensions that may interfere with website functionality.</li></ol><p>Please note that clearing your browser cookies may require you to sign in again.</p><p>If the problem persists, contact our business support team.</p>'),
    dict(id='shopping-cart-checkout-issues', icon='cart', title='Shopping Cart & Checkout Issues',
         summary='Help with adding products and completing orders.',
         buttons=doc_buttons(['My Orders', 'Start Shopping']),
         body='<p>If you experience difficulties adding products to your shopping cart or completing an order, please check that:</p><ul><li>You are signed in to an approved wholesale account.</li><li>Your selected products are currently available.</li><li>Your requested quantities do not exceed available stock.</li><li>All required billing and delivery information has been completed.</li><li>Your internet connection remains stable throughout the checkout process.</li></ul><p>Product availability and wholesale prices may change as orders are processed.</p><p>If an error occurs during checkout, check your order history before attempting to place the order again to avoid duplicate orders.</p><p>All wholesale orders must be placed through our official website.</p>'),
    dict(id='payment-order-confirmation-issues', icon='card', title='Payment & Order Confirmation Issues',
         summary='Payment errors and unconfirmed payments.',
         buttons=doc_buttons(['Contact Payment Support']),
         body='<p>If you have made a payment but have not received confirmation, please allow time for payment verification.</p><p>Proof of payment alone does not constitute confirmation of receipt of funds.</p><p>If your payment remains unconfirmed, contact our business support team with the following information:</p><ul><li>Registered business name</li><li>Order or invoice reference number</li><li>Payment date</li><li>Amount paid</li><li>Proof of payment or transaction reference</li></ul><p>If you experience a payment error or an interrupted transaction, confirm the transaction status with your financial institution before attempting another payment.</p><p>Do not make duplicate payments for the same order without first verifying the status of your initial payment.</p><p>PETS-MART will never request your banking PIN, account password or one-time password (OTP).</p>'),
    dict(id='account-information-security', icon='shield', title='Account Information & Security',
         summary='Keep your account details correct and secure.',
         buttons=doc_buttons(['My Account', 'Reset Password']),
         body='<p>Maintaining accurate account information and protecting your login credentials are essential to the security of your wholesale account.</p><p>If you experience difficulties updating your business information, delivery addresses, billing details or registered contact information, please contact our business support team.</p><p>Changes to verified business information may require additional verification.</p><h3>Suspicious Account Activity</h3><p>If you suspect unauthorized access to your account:</p><ol><li>Change your password immediately.</li><li>Review your recent orders and account information.</li><li>Report any unauthorized transactions or account changes.</li><li>Contact PETS-MART immediately for assistance.</li></ol><p>Your wholesale account must only be accessed by authorized representatives of your registered business.</p><p>Never share your password or confidential account information with unauthorized individuals.</p>'),
    dict(id='report-a-technical-issue', icon='alert', title='Report a Technical Issue',
         summary='Tell us about a problem we should look at.',
         buttons=doc_buttons(['Report a Technical Issue']),
         body='<p>If you are unable to resolve a technical problem using the information provided on this page, please contact our business support team.</p><p>To help us investigate your issue efficiently, kindly provide:</p><ul><li>Registered business name</li><li>Registered email address</li><li>A clear description of the problem</li><li>The affected website page or feature</li><li>Date and approximate time the issue occurred</li><li>Device and browser used</li><li>Screenshot of the error message, where available</li><li>Order or invoice reference number, where applicable</li></ul><p>Please do not include passwords, banking PINs, one-time passwords or other confidential financial information in your correspondence.</p><p>Our team will review the reported issue and provide further assistance. Resolution times may vary depending on the nature and complexity of the issue.</p>'),
]

PAGE = dict(
    url='/technical-support',
    name='Technical Support',
    seo_title='Technical Support – PETS-MART Nigeria',
    description='Help with account access, website and browser issues, cart and checkout, payment confirmation and reporting technical problems on the PETS-MART wholesale platform.',
    page_class='pm-help',
    body=banner('Help Center', 'Technical Support', 'Helping You Stay Connected to Your Business.',
                'Find assistance with account access, website navigation, online ordering, payment issues and other technical difficulties on the PETS-MART wholesale platform.',
                'gear', [('Help Center', None), ('Technical Support', None)])
    + help_blocks(BLOCKS)
    + enquiry_form('technical')
    + support_strip('Need Technical Assistance?',
                    'Experiencing difficulties using our wholesale platform? Contact our business support team for assistance.'),
)
