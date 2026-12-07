# -*- coding: utf-8 -*-
"""All site wording lives here. Edit text, then run:  python tools/build.py"""

SITE = {
    "name": "Sairaj Accounting Solutions Pvt. Ltd.",
    "short": "Sairaj",
    "domain": "https://sairajaccounting.com",
    "email": "sairajfinancial@gmail.com",
    "email_neral": "sairajofficeneral@gmail.com",
    "phone_main": "0251-3504100",
    "phone_main_tel": "+912513504100",
    "mobile": "+91 93228 94750",
    "mobile_tel": "+919322894750",
    "whatsapp": "919322894750",
}

OFFICES = [
    {
        "badge": "Registered office",
        "city": "Badlapur (E)",
        "address": "Shop No. 2 &amp; 3, Sairaj Apartment,<br>Near Thackray Garden, MIDC Road,<br>Badlapur (E) – 421 503, Dist. Thane (MH)",
        "rows": [
            ("Telephone", '<a href="tel:+912513504100">0251-3504100</a> – 129 (30 lines)'),
            ("Office mobile", '<a href="tel:+919921899555">99218 99555</a> · <a href="tel:+917721004555">77210 04555</a> · <a href="tel:+917887892555">78878 92555</a> · <a href="tel:+918698896555">86988 96555</a> · <a href="tel:+919168767555">91687 67555</a>'),
            ("Email", '<a href="mailto:sairajfinancial@gmail.com">sairajfinancial@gmail.com</a>'),
        ],
        "map": "https://www.google.com/maps?q=Sairaj+Apartment+MIDC+Road+Badlapur+East+421503&amp;output=embed",
    },
    {
        "badge": "Branch office",
        "city": "Neral (W)",
        "address": "Flat C102, Regency Plaza,<br>Nirman Nagari, Station Road,<br>Neral (W) – 410 101, Dist. Raigad (MH)",
        "rows": [
            ("Office mobile", '<a href="tel:+918698442555">86984 42555</a> · <a href="tel:+918698449555">86984 49555</a>'),
            ("Email", '<a href="mailto:sairajofficeneral@gmail.com">sairajofficeneral@gmail.com</a>'),
        ],
        "map": "https://www.google.com/maps?q=Regency+Plaza+Nirman+Nagari+Station+Road+Neral+West+410101&amp;output=embed",
    },
]

ASSOCIATES = [
    "Dattaraj Associates LLP",
    "Shailendra S. Bhostekar &amp; Associates",
    "Sairaj Financial Consultancy Services",
    "Sairaj Accounting Solutions Pvt. Ltd.",
    "DNS Financial Solutions",
    "Saideep Financial Solutions",
    "Gargi Accounting Solutions",
    "Sai Ballaleshwar Accounting Solutions",
]

