"""Help Center > Account & Registration. Source: client's Corrections.docx (Dec 2026)."""
from kit import banner, help_blocks, journey, support_strip, doc_buttons

BLOCKS = [
    dict(id='open-a-wholesale-account', icon='user-plus', title='Open a Wholesale Account',
         summary='Start doing business with PETS-MART.',
         buttons=doc_buttons(['Open a Wholesale Account']),
         body='<p>Whether you operate an established pet business or are preparing to open a new one, getting started with PETS-MART is simple.</p><h3>Who can register?</h3><ul><li>Pet shops and pet supply retailers</li><li>Veterinary clinics and hospitals</li><li>Commercial breeders</li><li>Pet grooming businesses</li><li>Online pet retailers</li><li>Wholesalers and distributors</li><li>Entrepreneurs planning to establish a pet business</li><li>Other qualifying pet-related businesses</li></ul><p>Our platform is exclusively for approved business customers and is not intended for individual pet owners.</p><h3>How to register</h3><ol><li>Click on Open Wholesale Account.</li><li>Complete the business registration form.</li><li>Provide accurate and up-to-date business information.</li><li>Submit your application for review and approval.</li><li>Once approved, sign in and start shopping at wholesale prices.</li></ol>'),
    dict(id='account-approval', icon='clipboard-check', title='Account Approval',
         summary='Understand our verification process.',
         buttons=doc_buttons(['Contact Business Support']),
         body='<p>All wholesale account applications are subject to verification and approval by PETS-MART.</p><p>Our verification process ensures that wholesale prices, promotions and business benefits remain exclusive to eligible business customers.</p><p>During the review process, we may request additional information or supporting documentation to verify your business.</p><ul><li>Submitting an application does not guarantee approval.</li><li>Wholesale prices and ordering privileges are restricted to approved accounts.</li><li>Incomplete or inaccurate information may delay approval.</li><li>PETS-MART reserves the right to approve or decline applications based on its business eligibility requirements.</li></ul><p>You will be notified once your application has been reviewed.</p>'),
    dict(id='access-your-account', icon='login', title='Access Your Account',
         summary='Sign in to your wholesale account.',
         buttons=doc_buttons(['Sign In']),
         body='<p>Once your wholesale account has been approved, you can sign in using your registered email address and password.</p><p>Your wholesale account gives you access to:</p><ul><li>Exclusive wholesale prices</li><li>Our extensive product portfolio</li><li>Current product availability</li><li>Online ordering</li><li>Order history</li><li>Easy reordering</li><li>Saved product lists</li><li>Wholesale promotions and special offers</li><li>Account and delivery information</li></ul><p>All wholesale orders must be placed through our official website, www.petsmartnigeria.com.</p>'),
    dict(id='manage-your-account', icon='gear', title='Manage Your Account',
         summary='Update your business information.',
         buttons=doc_buttons(['My Account']),
         body='<p>Keep your business information accurate and up to date to ensure seamless order processing, communication and delivery.</p><p>Through your account dashboard, you can manage your:</p><ul><li>Business contact information</li><li>Telephone and WhatsApp numbers</li><li>Billing information</li><li>Delivery addresses</li><li>Account password</li><li>Order history</li><li>Communication preferences</li></ul><p>Changes to your registered business name, email address or other verified business information may require additional verification by PETS-MART.</p><p>Businesses operating multiple outlets should contact our business support team for assistance with their account requirements.</p>'),
    dict(id='reset-your-password', icon='key', title='Reset Your Password',
         summary='Recover access to your account.',
         buttons=doc_buttons(['Reset Password']),
         body='<p>Forgot your password? Follow these simple steps to recover access to your account:</p><ol><li>Go to the Sign In page.</li><li>Click on Forgot Password.</li><li>Enter your registered email address.</li><li>Follow the instructions sent to your email.</li><li>Create a new password and sign in.</li></ol><p>If you do not receive the password reset email, check your spam or junk folder. If the problem persists, please contact our business support team.</p>'),
    dict(id='account-security', icon='shield', title='Account Security',
         summary='Keep your business account secure.',
         buttons=doc_buttons([]),
         body='<p>Protecting your wholesale account is important to both your business and PETS-MART.</p><ul><li>Use a strong and unique password.</li><li>Do not share your login credentials with unauthorized individuals.</li><li>Restrict account access to authorized employees of your registered business.</li><li>Sign out when using shared or public devices.</li><li>Report suspicious account activity immediately.</li><li>Keep your registered contact information up to date.</li></ul><p>Wholesale accounts are intended solely for the approved business to which they are registered. Account access must not be transferred or shared with unrelated businesses or unauthorized third parties.</p><p>PETS-MART reserves the right to review, suspend or deactivate accounts in cases of unauthorized use, inaccurate business information, fraudulent activity or violation of its <a href="/terms-and-conditions-of-sale">Terms and Conditions</a>.</p><p>PETS-MART will never ask you to disclose your account password.</p>'),
]

PAGE = dict(
    url='/account-registration',
    name='Account & Registration',
    seo_title='Account & Registration – PETS-MART Nigeria',
    description='Open, access and manage your PETS-MART wholesale account: registration, approval, sign-in, password reset and account security.',
    page_class='pm-help',
    body=banner('Help Center', 'Account & Registration', 'Your business. Your account. Your wholesale advantage.',
                'Everything you need to open, access and manage your PETS-MART wholesale account.',
                'user', [('Help Center', None), ('Account & Registration', None)])
    + help_blocks(BLOCKS)
    + journey('Your Wholesale Journey Starts Here',
              ['Submit Your Application', 'Business Verification', 'Account Approval', 'Start Shopping'],
              ('Open a Wholesale Account', '/web/signup'), 'Already registered? <a href="/web/login"><b>Sign In</b></a>')
    + support_strip(),
)
