"""Case-study content for the eight project pages.

Text is kept to what has been verified against the project notes.
Each case has: facts, problem, users, context, constraints, solution,
decisions as (title, rationale, tradeoff), optional screens, metrics,
an optional note, and learnings. There is no roadmap section.
"""

CASES = [
    {
        "slug": "spendops",
        "title": "SpendOps",
        "kicker": "AI build · Flagship",
        "lede": "An AI assistant helping startups understand and optimise SaaS spending. The product has no AI inside it. The user's own Claude runs it.",
        "facts": [
            ("Role", "Product, scope and delivery, solo"),
            ("Status", "MVP deployed in 24 hours"),
            ("Stack", "v0, Vercel, Neon Postgres, GitHub, MCP, Claude"),
        ],
        "problem": "Growing startups accumulate SaaS tools (Slack, Figma, Linear, Vercel, HubSpot, PostHog and more) and lose visibility into usage, spend and ownership. The usual answer is another dashboard that someone has to remember to open. Forgotten renewals are quiet, recurring costs.",
        "users": [
            "Startup founders, who want to know what they pay for, when it renews and who owns it.",
            "Operations teams, who keep the tools in use and the stack under control.",
            "Finance teams, who need renewals and spend visible before they become a problem.",
        ],
        "context": "Most spend tools ask a small team to adopt yet another interface, and that is where adoption stalls. If people already work through an AI assistant, the product may not need its own interface at all.",
        "constraints": [
            "Solo build, with 24 hours from start to deployed MVP.",
            "USD only in v1, with no login. Roles are display-only.",
            "Built on v0 with Vercel and Neon Postgres. The v0 credits ran out mid-build, so the code moved to GitHub.",
        ],
        "solution": "A web app that stores each startup's subscriptions, plus four actions an assistant can call over MCP: create a subscription, list subscriptions, update one, and get upcoming renewals. The assistant is the interface. SpendOps holds the data and the rules.",
        "decisions": [
            ("No AI inside the app.",
             "Users already work through an AI assistant, so a second chatbot would add a second interface to learn. SpendOps is the system of record, and the user's own Claude connects over MCP.",
             "The product only works well through an MCP-capable assistant, and its quality depends on how clearly the tools are defined."),
            ("Build software an assistant can operate.",
             "The product's job is clean, structured data and clearly defined actions. The tool definitions matter as much as the screens.",
             "There is less to look at, so the write-up and the walkthrough have to do more of the explaining."),
            ("Cut hard to finish in 24 hours.",
             "USD only. No login in v1, and roles are display-only. Flat invoice fields. Two statuses, Active or Cancelled. \"Department\" became \"Team\".",
             "It isn't ready for several customers or teams with different permissions."),
            ("Prove the loop before access control.",
             "v1 had one job: show an assistant reading and writing spend data end to end.",
             "Security and integrations are a known gap, and they come next."),
        ],
        "screens": '''<p>There is no dashboard to show, because the assistant is the interface. This is how a typical question flows through the system.</p>
<ul class="seq">
  <li><b>You</b><span>What renews in the next 30 days, and who owns it?</span></li>
  <li><b>Claude</b><span>Calls get_upcoming_renewals on SpendOps over MCP.</span></li>
  <li><b>SpendOps</b><span>Returns each subscription due, with its cost, renewal date and owner.</span></li>
  <li><b>Claude</b><span>Summarises what's due, and flags anything nobody owns.</span></li>
</ul>
<p class="cs-note">An illustrative example of the interaction, not a screenshot.</p>''',
        "metrics": [
            ('<span data-count="24" data-suffix=" hrs">24 hrs</span>', "from build start to deployed MVP"),
            ('<span data-count="4">4</span>', "actions the assistant can call over MCP"),
            ("1", "end-to-end loop proven: an assistant reads and writes real spend data"),
        ],
        "note": "This is a proof of concept, not a product with users. I haven't claimed any usage numbers.",
        "learnings": [
            "When the assistant is the interface, the quality of the tool definitions matters as much as the screens.",
            "Cutting scope was the main product decision. Each cut was a choice about what v1 needed to prove.",
            "Be honest about status. A proof of concept is not a product with users.",
        ],
    },
    {
        "slug": "hiresync",
        "title": "HireSync",
        "kicker": "AI workflow tool · Concept",
        "lede": "AI that handles the recruiting busywork so people can make the hiring decisions.",
        "facts": [
            ("Status", "Product concept"),
            ("Focus", "AI agents, workflow automation, LLM assistance"),
            ("Domain", "Recruiting"),
        ],
        "problem": "Recruiting is full of repetitive work: screening candidates, organising information, preparing for interviews, and coordinating the process.",
        "users": ["Recruiters, and the hiring teams they work with."],
        "context": "Time spent on repeatable steps is time taken from judgement and relationships. In hiring, the stakes for candidates are high, so a mistake is expensive.",
        "constraints": [
            "People make the decisions about candidates, so AI can assist but can't be the one deciding.",
            "Concept stage. There is no build yet, so there is no outcome to claim.",
        ],
        "solution": "A concept for an AI-assisted hiring workflow, using LLM assistance and agent-style automation across screening, organising candidate information, interview preparation and coordination.",
        "decisions": [
            ("Assist, don't replace.",
             "AI takes on organising information and preparation. People make the decisions about candidates.",
             "The product saves less time than full automation would, on purpose."),
            ("Start from the recruiter's workflow.",
             "The concept follows the steps a recruiter actually goes through, and places AI where it removes repetition.",
             "It fits real steps, but it needs checking with recruiters before any build."),
            ("Decide where AI should stop before choosing a model.",
             "The boundary between assistance and replacement matters more than which model sits underneath.",
             "Model choice comes later, after the boundary is agreed."),
        ],
        "screens": "<p>No screens yet. The artefacts so far are the workflow map and the decision about where AI should and shouldn't act.</p>",
        "metrics": [
            ("Concept", "stage. No outcome claimed."),
        ],
        "note": None,
        "learnings": [
            "In high-stakes workflows, the central product decision is how much to automate.",
        ],
    },
    {
        "slug": "resume-modifier",
        "title": "Resume Modifier",
        "kicker": "AI workflow tool · Built",
        "lede": "An AI tool that tailors a resume to a job description without inventing experience.",
        "facts": [
            ("Status", "Built"),
            ("Built with", "LLMs, prompt engineering, structured workflows"),
            ("Focus", "Trust and user control"),
        ],
        "problem": "Every job application deserves a tailored resume. Most people send one generic resume, or spend hours customising each one by hand. Manual tailoring doesn't scale across many applications.",
        "users": ["Job seekers applying to several roles."],
        "context": "A generic resume loses to a targeted one. Most AI tools fix that with keywords and claims the candidate can't back up, which creates a different problem.",
        "constraints": [
            "It can only use experience the person actually has.",
            "The person decides what goes on the page.",
        ],
        "solution": "A structured workflow that reads a job description, finds the relevant experience already in the resume, and reframes it: changing emphasis, order and wording, without inventing anything.",
        "decisions": [
            ("Reframe, never fabricate.",
             "The tool changes emphasis, order and wording. It only works with experience the person has.",
             "It can't rescue a weak match. That limit is the right one."),
            ("Keep the user in control.",
             "The AI proposes. The person decides what goes on the resume.",
             "More steps for the user, and less of a one-click result."),
            ("Build the constraints into the workflow.",
             "The honesty rules live in the workflow, not in a hope that the model behaves.",
             "A narrower tool than a general resume writer."),
        ],
        "screens": '''<p>An example of the principle, not a real resume.</p>
<div class="example">
  <div class="example-row"><b>Original</b><span>Built reports for campaign teams.</span></div>
  <div class="example-row"><b>Job asks for</b><span>Stakeholder reporting, data accuracy, process automation.</span></div>
  <div class="example-row"><b>Reframed</b><span>Automated campaign reporting for stakeholders, cutting each report from about an hour to under 30 seconds.</span></div>
</div>
<p class="cs-note">Illustrative. Every claim in the reframed line has to come from experience the person actually has.</p>''',
        "metrics": [
            ("Built", "working tool. Usage and application results not yet measured."),
        ],
        "note": None,
        "learnings": [
            "Trust is the product. People only rely on AI-written content about themselves if it stays truthful and they stay in control.",
            "Human and AI collaboration is a design decision, not a feature.",
        ],
    },
    {
        "slug": "meeting-summarizer",
        "title": "Meeting Summarizer",
        "kicker": "AI workflow tool · Built",
        "lede": "Meetings in, decisions and action items out.",
        "facts": [
            ("Status", "Built"),
            ("Built with", "LLM summarisation, information extraction, workflow automation"),
            ("Focus", "Information loss in knowledge work"),
        ],
        "problem": "Teams spend a lot of time in meetings, but the decisions and action items often get lost. A decision nobody recorded gets re-argued. An action nobody captured doesn't get done.",
        "users": [
            "Teams that meet regularly.",
            "The people who depend on what was decided but weren't in the room.",
        ],
        "context": "A summary tells you what was discussed. People need to know what was decided, who owns what, and what happens next.",
        "constraints": [
            "The output has to be easy to check, so people can trust the list of decisions.",
            "It has to stay short enough to read in a minute.",
        ],
        "solution": "A workflow that turns a meeting conversation into a summary, key decisions, action items and follow-ups, in one consistent structure.",
        "decisions": [
            ("Structured output over one paragraph.",
             "Decisions, actions and follow-ups get their own sections. They're easier to use and easier to check.",
             "Some of the flow of the meeting doesn't survive."),
            ("Extraction over compression.",
             "The aim is to keep what matters, not to make the transcript shorter.",
             "Some items get kept that a person would have skipped."),
        ],
        "screens": None,
        "metrics": [
            ("Built", "working workflow. Time saved not yet measured."),
        ],
        "note": None,
        "learnings": [
            "The useful question isn't \"can an LLM summarise this?\" It's \"what would someone who missed the meeting need to know?\"",
        ],
    },
    {
        "slug": "reporting-module",
        "title": "Reporting Module",
        "kicker": "AtomicAds · Flagship",
        "lede": "I turned a one-hour manual reporting routine into a 30-second workflow.",
        "facts": [
            ("Company", "AtomicAds, an AI-enabled campaign management platform"),
            ("My role", "Product Analyst, from the bottleneck through to iteration"),
            ("Outcome", "About 1 hour → under 30 seconds, 500+ reports a month"),
        ],
        "problem": "Reports for campaign teams were almost entirely manual. One report took about an hour: collecting data from several sources, formatting it by hand, validating the numbers, and preparing it for stakeholders.",
        "users": [
            "Campaign managers, who needed to understand performance.",
            "Operations teams, who spent the time producing reports.",
            "Business stakeholders, who used the finished reports.",
        ],
        "context": "An hour per report, repeated across teams and campaigns, is skilled time spent assembling data instead of acting on it. It also slowed decisions, because people waited on reports.",
        "constraints": [
            "The three groups needed different things from one report, so it had to become a single standard.",
            "The numbers had to be validated before stakeholders saw them.",
        ],
        "solution": "A reporting module that automates the workflow end to end, with a standard format, so reports no longer depend on whoever knew how to build one by hand.",
        "decisions": [
            ("Automate the workflow, not one step.",
             "The effort was spread across collecting, formatting and validating. Automating one step would have left the rest manual.",
             "A bigger build up front."),
            ("Standardise the report.",
             "A standard format removes the dependency on one person's know-how and keeps results consistent.",
             "Some per-person flexibility is gone."),
            ("Start from the workflow, not the feature request.",
             "I broke the process into four manual steps (collect, format, validate, prepare) and treated each as a candidate for automation.",
             "It takes time with the people doing the job, which is slower than writing a spec."),
        ],
        "screens": '''<p>The workflow, before and after. The change was in the steps, not in the report itself.</p>
<div class="flowp-row"><span class="flowp-label">Before</span><span class="pchip">Collect</span><span class="arrowp">→</span><span class="pchip">Format</span><span class="arrowp">→</span><span class="pchip">Validate</span><span class="arrowp">→</span><span class="pchip">Prepare</span></div>
<div class="flowp-row"><span class="flowp-label">After</span><span class="pchip-on">Generate report</span></div>''',
        "metrics": [
            ("1 hr → 30 sec", "per report"),
            ('<span data-count="500" data-suffix="+">500+</span>', "reports a month"),
            ("~500 hrs", "a month of manual work at the old pace. An estimate from the original manual time."),
        ],
        "note": None,
        "learnings": [
            "A bottleneck in daily operations is often a product opportunity in disguise.",
            "Defining the problem as a whole workflow kept the solution aimed at the full hour, not one part of it.",
        ],
    },
    {
        "slug": "campaign-taxonomy",
        "title": "Campaign Taxonomy MVP",
        "kicker": "AtomicAds · Product work",
        "lede": "Weeks of manual naming checks became a validation that runs in minutes.",
        "facts": [
            ("Company", "AtomicAds"),
            ("My role", "Validation logic and requirements, worked with the technical team"),
            ("Outcome", "1,000+ names validated, weeks → minutes"),
        ],
        "problem": "Campaign names and categories were inconsistent. Checking them by hand was slow with large volumes, and the results varied from person to person.",
        "users": [
            "The teams who name and manage campaigns.",
            "Anyone analysing performance across campaigns.",
        ],
        "context": "Campaign names carry the structure that analysis depends on. When naming is inconsistent, data is harder to group, compare and trust, so a naming problem quietly becomes a reporting problem.",
        "constraints": [
            "The team had to agree on the rules before anything could be checked.",
            "The first version had to prove itself on real volume.",
        ],
        "solution": "A taxonomy validation tool that checks campaign names against the defined rules and flags the ones that don't conform.",
        "decisions": [
            ("Encode the rules in the product.",
             "The system applies the same rules every time, instead of relying on people to remember the convention.",
             "Rules need an owner when they change."),
            ("MVP first.",
             "I scoped a first version that proved the validation on real volume before anything larger.",
             "No checks at the point of creation yet."),
        ],
        "screens": None,
        "metrics": [
            ('<span data-count="1000" data-suffix="+">1,000+</span>', "campaign names validated"),
            ("Weeks → minutes", "for a naming check"),
        ],
        "note": None,
        "learnings": [
            "Data quality is a product problem.",
            "The hard part was agreeing on the rules, more than building the check.",
        ],
    },
    {
        "slug": "campaign-status",
        "title": "Campaign Status Overview",
        "kicker": "AtomicAds · Product work",
        "lede": "One status view took managers' daily check from 45–60 minutes to about 15.",
        "facts": [
            ("Company", "AtomicAds"),
            ("My role", "Product Analyst"),
            ("Outcome", "Manager daily check, 45–60 → about 15 minutes"),
        ],
        "problem": "Managers needed to know the health and status of their campaigns. Getting that picture meant checking several places by hand.",
        "users": ["Campaign managers, who needed fast, reliable visibility into where each campaign stood."],
        "context": "The daily check took 45–60 minutes. That is time spent gathering information instead of acting on it, and manual rounds are easy to do unevenly.",
        "constraints": [
            "It had to fit the manager's daily routine: what they need to know, and where they go to find it.",
        ],
        "solution": "A centralised campaign status overview that shows campaign health and status in one view.",
        "decisions": [
            ("Bring the information to one place.",
             "The alternative was making each separate place easier to use. A single overview removes the rounds entirely.",
             "One more view to maintain."),
        ],
        "screens": '''<p>Manager effort per day, before and after.</p>
<div class="compare" role="img" aria-label="Daily status check: 45 to 60 minutes before, about 15 minutes after">
  <div class="bar-row"><span>Before</span><div class="bar"><span class="fill before" style="--w:100%"></span></div><span class="bar-value">45–60 min</span></div>
  <div class="bar-row"><span>After</span><div class="bar"><span class="fill after" style="--w:26%"></span></div><span class="bar-value">~15 min</span></div>
</div>''',
        "metrics": [
            ("45–60 → ~15", "minutes a day, per manager check"),
        ],
        "note": None,
        "learnings": [
            "Visibility tools earn their value by removing a routine. The useful measure was time saved on the daily check, not features added.",
        ],
    },
    {
        "slug": "pacing-margin",
        "title": "Pacing &amp; Margin Module",
        "kicker": "AtomicAds · Product work",
        "lede": "Near real-time visibility into campaign pacing, spend and margin against targets.",
        "facts": [
            ("Company", "AtomicAds"),
            ("My role", "Requirements, business logic and workflows, with engineering"),
            ("Outcome", "Near real-time visibility into pacing, spend and margin"),
        ],
        "problem": "Campaign performance has to be monitored against targets. Teams needed visibility into how campaigns were pacing, how much was being spent, and what margins looked like.",
        "users": ["The teams responsible for monitoring campaign performance against targets."],
        "context": "Pacing and margin are where operational and commercial outcomes meet. A campaign behind pace or eroding margin is much cheaper to correct early than late.",
        "constraints": [
            "The numbers had to mean the same thing to everyone, so the definitions came first.",
        ],
        "solution": "Product capabilities that give near real-time visibility into campaign pacing, spend and margin against targets.",
        "decisions": [
            ("Understand the logic before the screens.",
             "Pacing and margin only help if the numbers mean the same thing to everyone. Most of my effort went into the business logic.",
             "It's slower to show something visible."),
            ("Near real-time over periodic reporting.",
             "The value is in catching drift while there is still time to act on it.",
             "The data has to stay fresh, which is harder to keep right."),
        ],
        "screens": None,
        "metrics": [
            ("Near real-time", "visibility into pacing, spend and margin"),
        ],
        "note": "I haven't measured a before-and-after number for this, so I'm not claiming one.",
        "learnings": [
            "In B2B SaaS, much of the product work is getting the business logic right. A data-driven product is only as good as the shared definitions underneath it.",
        ],
    },
]