# ---------------------------------------------------------------- services
# group = which column of the Services menu the page sits in
SERVICES = [
    {
        "slug": "income-tax", "icon": "tax", "group": "Tax Advisory",
        "name": "Income Tax &amp; Tax Planning",
        "menu": "Income Tax &amp; Tax Planning",
        "title": "Income Tax Return Filing &amp; Tax Planning in Badlapur and Neral",
        "lead": "Pay the right tax – not a rupee more. We prepare and file returns, plan the year ahead and reply to notices for individuals, professionals, firms and companies.",
        "short": "Returns, TDS, advance tax and year-round tax planning.",
        "what": "Income tax work is more than filing a return once a year. Choosing the right regime, claiming every deduction you are entitled to, paying advance tax on time and keeping proofs ready for a notice all decide how much you finally pay. Our team handles the full cycle so you file accurately and on time, every year.",
        "challenges": [
            ("Missed deductions", "Paying more tax because eligible deductions and exemptions were never claimed."),
            ("Notices from the department", "Mismatch notices, defective-return letters and demands that need a correct, timely reply."),
            ("Interest and late fees", "Penal interest for missed advance tax and late fees for returns filed after the due date."),
            ("Old vs new regime confusion", "Not knowing which tax regime actually leaves more money in your hand."),
        ],
        "offers": [
            ("ITR filing", "Returns for salaried individuals, professionals, HUFs, partnership firms, LLPs and companies."),
            ("Tax planning", "Year-round advice on investments, deductions and the regime that suits you best."),
            ("TDS returns", "TDS deduction, challan payment, quarterly returns and Form 16 / 16A issue."),
            ("Advance tax", "Estimating income and paying advance tax instalments on time to avoid interest."),
            ("Notice replies", "Drafting replies and representing you for intimations, scrutiny and demand notices."),
            ("Capital gains", "Computation for sale of property, shares and mutual funds, with exemption planning."),
        ],
        "faqs": [
            ("Who needs to file an income tax return?", "Anyone whose income is above the basic exemption limit must file. Filing is also advisable to claim refunds, carry forward losses, or keep a record of income for loans and visas."),
            ("Which documents should I bring for my return?", "PAN, Aadhaar, Form 16 or income details, bank statements, interest certificates, investment proofs and details of any property or share sale. We give you an exact checklist after the first call."),
            ("Can you help if I already received a notice?", "Yes. Bring the notice and your filed return; we review the mismatch, prepare the reply and file it on the portal."),
            ("Do you file returns for businesses as well?", "Yes – proprietors, partnership firms, LLPs and private limited companies, including the accounts and audit coordination needed before the return."),
        ],
    },
    {
        "slug": "gst", "icon": "gst", "group": "Tax Advisory",
        "name": "GST Registration &amp; Returns",
        "menu": "GST Registration &amp; Returns",
        "title": "GST Registration, Return Filing &amp; Compliance for Small Businesses",
        "lead": "From your first GSTIN to every monthly and annual return – filed on time, reconciled properly, and backed by help whenever a notice arrives.",
        "short": "New GSTIN, monthly returns, ITC reconciliation and notices.",
        "what": "GST touches every sale and purchase your business makes. Getting registered under the right category, filing GSTR-1 and GSTR-3B on time, and matching your input tax credit with your suppliers' filings keeps cash from getting stuck and penalties away. We take this monthly routine off your desk.",
        "challenges": [
            ("Returns piling up", "Monthly and quarterly due dates that are easy to miss when you are busy running the business."),
            ("Blocked input tax credit", "Credit lost because supplier invoices do not appear in GSTR-2B."),
            ("Late fees and interest", "Charges that add up quickly when returns are delayed."),
            ("Notices and cancellations", "Registration suspended or cancelled for non-filing, and notices for mismatches."),
        ],
        "offers": [
            ("GST registration", "New registration, amendments, additional places of business and composition scheme."),
            ("Monthly / quarterly returns", "GSTR-1, GSTR-3B and QRMP filings prepared from your sales and purchase data."),
            ("ITC reconciliation", "Matching purchases with GSTR-2B so you claim every rupee of eligible credit."),
            ("Annual return", "GSTR-9 and reconciliation with your books of account."),
            ("E-way bill &amp; e-invoice", "Set-up and guidance for e-way bills and e-invoicing where applicable."),
            ("Notices &amp; revocation", "Replies to notices and revocation of cancelled registrations."),
        ],
        "faqs": [
            ("When is GST registration compulsory?", "Mainly when your turnover crosses the threshold for your state and type of supply, or when you make inter-state taxable supplies or sell through e-commerce operators. We check your case and register you under the right category."),
            ("What do you need from me every month?", "Your sales invoices, purchase bills and any credit/debit notes – as soft copies, Excel or a Tally/accounting export. We prepare the return and share it for your approval before filing."),
            ("Can you revive a cancelled GST number?", "In many cases, yes – by filing pending returns and applying for revocation within the allowed time. Contact us early."),
            ("Should I opt for the composition scheme?", "It can reduce compliance for small traders and manufacturers but has restrictions on input credit and inter-state sales. We compare both options with your numbers."),
        ],
    },
    {
        "slug": "accounting-audit", "icon": "books", "group": "Accounting Solutions",
        "name": "Accounts Writing &amp; Auditing",
        "menu": "Accounts Writing &amp; Auditing",
        "title": "Bookkeeping, Accounts Writing &amp; Audit Support",
        "lead": "Clean, up-to-date books so you always know where your business stands – and a smooth audit when the year closes.",
        "short": "Bookkeeping, final accounts, MIS and audit coordination.",
        "what": "Good books are the base for every tax return, loan application and business decision. We write your accounts regularly, reconcile bank and party balances, prepare your balance sheet and profit &amp; loss account, and coordinate the audit so year-end is not a last-minute rush.",
        "challenges": [
            ("Books not up to date", "Entries pending for months, making it impossible to know profit or cash position."),
            ("Unreconciled balances", "Bank, debtor and creditor balances that do not match."),
            ("Year-end rush", "Accounts finalised in a hurry just before the tax audit or return due date."),
            ("No clear reports", "Owners who cannot see sales, expenses or outstanding payments at a glance."),
        ],
        "offers": [
            ("Bookkeeping", "Daily, weekly or monthly accounts writing in Tally or your preferred software."),
            ("Bank reconciliation", "Regular matching of bank statements with your books."),
            ("Final accounts", "Balance sheet, profit &amp; loss account and schedules at the year end."),
            ("Audit coordination", "Preparing schedules and working with the auditor for statutory and tax audits."),
            ("MIS reports", "Simple monthly reports on sales, expenses, receivables and payables for owners."),
            ("Accounts clean-up", "Bringing old, incomplete or messy books up to date."),
        ],
        "faqs": [
            ("Do I need to visit your office for bookkeeping?", "No. You can share bills and statements by email or WhatsApp, or we can collect them. Many clients visit only for the year-end meeting."),
            ("Which accounting software do you use?", "Mostly Tally, and we can work with the software you already use."),
            ("Can you fix accounts that are pending for previous years?", "Yes. We rebuild the books from bank statements and bills, reconcile balances and bring them up to date."),
            ("Do you arrange the statutory or tax audit?", "We prepare the books and schedules, and coordinate with a practising Chartered Accountant from our associate network for audits that legally require one."),
        ],
    },
    {
        "slug": "project-finance", "icon": "bank", "group": "Accounting Solutions",
        "name": "Project Reports &amp; Bank Finance",
        "menu": "Project Reports &amp; Bank Finance",
        "title": "Project Reports, CMA Data &amp; Bank Loan Documentation",
        "lead": "Well-prepared numbers make a stronger case to your bank. We prepare project reports and financials that help your loan application move forward.",
        "short": "DPRs, CMA data and documents for term loans and working capital.",
        "what": "Banks lend on the strength of your numbers. A clear project report, realistic projections and complete documentation make the difference between a file that moves and one that comes back with questions. We prepare bank-ready reports for new projects, expansion and working capital.",
        "challenges": [
            ("File returned by the bank", "Loan applications sent back for missing documents or weak projections."),
            ("Unrealistic projections", "Numbers that do not match past performance and fail the bank's scrutiny."),
            ("Unclear eligibility", "Not knowing how much loan the business can actually support."),
            ("Scattered documents", "KYC, financials, returns and quotations not organised in one file."),
        ],
        "offers": [
            ("Detailed project reports", "DPRs for new ventures and expansion with cost of project and means of finance."),
            ("CMA data", "Credit Monitoring Arrangement statements for working capital limits."),
            ("Projected financials", "Projected balance sheet, profit &amp; loss, cash flow and ratio analysis."),
            ("Loan documentation", "Organising financials, ITRs, GST returns and KYC into a complete file."),
            ("Renewal &amp; enhancement", "Annual renewal statements and enhancement proposals for existing limits."),
            ("Subsidy guidance", "Guidance on government schemes that may apply to your project."),
        ],
        "faqs": [
            ("What is the difference between a project report and CMA data?", "A project report explains a new project or expansion. CMA data is a standard set of past and projected statements banks use to assess working capital limits."),
            ("How long does a project report take?", "Usually a few working days once we receive the quotations, past financials and your project details."),
            ("Do you guarantee loan approval?", "No – approval is always the bank's decision. We make sure your application is complete, consistent and well presented."),
            ("Which documents do I need?", "KYC, last 2–3 years' financials and ITRs, GST returns, bank statements and quotations for the assets you plan to buy. We share the exact list."),
        ],
    },
    {
        "slug": "rera", "icon": "building", "group": "Compliance &amp; Registration",
        "name": "RERA Registration &amp; Compliance",
        "menu": "RERA Registration &amp; Compliance",
        "title": "MahaRERA Project Registration &amp; Ongoing Compliance",
        "lead": "Stay on the right side of MahaRERA from launch to possession – project registration, agent registration and every periodic update in between.",
        "short": "Project and agent registration, quarterly updates and certificates.",
        "what": "Under RERA, real estate projects must be registered before they are advertised or sold, and promoters must keep the project's details and progress updated throughout construction. We handle the filings and documentation so builders and agents can focus on the project.",
        "challenges": [
            ("Registration before launch", "Projects that cannot be marketed until MahaRERA registration is complete."),
            ("Periodic updates", "Quarterly progress and status updates that are easy to fall behind on."),
            ("Separate project account", "Rules on depositing and withdrawing money from the designated project account."),
            ("Extensions and corrections", "Changes in completion dates or project details that need formal applications."),
        ],
        "offers": [
            ("Project registration", "Complete MahaRERA registration for promoters and developers."),
            ("Agent registration", "Registration and renewal for real estate agents."),
            ("Quarterly updates", "Uploading progress, bookings and status as required."),
            ("Withdrawal certificates", "Coordinating certificates needed for withdrawals from the project account."),
            ("Annual compliance", "Annual statements of accounts and related filings."),
            ("Extensions &amp; changes", "Applications for extension, correction and project modification."),
        ],
        "faqs": [
            ("Which projects need RERA registration?", "Most residential and commercial projects above the size limits set under the Act must be registered before they are advertised or sold. We check your project's details and tell you what applies."),
            ("Do real estate agents need to register?", "Yes, agents who facilitate the sale of registered projects must register with MahaRERA."),
            ("What happens if quarterly updates are missed?", "Delays can attract notices and penalties and may affect the project's standing on the portal. We set up a calendar so updates go in on time."),
            ("Do you also handle the project's accounts and GST?", "Yes – many builders use us for accounts, GST, income tax and RERA together, so all filings stay consistent."),
        ],
    },
    {
        "slug": "business-registration", "icon": "briefcase", "group": "Compliance &amp; Registration",
        "name": "Firm, Company &amp; LLP Registration",
        "menu": "Company, LLP &amp; Firm Registration",
        "title": "Register Your Partnership Firm, Private Limited Company or LLP",
        "lead": "Choose the right structure and set up your business the right way from day one – without the running around.",
        "short": "Partnership, Pvt. Ltd., LLP, PAN/TAN, Udyam and more.",
        "what": "The structure you choose affects your tax, liability, funding options and compliance for years. We explain the options in plain language, prepare the documents and complete the registration, along with the PAN, TAN, GST, Udyam and bank-account formalities that follow.",
        "challenges": [
            ("Wrong structure", "Starting as a proprietorship or firm when an LLP or company would suit better – or the other way round."),
            ("Document back-and-forth", "Applications rejected for small errors in names, addresses or signatures."),
            ("Post-registration steps", "PAN, TAN, GST, bank account and licences that are forgotten after incorporation."),
            ("Annual compliance", "Company and LLP filings that start from the very first year."),
        ],
        "offers": [
            ("Partnership firm", "Partnership deed drafting and firm registration."),
            ("Private limited company", "Name approval, incorporation, PAN and TAN."),
            ("LLP registration", "Incorporation and LLP agreement drafting."),
            ("Udyam (MSME)", "Udyam registration to access MSME benefits."),
            ("Other registrations", "Shop &amp; Establishment, Professional Tax and Import Export Code."),
            ("ROC compliance", "Annual returns and filings for companies and LLPs."),
        ],
        "faqs": [
            ("Should I register a company or an LLP?", "It depends on how many owners you have, how you plan to raise money, and the compliance you are comfortable with. We compare both for your situation in the first meeting."),
            ("How long does incorporation take?", "Usually one to two weeks once all documents and signatures are ready, depending on government processing times."),
            ("What documents are required?", "PAN, Aadhaar, photos and contact details of the partners or directors, and address proof for the registered office. We share the full list."),
            ("Do you help after registration?", "Yes – GST registration, accounts, returns and annual ROC filings, so the business stays compliant from year one."),
        ],
    },
]

