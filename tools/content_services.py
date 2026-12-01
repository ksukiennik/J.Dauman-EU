"""Service pages: /services/<slug>/

Figures quoted are for the 2026/27 UK tax year. Review every April.
"""

SERVICE_GROUPS = [
    ("accounting", "Accounting",
     "Records, returns and payroll kept accurate and on time, so you always know where your business stands."),
    ("tax", "Tax",
     "Planning and compliance for personal and company taxes, with every relief you are entitled to claimed."),
    ("advisory", "Business Advisory",
     "Setting up, structuring and growing your business, in the UK and beyond."),
]

SERVICES = [
    # ---------------- Accounting ----------------
    dict(
        slug="bookkeeping", group="accounting", name="Bookkeeping",
        h1="Bookkeeping services <em>for small businesses in London</em>",
        meta="Cloud bookkeeping for sole traders and limited companies in West London. Monthly reconciliations, VAT-ready records and management figures from J. Dauman & Co.",
        lead="Accurate, up-to-date books are the foundation of every tax return, VAT return and business decision. We keep yours in order every month, so year end is never a scramble.",
        intro=[
            "Most of our clients do not want to spend their evenings matching receipts to bank lines. We set you up on cloud software, connect your bank feeds and take over the routine: categorising transactions, reconciling accounts, chasing missing paperwork and flagging anything unusual.",
            "Because your books are current, you get figures you can actually use during the year, not just a set of accounts nine months after it ends. That matters even more now that Making Tax Digital requires many sole traders and landlords to keep digital records and send quarterly updates to HMRC.",
        ],
        includes=[
            "Set-up or migration to Xero, QuickBooks or FreeAgent",
            "Bank, card and payment-platform reconciliations",
            "Sales and purchase ledger management",
            "Receipt capture and digital record-keeping",
            "Monthly or quarterly management figures",
            "Records kept ready for VAT, Making Tax Digital and year-end accounts",
        ],
        who=["Sole traders and the self-employed", "Limited companies", "E-commerce sellers with high transaction volumes", "Landlords with several properties"],
        faqs=[
            ("Which bookkeeping software do you use?", "We work with the main cloud packages, including Xero, QuickBooks and FreeAgent. If you already use one, we will work in it; if not, we recommend the one that fits your business and set it up for you."),
            ("How often will you update my books?", "Monthly for most clients, weekly for high-volume businesses. VAT-registered businesses and anyone in Making Tax Digital for Income Tax need their records current at least every quarter."),
            ("Can you catch up on records that are behind?", "Yes. We regularly take on businesses with months or years of unreconciled records, bring them up to date and then keep them current."),
        ],
        posts=["how-when-to-outsource-your-bookkeeping", "making-tax-digital-what-it-means-for-your-business", "best-payment-gateways-uk"],
    ),
    dict(
        slug="self-assessment", group="accounting", name="Self-Assessment",
        h1="Self Assessment <em>tax returns, done properly</em>",
        meta="Self Assessment tax return service in West London. We prepare and file your return, calculate payments on account and help you avoid HMRC penalties.",
        lead="We prepare and file your Self Assessment tax return, explain what you owe and when, and make sure you claim every expense and allowance you are entitled to.",
        intro=[
            "If you are self-employed, a landlord, a company director taking dividends, or you have income that is not taxed at source, you will usually need to file a Self Assessment return. The online deadline is 31 January after the end of the tax year, and late filing triggers penalties even if you owe nothing.",
            "We gather your figures, check them against HMRC records, prepare the return and send it to you to approve before filing. You get a clear summary of the tax due, your payments on account and the dates they fall due.",
            "The rules are changing. Making Tax Digital for Income Tax applies to sole traders and landlords with qualifying income over £50,000 from April 2026, and over £30,000 from April 2027, with a new points-based penalty regime alongside it. We will tell you if and when it applies to you.",
        ],
        includes=[
            "Registration with HMRC if you are filing for the first time",
            "Preparation and online filing of your tax return",
            "Self-employment, rental, dividend, savings and foreign income",
            "Capital gains reporting",
            "Payments on account calculations and reduction claims where appropriate",
            "Reminders well ahead of every deadline",
        ],
        who=["Sole traders and freelancers", "Company directors", "Landlords", "Anyone with untaxed or overseas income"],
        faqs=[
            ("When is the Self Assessment deadline?", "31 October for paper returns and 31 January for online returns, following the end of the tax year on 5 April. Any tax owed is also due on 31 January."),
            ("What are payments on account?", "Advance payments towards next year's tax, due on 31 January and 31 July. Each is normally half of the previous year's bill. If your income has fallen, we can apply to reduce them."),
            ("Do I need to register for Making Tax Digital?", "If you are a sole trader or landlord with qualifying income above £50,000, you are already in from April 2026; above £30,000, from April 2027. We will check your position and handle the quarterly updates for you."),
        ],
        posts=["self-assessment-a-straightforward-guide", "payments-on-account-explained", "self-assessment-penalties-are-changing-from-april-2027", "common-tax-return-mistakes"],
    ),
    dict(
        slug="payroll", group="accounting", name="Payroll Services",
        h1="Payroll services <em>you never have to think about</em>",
        meta="Outsourced payroll for small businesses in London. RTI submissions, payslips, auto-enrolment pensions and benefits-in-kind payrolling handled by J. Dauman & Co.",
        lead="We run your payroll accurately and on time: payslips, Real Time Information submissions to HMRC, pensions and year-end forms, for one director or a full team.",
        intro=[
            "Payroll mistakes are costly and visible. Your staff notice immediately, and HMRC penalties follow late or incorrect RTI submissions. Outsourcing it means one less deadline on your desk every month.",
            "We process each pay run, send payslips to your employees, file the Full Payment Submission to HMRC and tell you exactly what to pay and when. We also manage auto-enrolment duties with your pension provider.",
            "From April 2027 most benefits in kind will have to be reported and taxed through payroll rather than on P11D forms. We are preparing clients now so the change is a non-event.",
        ],
        includes=[
            "Weekly, fortnightly or monthly pay runs",
            "Payslips, P45s and P60s",
            "RTI submissions (FPS and EPS) to HMRC",
            "Auto-enrolment pension assessments and contributions",
            "Statutory sick, maternity and paternity pay",
            "Director-only payroll and salary/dividend planning",
            "Payrolling of benefits in kind",
        ],
        who=["Limited company directors", "Small employers", "Restaurants and hospitality businesses", "Medical and dental practices"],
        faqs=[
            ("Do I need to run payroll if I am the only director?", "If you pay yourself a salary, yes. Most director-shareholders take a small salary through payroll plus dividends, and we will advise on the most efficient mix each year."),
            ("Can you take over payroll part-way through the tax year?", "Yes. We import year-to-date figures from your current provider so your employees' records stay continuous."),
            ("What changes in April 2027?", "Mandatory payrolling of most benefits in kind, such as company cars and medical insurance. Tax on these will be collected through PAYE in real time instead of through P11D forms after the year end."),
        ],
        posts=["mandatory-payrolling-of-benefits-in-kind-from-april-2027", "p45-vs-p60-paye-forms", "best-payroll-software"],
    ),
    dict(
        slug="vat", group="accounting", name="VAT",
        h1="VAT returns <em>and VAT advice</em>",
        meta="VAT registration, quarterly VAT returns under Making Tax Digital, flat rate and EU VAT advice for UK businesses from J. Dauman & Co.",
        lead="From deciding when to register to filing every quarterly return under Making Tax Digital, we handle your VAT so you pay the right amount and nothing more.",
        intro=[
            "You must register for VAT when your taxable turnover goes over £90,000 in any rolling 12-month period, or if you expect it to in the next 30 days. Many businesses also register voluntarily to reclaim VAT on costs.",
            "We help you choose the right scheme, whether standard, cash accounting or flat rate, register you with HMRC, and prepare and submit your returns through MTD-compatible software. If you sell goods or services to customers in the EU, we also advise on import VAT, the EU One Stop Shop and the reverse charge.",
        ],
        includes=[
            "VAT registration and scheme selection",
            "Quarterly or monthly VAT returns filed under Making Tax Digital",
            "Flat Rate and cash accounting scheme reviews",
            "Partial exemption and capital goods calculations",
            "EU VAT, OSS and import VAT advice",
            "Support with HMRC VAT enquiries and visits",
        ],
        who=["Businesses approaching the £90,000 threshold", "E-commerce sellers", "Contractors and consultants", "Importers and exporters"],
        faqs=[
            ("When do I have to register for VAT?", "When taxable turnover exceeds £90,000 in a rolling 12-month period, or if you expect it to exceed that in the next 30 days alone. Registration must be made within 30 days."),
            ("Should I register voluntarily?", "It can make sense if your customers are VAT-registered businesses or if you have significant VAT on costs. It rarely makes sense if you sell mainly to consumers. We will run the numbers before you decide."),
            ("Do you handle EU VAT?", "Yes. We advise UK businesses on selling to EU customers, including OSS registration and import rules, and our group has its own teams in Poland."),
        ],
        posts=["how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026", "one-stop-shop-vat", "eu-reverse-charge-vat", "import-vat-eu-to-uk"],
    ),
    dict(
        slug="making-tax-digital", group="accounting", name="Making Tax Digital", new=True,
        h1="Making Tax Digital <em>for Income Tax</em>",
        meta="Making Tax Digital for Income Tax support for sole traders and landlords: software set-up, quarterly updates and final declarations, from J. Dauman & Co.",
        lead="Making Tax Digital for Income Tax changes how sole traders and landlords report to HMRC. We get you ready, keep your digital records and send every quarterly update for you.",
        intro=[
            "Under MTD for Income Tax, self-employed people and landlords keep digital records and send a summary of income and expenses to HMRC every quarter, followed by a final declaration after the year end.",
            "It applies from April 2026 if your qualifying income from self-employment and property is over £50,000, from April 2027 if it is over £30,000, and from April 2028 if it is over £20,000. Qualifying income is your gross turnover and rent, not profit.",
            "We check whether and when you are in scope, set you up on compatible software, and file each quarterly update and your final declaration, so the new regime costs you as little time as possible.",
        ],
        includes=[
            "Eligibility check and timeline for your business",
            "Set-up on HMRC-recognised software",
            "Digital record-keeping or bookkeeping support",
            "Quarterly updates filed on your behalf",
            "Final declaration at the end of the tax year",
            "Advice on the new points-based late submission penalties",
        ],
        who=["Sole traders", "Landlords", "Freelancers", "Self-employed professionals"],
        faqs=[
            ("Does MTD apply to limited companies?", "Not yet. MTD for Income Tax applies to individuals with self-employment or property income. Limited companies already file VAT returns under MTD if they are VAT-registered."),
            ("Is the threshold based on profit or turnover?", "Turnover. Qualifying income is your total gross income from self-employment and property before expenses."),
            ("Will I still file a tax return?", "You will submit a final declaration after the year end in place of the current return. Other income, such as dividends or savings, is included at that point."),
        ],
        posts=["making-tax-digital-what-it-means-for-your-business", "making-tax-digital-for-income-tax-will-the-30000-threshold-affect-you", "self-assessment-penalties-are-changing-from-april-2027"],
    ),
    dict(
        slug="cis", group="accounting", name="Construction Industry Scheme", new=True,
        h1="Construction Industry Scheme <em>(CIS) accounting</em>",
        meta="CIS accounting for contractors and subcontractors: monthly CIS returns, verification, deduction statements and tax refunds, from J. Dauman & Co in West London.",
        lead="Whether you take on subcontractors or work as one, we handle CIS registration, monthly returns and deduction reclaims so cash is not left with HMRC.",
        intro=[
            "Under the Construction Industry Scheme, contractors deduct tax from payments to subcontractors and pay it to HMRC: 20% for registered subcontractors, 30% for unregistered ones, or nothing for those with gross payment status.",
            "Contractors must verify each subcontractor, file a monthly CIS return by the 19th and issue deduction statements. Subcontractors need to make sure the deductions are credited against their tax, and limited companies can offset them against their PAYE bill.",
        ],
        includes=[
            "CIS registration for contractors and subcontractors",
            "Subcontractor verification with HMRC",
            "Monthly CIS300 returns and deduction statements",
            "Reclaiming CIS deductions through Self Assessment or payroll",
            "Applications for gross payment status",
        ],
        who=["Building contractors", "Subcontractors and trades", "Limited companies in construction"],
        faqs=[
            ("Can I get my CIS deductions back?", "Deductions count towards your tax bill. If more has been deducted than you owe, a sole trader receives a refund through Self Assessment, and a limited company offsets it against PAYE or claims it back."),
            ("What is gross payment status?", "It allows a subcontractor to be paid without deductions. You need to pass HMRC's business, turnover and compliance tests, and we can apply on your behalf."),
        ],
        posts=["navigating-the-construction-industry-scheme-cis", "self-assessment-a-straightforward-guide"],
    ),
    # ---------------- Tax ----------------
    dict(
        slug="p11ds", group="tax", name="P11D",
        h1="P11D forms <em>and benefits in kind</em>",
        meta="P11D and P11D(b) preparation, benefits-in-kind reporting and preparation for mandatory payrolling of benefits from April 2027.",
        lead="We report your company's benefits in kind correctly and on time, and help you move to payrolling benefits before it becomes mandatory in April 2027.",
        intro=[
            "If your company provides staff or directors with benefits such as a company car, private medical insurance or an interest-free loan, these usually need to be reported to HMRC on form P11D. The employer also pays Class 1A National Insurance, reported on form P11D(b).",
            "P11Ds and the P11D(b) are due by 6 July after the end of the tax year, and Class 1A NIC must be paid by 22 July if paid electronically. From April 2027, most benefits will instead be reported and taxed through payroll in real time.",
        ],
        includes=[
            "Review of benefits and expenses provided",
            "Preparation and submission of P11D and P11D(b) forms",
            "Class 1A National Insurance calculation",
            "Company car and van benefit calculations",
            "Registration to payroll benefits ahead of April 2027",
        ],
        who=["Limited companies with directors or staff benefits", "Medical and dental practices", "Growing employers"],
        faqs=[
            ("When are P11Ds due?", "6 July following the end of the tax year, with Class 1A National Insurance payable by 22 July."),
            ("Will P11Ds disappear?", "For most benefits, yes, from April 2027, when payrolling becomes mandatory. Employment-related loans and accommodation are expected to follow later. We will move you across in good time."),
        ],
        posts=["mandatory-payrolling-of-benefits-in-kind-from-april-2027", "p45-vs-p60-paye-forms"],
    ),
    dict(
        slug="capital-gains-tax", group="tax", name="Capital Gains Tax",
        h1="Capital Gains Tax <em>advice and reporting</em>",
        meta="Capital Gains Tax advice for property, shares and business disposals, including 60-day UK property returns and Business Asset Disposal Relief.",
        lead="Selling property, shares or a business? We calculate the gain, apply every relief available and file the return, including the 60-day UK property return where it applies.",
        intro=[
            "Capital Gains Tax is charged on the profit when you sell or give away an asset that has increased in value. For individuals the rates are currently 18% and 24% depending on your income, after the £3,000 annual exempt amount.",
            "If you sell a UK residential property that is not your main home, you must report and pay any tax within 60 days of completion. Business owners selling qualifying shares or a business may be entitled to Business Asset Disposal Relief, which reduces the rate on qualifying gains.",
            "The best results come from planning before the sale, not after. Timing, ownership and reliefs can make a substantial difference.",
        ],
        includes=[
            "Gain calculations including allowable costs and improvements",
            "60-day UK property disposal returns",
            "Private Residence Relief and lettings relief reviews",
            "Business Asset Disposal Relief and Investors' Relief",
            "Planning before a sale, gift or transfer between spouses",
            "Reporting gains through Self Assessment",
        ],
        who=["Landlords selling rental property", "Business owners selling or exiting", "Investors with share portfolios"],
        faqs=[
            ("Do I pay CGT when I sell my home?", "Usually not, if it has been your only or main residence for the whole time you owned it. Partial relief may apply if part of it was let or used for business."),
            ("How long do I have to report a property sale?", "60 days from completion for UK residential property where tax is due. Late reporting attracts penalties and interest."),
        ],
        posts=["understanding-property-income-allowance-for-uk-landlords", "uk-property-prices-on-the-rise-again", "what-can-actually-be-done-to-reduce-tax-before-the-end-of-the-tax-year"],
    ),
    dict(
        slug="corporation-tax", group="tax", name="Corporation Tax",
        h1="Corporation Tax <em>returns and planning</em>",
        meta="Corporation Tax returns (CT600), year-end accounts and tax planning for UK limited companies from J. Dauman & Co, ACCA chartered accountants in West London.",
        lead="We prepare your company's year-end accounts and CT600 return, calculate the tax due and look for every legitimate way to reduce it.",
        intro=[
            "UK companies pay Corporation Tax at 25% on profits over £250,000 and 19% on profits up to £50,000, with marginal relief in between. The return is due 12 months after the end of your accounting period, but the tax is normally payable just 9 months and 1 day after it.",
            "We prepare statutory accounts for Companies House, the CT600 for HMRC and a clear explanation of the numbers. Throughout the year we look at capital allowances, R&D relief, pension contributions, the timing of expenditure and director remuneration to keep your tax bill as low as the law allows.",
        ],
        includes=[
            "Statutory year-end accounts and Companies House filing",
            "CT600 Corporation Tax return",
            "Capital allowances and Annual Investment Allowance claims",
            "Research and development relief claims",
            "Director salary, dividend and pension planning",
            "Associated companies and marginal relief calculations",
        ],
        who=["Limited companies of every size", "Contractors working through their own company", "Startups and growing businesses"],
        faqs=[
            ("When is Corporation Tax due?", "Payment is due 9 months and 1 day after the end of your accounting period; the return is due 12 months after. Large companies pay in quarterly instalments."),
            ("How can I reduce my Corporation Tax?", "Common routes include claiming capital allowances on equipment, employer pension contributions, R&D relief and timing expenditure. We review these with you before your year end, not after."),
        ],
        posts=["reduce-corporation-tax", "limited-company-tax-loopholes", "pros-and-cons-of-ltd-company", "green-tax-incentives-rebates"],
    ),
    dict(
        slug="tax-investigation-insurance", group="tax", name="Tax Investigation Insurance", new=True,
        h1="Tax Investigation <em>Insurance</em>",
        meta="Tax investigation fee protection for businesses and individuals. Cover for accountancy fees if HMRC opens an enquiry into your tax affairs.",
        lead="If HMRC opens an enquiry, defending it takes time. Fee protection means the cost of our work in dealing with HMRC is covered.",
        intro=[
            "HMRC enquiries can be random or targeted, and even when everything is in order, responding to them takes professional time. A full enquiry can run for months.",
            "Our fee protection service covers the cost of our work in handling HMRC enquiries, compliance checks and disputes, within the policy limits, so you are not deterred from defending your position properly. We will confirm exactly what is covered before you join.",
        ],
        includes=[
            "Full and aspect enquiries into Self Assessment and Corporation Tax returns",
            "VAT and PAYE compliance visits and disputes",
            "IR35 and employment status enquiries",
            "Correspondence and meetings with HMRC handled for you",
        ],
        who=["Limited companies", "Sole traders and partnerships", "Landlords", "Contractors working under IR35 rules"],
        faqs=[
            ("Does it pay my tax if HMRC finds I owe more?", "No. Fee protection covers professional fees for handling the enquiry, not additional tax, interest or penalties."),
            ("Do I need to be a client to join?", "Yes. The service is available to clients whose returns we prepare, which is what allows us to defend them effectively."),
        ],
        posts=["tax-compliance-guide", "common-tax-return-mistakes"],
    ),
    # ---------------- Advisory ----------------
    dict(
        slug="company-formation", group="advisory", name="Company Formation",
        h1="Company formation <em>with the right structure from day one</em>",
        meta="Limited company formation in the UK: incorporation, share structure, HMRC registrations and Companies House identity verification, from J. Dauman & Co.",
        lead="We set up your limited company properly: the right share structure, registrations with HMRC and Companies House identity verification, ready to trade.",
        intro=[
            "Forming a company takes hours. Getting the structure right takes judgement. Who owns the shares, what classes of share exist and how directors will be paid all affect the tax you pay for years to come.",
            "We advise on whether a limited company is right for you, incorporate it, complete identity verification for directors and persons with significant control, register for Corporation Tax, PAYE and VAT where needed, and help you open a business bank account.",
        ],
        includes=[
            "Advice on sole trader vs limited company",
            "Incorporation at Companies House",
            "Share structure and articles of association",
            "Companies House identity verification for directors and PSCs",
            "Corporation Tax, PAYE and VAT registrations",
            "Registered office address",
        ],
        who=["New businesses", "Sole traders moving to a limited company", "Contractors and freelancers", "Overseas businesses entering the UK"],
        faqs=[
            ("Should I be a sole trader or a limited company?", "It depends on your profits, how much you take out of the business and your appetite for administration. As profits grow, a company often becomes more tax-efficient. We will model both for you."),
            ("Do directors need to verify their identity?", "Yes. Identity verification at Companies House is now required for new and existing directors and persons with significant control. We can complete it with you as an authorised agent."),
        ],
        posts=["from-sole-trader-to-limited-company", "companies-house-identity-verification-guide-2026", "pros-and-cons-of-ltd-company", "changes-in-uk-company-law"],
    ),
    dict(
        slug="registered-address", group="advisory", name="Registered Address",
        h1="Registered office <em>address service in London</em>",
        meta="Use J. Dauman & Co's Ealing office as your company's registered office address, with official mail from HMRC and Companies House handled promptly.",
        lead="Keep your home address off the public register. Use our Ealing office as your company's registered office and we will handle official post for you.",
        intro=[
            "Every UK company must have a registered office address, and it appears on the public register at Companies House. Since the Economic Crime and Corporate Transparency Act, it must be an appropriate address where post will reach someone at the company.",
            "Using our office keeps your home address private and gives your business a professional London address. Official mail from Companies House and HMRC is received, scanned and sent to you the same working day.",
        ],
        includes=[
            "Registered office address at our Ealing office",
            "Directors' service address",
            "Same-day scanning of official post from Companies House and HMRC",
            "Change of address filings at Companies House",
        ],
        who=["Home-based businesses", "Directors who want privacy", "Overseas-owned UK companies"],
        faqs=[
            ("Can I use the address for trading or customer post?", "The service covers statutory mail from government bodies. If you need a full trading address, ask us and we will discuss options."),
        ],
        posts=["changes-in-uk-company-law", "companies-house-identity-verification-guide-2026"],
    ),
    dict(
        slug="eu-expansion", group="advisory", name="EU Expansion", external_path="/eu-expansion/",
        h1="", meta="", lead="", intro=[], includes=[], who=[], faqs=[], posts=[],
    ),
]