# Illustrative only. The tool names are the real SpendOps MCP actions; the
# argument shapes and every row below are simplified sample data, not real
# customer records.
SPENDOPS_DEMO = [
    {
        "label": "Renewals in 30 days",
        "tool": "get_upcoming_renewals",
        "args": '{ "window_days": 30 }',
        "answer": "Two renewals fall inside 30 days. One has no owner, so it is the one to fix first.",
        "rows": [
            ("Design tool", "Renews in 12 days", "Owner: Marketing"),
            ("Analytics tool", "Renews in 27 days", "No owner"),
        ],
    },
    {
        "label": "List a team's subscriptions",
        "tool": "list_subscriptions",
        "args": '{ "team": "Engineering" }',
        "answer": "Four active subscriptions for Engineering. Two have no named owner.",
        "rows": [
            ("Project tracker", "Active", "Owner: Priya"),
            ("Code hosting", "Active", "No owner"),
            ("Error monitoring", "Active", "Owner: Sam"),
            ("Feature flags", "Active", "No owner"),
        ],
    },
    {
        "label": "Assign an owner",
        "tool": "update_subscription",
        "args": '{ "name": "Feature flags", "owner": "Sam" }',
        "answer": "Owner set. The subscription now shows up under Sam in the team view.",
        "rows": [
            ("Feature flags", "Updated", "Owner: Sam"),
        ],
    },
    {
        "label": "Add a new subscription",
        "tool": "create_subscription",
        "args": '{ "name": "Survey tool", "team": "Product", "renews": "2027-03-01" }',
        "answer": "Subscription added with its renewal date, so it appears in the next renewal check.",
        "rows": [
            ("Survey tool", "Created", "Renews 1 Mar 2027"),
        ],
    },
]
