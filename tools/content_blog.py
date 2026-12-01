"""Blog: new topical categories (audit item 4) and post inventory.

Posts keep their existing root-level URLs (/<slug>/). Posts with `merge` are consolidated
into the target article (audit item 3); their old URL gets a 301 to the target.
Article bodies are migrated from WordPress. Until a body is in place the post page shows
a summary and is marked noindex.
"""

CATEGORIES = [
    ("vat", "VAT"),
    ("self-assessment", "Self Assessment"),
    ("limited-companies", "Limited companies"),
    ("making-tax-digital", "Making Tax Digital"),
    ("payroll", "Payroll & employment"),
    ("companies-house", "Companies House"),
    ("property", "Property"),
    ("international", "International"),
    ("business", "Running a business"),
]

# Old WordPress category URLs -> new
OLD_CATEGORY_REDIRECTS = {
    "/category/uncategorized/": "/blog/",
    "/category/home/": "/blog/",
    "/category/news/": "/blog/",
    "/category/blog/": "/blog/",
    "/category/blog/blog-blog/": "/blog/",
    "/category/services/self-assessment/": "/blog/category/self-assessment/",
}

# slug, title, category, lastmod, summary, merge-into (or None), review flag
POSTS = [
    # VAT
    ("how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026", "How to register for VAT in the UK: a step-by-step guide for 2026", "vat", "2026-08",
     "When you must register, when it pays to register voluntarily, and how to complete the HMRC application step by step.", None),
    ("register-for-vat-uk", "Register for VAT in the UK", "vat", "2025-01", "", "how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026"),
    ("when-to-register-for-vat", "When to register for VAT", "vat", "2025-01", "", "how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026"),
    ("am-i-eligible-for-vat-registration", "Am I eligible for VAT registration?", "vat", "2023-09", "", "how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026"),
    ("explaining-vat-for-startups-a-beginners-guide", "Explaining VAT for startups: a beginner's guide", "vat", "2024-03",
     "How VAT works for a new business, the schemes available and the mistakes founders most often make.", None),
    ("one-stop-shop-vat", "The EU One Stop Shop (OSS) for VAT", "vat", "2024-12",
     "How the One Stop Shop lets you account for VAT on sales to EU consumers through a single registration.", None),
    ("eu-vat-rates", "EU VAT rates by country", "vat", "2024-09",
     "Standard and reduced VAT rates across EU member states, and what they mean for UK businesses selling into Europe.", None),
    ("eu-reverse-charge-vat", "The EU reverse charge for VAT", "vat", "2024-07",
     "When the customer accounts for VAT instead of the supplier, and how to invoice cross-border B2B services correctly.", None),
    ("b2c-vat-eu-rules-for-ecommerce", "B2C VAT rules in the EU for e-commerce", "vat", "2024-07",
     "Distance selling thresholds, OSS and IOSS: what UK online sellers need to know about selling to EU consumers.", None),
    ("import-vat-eu-to-uk", "Import VAT on goods from the EU to the UK", "vat", "2024-05",
     "How import VAT works after Brexit, postponed VAT accounting and how to recover what you pay.", None),
    # Self Assessment
    ("self-assessment-a-straightforward-guide", "Self Assessment: a straightforward guide", "self-assessment", "2026-01",
     "Who needs to file, what to include, the key deadlines and how to avoid penalties.", None),
    ("self-assessment-penalties-are-changing-from-april-2027", "Self Assessment penalties are changing from April 2027", "self-assessment", "2026-07",
     "The new points-based regime for late submissions and the revised late-payment penalties explained.", None),
    ("payments-on-account-explained", "Payments on account explained", "self-assessment", "2026-02",
     "Why HMRC asks for tax in advance, how the amounts are calculated and when you can reduce them.", None),
    ("how-to-check-if-hmrc-has-received-your-tax-payment", "How to check if HMRC has received your tax payment", "self-assessment", "2026-02",
     "Where to see your payments in your HMRC online account and what to do if one is missing.", None),
    ("common-tax-return-mistakes", "Common tax return mistakes and how to avoid them", "self-assessment", "2025-01",
     "The errors we see most often on Self Assessment returns, from missed income to wrongly claimed expenses.", None),
    ("top-tax-filing-mistakes-to-avoid", "Top tax filing mistakes to avoid", "self-assessment", "2024-04", "", "common-tax-return-mistakes"),
    ("tax-compliance-guide", "A practical guide to tax compliance", "self-assessment", "2025-09",
     "Your obligations to HMRC as an individual or business owner, and how to stay on the right side of them.", None),
    # Limited companies
    ("from-sole-trader-to-limited-company", "From sole trader to limited company", "limited-companies", "2026-07",
     "When incorporating makes sense, what it costs, and how to move your business across.", None),
    ("what-can-actually-be-done-to-reduce-tax-before-the-end-of-the-tax-year", "What can actually be done to reduce tax before the end of the tax year?", "limited-companies", "2026-02",
     "Practical, legitimate steps for individuals and company owners to take before 5 April.", None),
    ("reduce-corporation-tax", "How to reduce Corporation Tax", "limited-companies", "2025-01",
     "Capital allowances, pension contributions, R&D relief and other legitimate ways to reduce your company's tax bill.", None),
    ("limited-company-tax-loopholes", "Limited company tax 'loopholes': what is really allowed", "limited-companies", "2025-02",
     "The reliefs and allowances company owners often overlook, and the schemes to avoid.", None),
    ("pros-and-cons-of-ltd-company", "Pros and cons of a limited company", "limited-companies", "2025-02",
     "Tax, liability, administration and credibility: weighing up whether a limited company is right for you.", None),
    ("green-tax-incentives-rebates", "Green tax incentives and rebates for businesses", "limited-companies", "2024-11",
     "Capital allowances and other reliefs for electric vehicles, charging points and energy-saving investment.", None),
    # MTD
    ("making-tax-digital-what-it-means-for-your-business", "Making Tax Digital: what it means for your business", "making-tax-digital", "2026-07",
     "Who is affected, the timetable, the software you need and how quarterly updates work.", None),
    ("making-tax-digital-explained", "Making Tax Digital explained", "making-tax-digital", "2024-11", "", "making-tax-digital-what-it-means-for-your-business"),
    ("making-tax-digital-for-income-tax-will-the-30000-threshold-affect-you", "Making Tax Digital for Income Tax: will the £30,000 threshold affect you?", "making-tax-digital", "2026-07",
     "How qualifying income is measured and what to do if you will be brought into MTD from April 2027.", None),
    # Payroll
    ("mandatory-payrolling-of-benefits-in-kind-from-april-2027", "Mandatory payrolling of benefits in kind from April 2027", "payroll", "2026-07",
     "What changes for employers, which benefits are affected and how to prepare now.", None),
    ("p45-vs-p60-paye-forms", "P45 vs P60: PAYE forms explained", "payroll", "2025-08",
     "What each form is for, when employees receive them and what to do with them.", None),
    ("best-payroll-software", "The best payroll software for small businesses", "payroll", "2025-08",
     "A comparison of popular payroll packages and what to look for when choosing one.", None),
    ("the-off-payroll-working-rules", "The off-payroll working rules (IR35)", "payroll", "2024-04",
     "How the rules work, who decides employment status and what it means for contractors and their clients.", None),
    ("navigating-the-construction-industry-scheme-cis", "Navigating the Construction Industry Scheme (CIS)", "payroll", "2024-03",
     "Registration, deductions, monthly returns and reclaiming tax under CIS.", None),
    # Companies House
    ("companies-house-identity-verification-guide-2026", "Companies House identity verification: a guide for 2026", "companies-house", "2026-07",
     "Who must verify, the deadlines and how to complete verification directly or through an authorised agent.", None),
    ("mandatory-identity-verification-at-companies-house", "Mandatory identity verification at Companies House", "companies-house", "2025-09", "", "companies-house-identity-verification-guide-2026"),
    ("hmrc-joint-filing-service-cato-has-closed", "HMRC's joint filing service (CATO) has closed", "companies-house", "2026-07",
     "What the closure means for small companies filing accounts and returns, and the alternatives.", None),
    ("changes-in-uk-company-law", "Changes in UK company law", "companies-house", "2024-04",
     "The Economic Crime and Corporate Transparency Act and what it changes for directors and small companies.", None),
    # International
    ("best-country-to-start-business-europe", "The best country to start a business in Europe", "international", "2026-07",
     "Tax, cost, language and market access compared for UK businesses looking at an EU base.", None),
    ("company-registration-in-poland", "Company registration in Poland", "international", "2024-05",
     "Legal forms, timelines and costs for setting up a Polish company, from our teams in Warsaw and Kraków.", None),
    ("company-registration-spain", "Company registration in Spain", "international", "2024-11",
     "An overview of setting up a company in Spain for UK business owners.", None),
    ("corporation-tax-rates-europe", "Corporation tax rates in Europe", "international", "2024-07",
     "Headline corporate tax rates across Europe compared with the UK.", None),
    ("eu-uk-trade-deal", "The EU–UK trade deal explained", "international", "2024-07",
     "What the Trade and Cooperation Agreement covers, rules of origin and the practical impact on UK exporters.", None),
    ("branch-vs-subsidiary", "Branch vs subsidiary: how to expand abroad", "international", "2024-06",
     "The legal, tax and practical differences between opening a branch and forming a subsidiary.", None),
    # Property
    ("uk-property-prices-on-the-rise-again", "UK property prices on the rise again", "property", "2026-02",
     "What rising prices mean for landlords' tax, from Capital Gains Tax on sales to incorporation decisions.", None),
    ("understanding-property-income-allowance-for-uk-landlords", "Understanding the property income allowance for UK landlords", "property", "2024-03",
     "How the £1,000 property allowance works and when it is better to claim actual expenses instead.", None),
    # Business / other
    ("budget-2026-key-signals", "Budget 2026: key signals for businesses", "business", "2025-11",
     "The announcements that matter most for small businesses, landlords and the self-employed.", None),
    ("how-when-to-outsource-your-bookkeeping", "How and when to outsource your bookkeeping", "business", "2025-10",
     "Signs it is time to hand over the books, and what a good bookkeeping service should include.", None),
    ("best-payment-gateways-uk", "The best payment gateways in the UK", "business", "2025-01",
     "Fees, features and accounting integrations compared for UK online businesses.", None),
    ("bookkeeping-and-accounting-courses", "Bookkeeping and accounting courses", "business", "2024-09",
     "Courses and qualifications for business owners who want to understand their own numbers.", None),
    ("the-best-accountancy-finance-recruitment-agencies-in-london", "The best accountancy and finance recruitment agencies in London", "business", "2024-06",
     "Recruitment agencies specialising in finance and accountancy roles in London.", None),
]

# Articles shown in each mega menu, chosen for that section (audit item 12)
MENU_POSTS = {
    "services": ["how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026", "payments-on-account-explained", "self-assessment-a-straightforward-guide", "reduce-corporation-tax"],
    "sectors": ["the-off-payroll-working-rules", "limited-company-tax-loopholes", "understanding-property-income-allowance-for-uk-landlords", "b2c-vat-eu-rules-for-ecommerce"],
    "locations": ["making-tax-digital-for-income-tax-will-the-30000-threshold-affect-you", "self-assessment-penalties-are-changing-from-april-2027", "common-tax-return-mistakes", "budget-2026-key-signals"],
}

# Home page Knowledge Bank
HOME_POSTS = [
    "how-to-register-for-vat-in-the-uk-a-step-by-step-guide-for-2026",
    "from-sole-trader-to-limited-company",
    "making-tax-digital-what-it-means-for-your-business",
    "making-tax-digital-for-income-tax-will-the-30000-threshold-affect-you",
    "mandatory-payrolling-of-benefits-in-kind-from-april-2027",
    "self-assessment-penalties-are-changing-from-april-2027",
]