SERVICE_GROUPS = ["Tax Advisory", "Accounting Solutions", "Compliance &amp; Registration"]

# ---------------------------------------------------------------- industries
INDUSTRIES = [
    {
        "slug": "real-estate", "icon": "building", "name": "Real Estate &amp; Construction",
        "lead": "Builders, developers and contractors juggle RERA, GST on construction, project accounts and bank finance at the same time. We keep all of it in one place.",
        "needs": ["MahaRERA project and agent registration", "Quarterly RERA updates and project-account certificates", "GST on works contracts and under-construction sales", "Project reports for construction finance", "Project-wise accounting and cost tracking"],
        "services": ["rera", "gst", "project-finance", "accounting-audit"],
    },
    {
        "slug": "traders-distributors", "icon": "truck", "name": "Traders &amp; Distributors",
        "lead": "High invoice volumes, thin margins and credit to customers – traders need accurate GST, tight receivables and working-capital support.",
        "needs": ["Monthly GST returns and ITC reconciliation", "E-way bill guidance", "Debtor and creditor reconciliation", "CMA data for cash-credit limits", "Stock and margin reports for owners"],
        "services": ["gst", "accounting-audit", "project-finance", "income-tax"],
    },
    {
        "slug": "manufacturing-msme", "icon": "factory", "name": "Manufacturing &amp; MSMEs",
        "lead": "Small factories and workshops around Badlapur MIDC need compliance that keeps up with production – and finance to grow.",
        "needs": ["Udyam registration and MSME benefits", "GST on purchases, job work and sales", "Project reports for machinery and expansion loans", "Costing and monthly MIS", "Tax audit coordination"],
        "services": ["business-registration", "gst", "project-finance", "accounting-audit"],
    },
    {
        "slug": "professionals-salaried", "icon": "user", "name": "Professionals &amp; Salaried",
        "lead": "Doctors, lawyers, consultants and salaried families – file correctly, plan taxes ahead and keep records ready for loans and visas.",
        "needs": ["Income tax returns and regime comparison", "Advance tax for professionals", "Capital gains on property and investments", "Replies to income tax notices", "Books of account for professionals"],
        "services": ["income-tax", "accounting-audit"],
    },
    {
        "slug": "startups", "icon": "rocket", "name": "Startups &amp; New Businesses",
        "lead": "Starting something new? Get the structure, registrations and first-year compliance right before they become problems.",
        "needs": ["Choosing between proprietorship, partnership, LLP and company", "Incorporation, PAN, TAN and GST", "Bookkeeping from day one", "First-year ROC and tax filings", "Project report for the first loan"],
        "services": ["business-registration", "gst", "accounting-audit", "project-finance"],
    },
    {
        "slug": "retail-shops", "icon": "shop", "name": "Retail &amp; Shops",
        "lead": "Shops, showrooms and service outlets need simple, dependable GST and accounting so the owner can focus on customers.",
        "needs": ["GST registration or composition scheme", "Monthly returns from billing-software data", "Shop &amp; Establishment registration", "Accounts and income tax for the owner", "Loans for stock and fit-outs"],
        "services": ["gst", "income-tax", "business-registration", "project-finance"],
    },
]

