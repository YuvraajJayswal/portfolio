"""Home page content."""

# Tabs in the hero console. Each one shows the problem, the product decision
# and the verified outcome.
HERO_TABS = [
    {
        "id": "spendops",
        "tab": "SpendOps",
        "status": "Flagship · Built and deployed",
        "ambiguity": "SaaS tools pile up, and renewals, usage and owners get lost.",
        "decision": "Build software an assistant can operate, not another dashboard.",
        "outcome": "A working MVP deployed in 24 hours.",
        "href": "projects/spendops.html",
    },
    {
        "id": "reporting",
        "tab": "Reporting",
        "status": "AtomicAds · Shipped",
        "ambiguity": "Each report took about an hour: collect, format, validate, prepare.",
        "decision": "Automate the whole workflow, with one standard format.",
        "outcome": "Under 30 seconds per report, across 500+ reports a month.",
        "href": "projects/reporting-module.html",
    },
    {
        "id": "naming",
        "tab": "Naming",
        "status": "AtomicAds · Shipped",
        "ambiguity": "Inconsistent campaign names made data hard to group and trust, and checking them by hand took weeks.",
        "decision": "Encode the naming rules in the product and apply them the same way every time.",
        "outcome": "1,000+ names validated, weeks reduced to minutes.",
        "href": "projects/campaign-taxonomy.html",
    },
]

# (target number, suffix, label, source)
IMPACT = [
    (500, "+", "reports a month, down from about an hour each", "AtomicAds · Reporting Module"),
    (1000, "+", "campaign names validated, weeks reduced to minutes", "AtomicAds · Taxonomy MVP"),
    (30, " sec", "to generate a report, from about an hour", "AtomicAds · Reporting Module"),
    (24, " hrs", "from idea to a deployed SpendOps MVP", "SpendOps"),
]

# The six-stage loop. Examples come only from verified project work.
STAGES = [
    {
        "title": "Problem discovery",
        "question": "Where does the time actually go?",
        "approach": "I start with the people doing the work and the workflow they follow today, before I think about features. Requests usually describe a symptom.",
        "artifact": "Current-state workflow map",
        "example": "Reporting took about an hour. Broken into collect, format, validate and prepare, it became four candidates for automation, not one request.",
    },
    {
        "title": "Research",
        "question": "What does the workflow depend on?",
        "approach": "I map the data behind each step and the workarounds people already use. A workaround shows what a tool has to do better.",
        "artifact": "Data and workflow map",
        "example": "For the status overview, managers checked several places by hand every morning. I mapped where each piece of information lived before designing one view.",
    },
    {
        "title": "Prioritisation",
        "question": "What is the smallest version that removes the most friction?",
        "approach": "I separate what has to work from what can wait, and I say what I'm not building. Each cut is a decision I can defend.",
        "artifact": "Scoped V1 and a list of non-goals",
        "example": "The Taxonomy MVP proved validation on real volume before anything larger was considered.",
    },
    {
        "title": "Prototype",
        "question": "Can we test the core loop before building the full product?",
        "approach": "I build the smallest version that runs on real inputs. A working version surfaces the problems a spec misses.",
        "artifact": "Working MVP",
        "example": "SpendOps was built as a working MVP in 24 hours, so the loop could be tested end to end: an assistant reads and writes real spend data.",
    },
    {
        "title": "Execution",
        "question": "Are the rules, edge cases and definitions clear enough to build?",
        "approach": "Most of the risk sits in the definitions. I work out the business logic and what each number means before any screens are designed.",
        "artifact": "Requirements and business logic",
        "example": "For pacing and margin, most of the effort went into making sure everyone meant the same thing by each number, before any screen was drawn.",
    },
    {
        "title": "Measurement",
        "question": "Did the outcome actually change?",
        "approach": "Shipping starts the validation. I measure the outcome the product was meant to change, not the number of features added.",
        "artifact": "Outcome measure and follow-up",
        "example": "The Campaign Status Overview was judged by time saved on the daily check: from 45–60 minutes to about 15.",
    },
]

# Short versions of the two experience stories shown on the home page.
EXPERIENCE_TEASER = [
    {
        "cat": "AtomicAds · Product Analyst",
        "title": "Turning manual operations into tools",
        "body": "Campaign teams were spending hours on reports, naming checks and daily status rounds. I took those workflows from spotting the bottleneck through to iteration.",
        "impact": "Report time from about an hour to under 30 seconds, at 500+ reports a month.",
    },
    {
        "cat": "Associate Product Manager · B2B talent platform",
        "title": "Product decisions on data-heavy surfaces",
        "body": "Dashboards built on very large professional datasets have to stay fast and readable. I worked through the trade-offs and wrote the recommendation for the team.",
        "impact": "A decision the team can build on, with the reasoning written down.",
    },
]