# ---------------------------------------------------------------- hero slides (home)
SLIDES = [
    ("GST Registration &amp; Returns", "GST returns piling up every month?", "Get a <b>FREE</b> GST compliance check", "gst", "gold"),
    ("Income Tax &amp; Tax Planning", "Paying more tax than you need to?", "Get a <b>FREE</b> tax-planning review", "income-tax", "navy"),
    ("Firm, Company &amp; LLP Registration", "Starting a new business?", "Get <b>FREE</b> advice on the right structure", "business-registration", "gold"),
    ("RERA Registration &amp; Compliance", "Launching a real estate project?", "Get a <b>FREE</b> RERA requirements check", "rera", "navy"),
    ("Project Reports &amp; Bank Finance", "Need a loan to grow your business?", "Get a <b>FREE</b> loan-readiness review", "project-finance", "gold"),
]

# ---------------------------------------------------------------- compliance calendar
# Statutory due dates commonly applicable. Dates can be extended by the government – always confirm.
CALENDAR = [
    ("Every month", [
        ("7th", "TDS / TCS payment for the previous month"),
        ("11th", "GSTR-1 (monthly filers)"),
        ("13th", "IFF – optional invoice upload (QRMP filers)"),
        ("20th", "GSTR-3B (monthly filers)"),
    ]),
    ("Quarterly", [
        ("13th", "GSTR-1 for QRMP filers – month after the quarter"),
        ("22nd / 24th", "GSTR-3B for QRMP filers (date depends on state)"),
        ("31 Jul · 31 Oct · 31 Jan · 31 May", "TDS returns for the four quarters"),
        ("18th", "CMP-08 for composition dealers – month after the quarter"),
    ]),
    ("Advance tax", [
        ("15 Jun", "First instalment – 15% of estimated tax"),
        ("15 Sep", "Second instalment – up to 45%"),
        ("15 Dec", "Third instalment – up to 75%"),
        ("15 Mar", "Final instalment – 100%"),
    ]),
    ("Annual", [
        ("31 Jul", "Income tax return – individuals and others not requiring audit"),
        ("30 Sep", "Tax audit report"),
        ("31 Oct", "Income tax return – businesses requiring audit"),
        ("31 Dec", "GSTR-9 / 9C annual GST return"),
    ]),
]

# ---------------------------------------------------------------- FAQ (general)
FAQ_GENERAL = [
    ("Where are your offices?", "Our registered office is at Shop No. 2 &amp; 3, Sairaj Apartment, Near Thackray Garden, MIDC Road, Badlapur (E). Our branch is at Flat C102, Regency Plaza, Nirman Nagari, Station Road, Neral (W)."),
    ("Do I have to visit the office?", "Not necessarily. Most documents can be shared on WhatsApp or email, and we can discuss your work on the phone. You are always welcome to visit either office."),
    ("Which clients do you work with?", "Salaried individuals, professionals, shops, traders, manufacturers, builders and new companies – mostly in Badlapur, Ambernath, Neral, Karjat and the wider Thane and Raigad districts."),
    ("How are your fees decided?", "Fees depend on the type and volume of work. We share the fee before starting, so there are no surprises."),
    ("Is Sairaj a certified company?", "Yes, Sairaj Accounting Solutions Pvt. Ltd. is an ISO/IEC 9001:2015 QMS certified company."),
    ("How do I get started?", "Call us, send a WhatsApp message, or fill in the enquiry form. We will tell you what documents are needed and the next steps."),
]

# ---------------------------------------------------------------- blog
POSTS = [
    {
        "slug": "gst-due-dates-small-business", "tag": "GST", "icon": "gst",
        "title": "GST due dates every small business should keep on the wall",
        "summary": "A plain-language guide to the monthly and quarterly GST returns, what each one contains and how to never pay a late fee again.",
        "body": """
<p>Most GST penalties small businesses pay are not for wrong tax – they are for <b>late returns</b>. The good news: the calendar is predictable. Here is what each return is, and how to stay ahead of it.</p>
<h2>The two returns that matter every month</h2>
<table><tr><th>Return</th><th>What it contains</th><th>Usual due date</th></tr>
<tr><td>GSTR-1</td><td>Details of your sales invoices</td><td>11th of the next month (monthly filers)</td></tr>
<tr><td>GSTR-3B</td><td>Summary of sales, input tax credit and tax paid</td><td>20th of the next month (monthly filers)</td></tr></table>
<p>If your turnover is small, you may be under the <b>QRMP scheme</b> – you file returns quarterly but still pay tax monthly. Composition dealers file CMP-08 every quarter and an annual return instead.</p>
<h2>Why GSTR-1 should go in first</h2>
<p>Your customers claim input tax credit only when your invoices appear in their GSTR-2B. Filing GSTR-1 late does not just cost you a fee – it can delay your customers' credit and damage the relationship.</p>
<h2>Three habits that stop late fees</h2>
<ol><li><b>Close the month by the 5th.</b> Send all sales bills, purchase bills and credit notes to your accountant in the first week.</li>
<li><b>Reconcile purchases with GSTR-2B</b> before filing GSTR-3B, so you claim only credit that is actually available.</li>
<li><b>Keep the money ready.</b> Returns cannot be filed until tax is paid, so set aside GST from every sale.</li></ol>
<p class="note">Due dates are sometimes extended by the government. Check our <a href="../compliance-calendar.html">compliance calendar</a> or call us to confirm the current date.</p>
""",
    },
    {
        "slug": "old-vs-new-tax-regime", "tag": "Income Tax", "icon": "tax",
        "title": "Old vs new tax regime: five questions to ask before you choose",
        "summary": "The new regime is the default, but it is not right for everyone. Answer these five questions to see which one leaves more in your pocket.",
        "body": """
<p>Every year salaried people and professionals face the same question: stay with the <b>new tax regime</b> (the default) or opt for the <b>old regime</b> with its deductions? The answer depends on your own numbers. Ask yourself these five questions.</p>
<h2>1. How much do you actually claim in deductions?</h2>
<p>The old regime rewards people who invest and spend in specific ways – provident fund, life insurance, ELSS, tuition fees, health insurance and home-loan interest. If your total deductions are small, the new regime's lower rates usually win.</p>
<h2>2. Do you have a home loan?</h2>
<p>Interest on a self-occupied home loan is a large deduction under the old regime but is not available in the new one. Home-loan borrowers should always compare both.</p>
<h2>3. Do you receive HRA?</h2>
<p>House Rent Allowance exemption is available only in the old regime. If you pay significant rent in a metro or large city, calculate carefully.</p>
<h2>4. Are you salaried or running a business?</h2>
<p>Salaried people can usually choose afresh each year. Those with business or professional income have stricter rules on switching back and forth, so the choice needs more thought.</p>
<h2>5. Have you run the numbers both ways?</h2>
<p>Rates, slabs and rebates change in many Budgets. The only reliable way is to calculate your tax under both regimes with current-year figures.</p>
<p class="note">Bring your salary slip or income details and investment proofs – we will compare both regimes for you before you file. <a href="../contact.html">Contact us</a>.</p>
""",
    },
    {
        "slug": "company-vs-llp-vs-partnership", "tag": "Registration", "icon": "briefcase",
        "title": "Private limited company, LLP or partnership firm – which suits you?",
        "summary": "A side-by-side look at the three most common business structures for small and growing businesses in India.",
        "body": """
<p>When two or more people start a business together, the first decision is the structure. Each option has a different mix of liability, compliance and credibility.</p>
<table><tr><th></th><th>Partnership firm</th><th>LLP</th><th>Private limited company</th></tr>
<tr><td>Liability of owners</td><td>Unlimited</td><td>Limited to agreed contribution</td><td>Limited to shares</td></tr>
<tr><td>Separate legal entity</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Annual compliance</td><td>Low</td><td>Moderate</td><td>Higher</td></tr>
<tr><td>Raising equity investment</td><td>Difficult</td><td>Limited</td><td>Easiest</td></tr>
<tr><td>Set-up effort</td><td>Low</td><td>Moderate</td><td>Moderate</td></tr></table>
<h2>Choose a partnership firm if…</h2>
<p>You are a small family or local business, trust your partners fully, and want the simplest set-up and running costs.</p>
<h2>Choose an LLP if…</h2>
<p>You want limited liability and a separate legal identity, but prefer lighter compliance than a company – common for professional firms and small businesses.</p>
<h2>Choose a private limited company if…</h2>
<p>You plan to grow, bring in investors, issue shares to employees or work with larger customers who prefer dealing with companies.</p>
<p class="note">Not sure? We compare the options for your situation in a short meeting. See our <a href="../services/business-registration.html">registration services</a>.</p>
""",
    },
    {
        "slug": "project-report-bank-loan", "tag": "Bank Finance", "icon": "bank",
        "title": "What banks look for in a project report",
        "summary": "Before you apply for a business loan, make sure your project report answers the questions every credit officer will ask.",
        "body": """
<p>A project report is your business plan written in the language a bank understands. Credit officers read many of them – here is what makes one stand out.</p>
<h2>1. A clear story of the project</h2>
<p>What will you make or sell, who will buy it, and why will this business succeed? Keep it short and specific.</p>
<h2>2. Cost of project and means of finance</h2>
<p>List every cost – land, building, machinery, pre-operative expenses and working capital – supported by quotations, and show how it will be funded: your contribution, the term loan and other sources.</p>
<h2>3. Realistic projections</h2>
<p>Projected sales, costs and profit should be consistent with your past performance or industry norms. Over-optimistic numbers are the most common reason files come back.</p>
<h2>4. Repayment capacity</h2>
<p>Banks look closely at whether cash from the business comfortably covers loan instalments and interest. Your report should show this clearly year by year.</p>
<h2>5. Complete supporting documents</h2>
<p>KYC, past financial statements, income tax returns, GST returns, bank statements and quotations – organised and consistent with the report.</p>
<p class="note">We prepare project reports and CMA data for term loans and working capital. <a href="../services/project-finance.html">See how we help</a>.</p>
""",
    },
]
