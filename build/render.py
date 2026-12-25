"""Renders every page as HTML. Content lives in content/; markup and structure live here."""
from content import site as S
from content import home as H
from content import experience as X
from content import about as A
from content import cases as C

CSS_FILES = ["tokens.css", "base.css", "components.css", "pages.css"]

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
)


def head(title, desc, path, R, extra=""):
    canon = S.SITE + path
    css = "".join(f'<link rel="stylesheet" href="{R}assets/css/{f}">\n' for f in CSS_FILES)
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{title}</title>\n"
        f'<meta name="description" content="{desc}">\n'
        f'<link rel="canonical" href="{canon}">\n'
        '<meta name="theme-color" content="#0a0a0b">\n'
        '<meta name="author" content="Yash Jaiswal">\n'
        '<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="{S.NAME}">\n'
        f'<meta property="og:title" content="{title}">\n'
        f'<meta property="og:description" content="{desc}">\n'
        f'<meta property="og:url" content="{canon}">\n'
        '<meta name="twitter:card" content="summary">\n'
        '<meta name="view-transition" content="same-origin">\n'
        f"{FONTS}\n{css}{extra}\n</head>\n"
    )


def header(R, active):
    links = "".join(
        f'<a href="{R}{href}"' + (' aria-current="page"' if key == active else "") + f">{label}</a>"
        for href, label, key in S.NAV
    )
    return (
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-header"><div class="header-inner">\n'
        f'  <a class="brand" href="{R}index.html">{S.NAME}</a>\n'
        '  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>\n'
        f'  <nav class="site-nav" id="site-nav" aria-label="Primary">{links}</nav>\n'
        "</div></header>\n"
    )


def footer(R):
    links = "".join(f'<li><a href="{R}{href}">{label}</a></li>' for href, label, _ in S.NAV)
    contact = ""
    if S.EMAIL:
        contact += f'<li><a href="mailto:{S.EMAIL}">{S.EMAIL}</a></li>'
    contact += f'<li><a href="{S.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>'
    return (
        '<footer class="site-footer"><div class="wrap">\n'
        '  <div class="footer-grid">\n'
        f'    <div><h4>{S.NAME}</h4><p>Product Manager. I turn messy workflows and unclear problems into products people actually use.</p></div>\n'
        f'    <nav aria-label="Footer"><h4>Site</h4><ul>{links}</ul></nav>\n'
        f'    <div><h4>Contact</h4><ul>{contact}</ul></div>\n'
        '  </div>\n'
        f'  <div class="footer-legal"><span>© 2026 {S.NAME}</span><span>Mumbai, India</span></div>\n'
        "</div></footer>\n"
    )


def page(title, desc, path, R, active, body, extra=""):
    return (
        head(title, desc, path, R, extra)
        + "<body>\n"
        + header(R, active)
        + f'<main id="main">\n{body}</main>\n'
        + footer(R)
        + f'<script src="{R}assets/js/main.js" defer></script>\n</body>\n</html>\n'
    )


def section_head(kicker, h2, p="", link=None):
    more = f'<a class="more" href="{link[0]}">{link[1]}</a>' if link else ""
    para = f"<p>{p}</p>" if p else ""
    return (
        '<div class="section-head reveal">\n'
        f'  <div><p class="kicker">{kicker}</p><h2>{h2}</h2></div>\n'
        f"  {para}{more}\n</div>\n"
    )


def page_hero(kicker, h1, lede):
    return (
        '<section class="page-hero"><div class="wrap">\n'
        f'  <p class="kicker">{kicker}</p>\n'
        f"  <h1>{h1}</h1>\n"
        f'  <p class="lede">{lede}</p>\n'
        "</div></section>\n"
    )


def email_button(cls):
    if not S.EMAIL:
        return ""
    return f'<a class="btn {cls}" href="mailto:{S.EMAIL}">Email me</a>'


def contact_band():
    return (
        '<section class="cta-band" id="contact"><div class="wrap">\n'
        '  <p class="kicker">Contact</p>\n'
        "  <h2>Let's talk about product.</h2>\n"
        "  <p>Happy to talk about product problems, AI tools, and how you think about your users.</p>\n"
        '  <div class="links">\n'
        f'    {email_button("btn-primary")}\n'
        f'    <a class="btn btn-secondary" href="{S.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>\n'
        '    <a class="btn btn-secondary" href="resume.html">Resume</a>\n'
        "  </div>\n</div></section>\n"
    )


# ------------------------------------------------------------------ home

def hero():
    tabs = "".join(
        f'<button class="console-tab" role="tab" id="tab-{t["id"]}" aria-controls="panel-{t["id"]}"'
        f' aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}">{t["tab"]}</button>'
        for i, t in enumerate(H.HERO_TABS)
    )
    panels = ""
    for i, t in enumerate(H.HERO_TABS):
        panels += (
            f'<div class="console-panel" role="tabpanel" id="panel-{t["id"]}" aria-labelledby="tab-{t["id"]}"'
            + (" hidden" if i else "") + ">\n"
            '  <div class="console-body">\n'
            f'    <p class="console-status">{t["status"]}</p>\n'
            f'    <div class="console-row"><div class="label">01 · Problem</div><p>{t["ambiguity"]}</p></div>\n'
            f'    <div class="console-row"><div class="label">02 · Product decision</div><p>{t["decision"]}</p></div>\n'
            f'    <div class="console-row result"><div class="label">03 · Outcome</div><p>{t["outcome"]}</p></div>\n'
            "  </div>\n"
            f'  <div class="console-foot"><span>Three examples of product work</span>'
            f'<a href="{t["href"]}">Read the case study →</a></div>\n'
            "</div>\n"
        )
    return f'''<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow"><span class="dot" aria-hidden="true"></span>Product Manager · AI products and operations tools</p>
    <h1>{S.TAGLINE}</h1>
    <p class="lede">{S.SUPPORT} I combine product thinking, analytics and AI to solve operational problems.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="projects.html">View projects →</a>
      <a class="btn btn-secondary" href="resume.html">Resume</a>
    </div>
  </div>
  <div class="console" data-tabs>
    <div class="console-bar" role="tablist" aria-label="Examples of product work">{tabs}</div>
    {panels}</div>
</div></section>
'''


def impact():
    cells = ""
    for target, suffix, label, src in H.IMPACT:
        shown = f"{target:,}{suffix}"
        cells += (
            '<div class="impact-cell reveal">'
            f'<span class="impact-num" data-count="{target}" data-suffix="{suffix}">{shown}</span>'
            f'<span class="impact-label">{label}</span>'
            f'<span class="impact-src">{src}</span></div>\n'
        )
    return f'<section class="impact"><div class="wrap"><div class="impact-grid">\n{cells}</div></div></section>\n'


def flagship_card():
    sp = next(c for c in C.CASES if c["slug"] == "spendops")
    items = "".join(f"<li>{txt}</li>" for txt in [
        "<strong>Problem.</strong> SaaS tools pile up, and renewals, usage and owners get lost.",
        "<strong>Decision.</strong> Build software an assistant can operate, not another dashboard.",
        "<strong>Outcome.</strong> A working MVP deployed in 24 hours, with the full loop proven.",
    ])
    return f'''<a class="card feature reveal" href="projects/spendops.html">
  <div class="feature-body">
    <span class="tag">Flagship · Built and deployed</span>
    <h3>SpendOps</h3>
    <p>{sp["lede"]}</p>
    <span class="card-link">Read the case study →</span>
  </div>
  <ul class="feature-list">{items}</ul>
</a>
'''


# Card labels. Kept here, not in the case content, because they describe the
# index pages rather than the case study itself.
CARD_CAT = {
    "spendops": "AI product · Flagship",
    "hiresync": "AI workflow tool",
    "resume-modifier": "AI workflow tool",
    "meeting-summarizer": "AI workflow tool",
    "reporting-module": "AtomicAds · Flagship",
    "campaign-taxonomy": "AtomicAds · Product work",
    "campaign-status": "AtomicAds · Product work",
    "pacing-margin": "AtomicAds · Product work",
}
CARD_STATUS = {
    "spendops": "Built",
    "hiresync": "Concept",
    "resume-modifier": "Built",
    "meeting-summarizer": "Built",
    "reporting-module": "Shipped",
    "campaign-taxonomy": "Shipped",
    "campaign-status": "Shipped",
    "pacing-margin": "Shipped",
}
AI_SLUGS = {"spendops", "hiresync", "resume-modifier", "meeting-summarizer"}


def case_card(c):
    slug = c["slug"]
    status = CARD_STATUS[slug]
    q = (c["title"] + " " + c["lede"] + " " + CARD_CAT[slug] + " " + status).replace("&amp;", "&").lower()
    return f'''<a class="card reveal" href="projects/{slug}.html" data-q="{q}"{' data-cat="ai"' if slug in AI_SLUGS else ' data-cat="ops"'}>
  <p class="card-cat">{CARD_CAT[slug]}</p>
  <span class="tag{' muted' if status == 'Shipped' else ''}">{status}</span>
  <h3>{c["title"]}</h3>
  <p>{c["lede"]}</p>
  <span class="card-link">Read the case study →</span>
</a>
'''


def home_featured():
    by = {c["slug"]: c for c in C.CASES}
    grid = "".join([
        case_card(by["resume-modifier"]),
        case_card(by["reporting-module"]),
        case_card(by["campaign-taxonomy"]),
    ])
    return f'''<section class="section paper" id="featured"><div class="wrap">
  {section_head("Featured work", "The strongest product work, first.",
                "Each one leads with the problem, then the decisions I made and what changed.",
                ("projects.html", "All projects →"))}
  {flagship_card()}
  <div class="grid grid-3" style="margin-top:20px">{grid}</div>
</div></section>
'''


def home_experience():
    cards = "".join(
        f'''<article class="card reveal">
  <p class="card-cat">{e["cat"]}</p>
  <h3>{e["title"]}</h3>
  <p>{e["body"]}</p>
  <p class="impact-line"><strong>Impact.</strong> {e["impact"]}</p>
</article>
'''
        for e in H.EXPERIENCE_TEASER
    )
    return f'''<section class="section tint" id="experience"><div class="wrap">
  {section_head("Experience", "Product stories, not job titles.",
                "Each role as the context, what I owned, the decisions I made, and what changed.",
                ("experience.html", "Full experience →"))}
  <div class="grid grid-2">{cards}</div>
</div></section>
'''


def home_philosophy():
    return f'''<section class="section paper" id="how-i-work"><div class="wrap">
  {section_head("How I work", "From problem discovery to measurement.",
                "Select a stage to see the question I ask, the artifact I produce, and how it played out in real work.")}
  {stage_tabs()}
</div></section>
'''


def stage_tabs():
    buttons = ""
    panels = ""
    for i, s in enumerate(H.STAGES):
        n = f"{i + 1:02d}"
        sel = str(i == 0).lower()
        buttons += (
            f'<button class="stage-btn" role="tab" id="stage-{n}" aria-controls="stage-panel-{n}"'
            f' aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">'
            f'<span><span class="n">{n}</span>{s["title"]}</span><span class="arrow" aria-hidden="true">→</span></button>\n'
        )
        panels += (
            f'<div class="stage-panel" role="tabpanel" id="stage-panel-{n}" aria-labelledby="stage-{n}"'
            + (" hidden" if i else "") + ">\n"
            f'  <p class="kicker">Stage {n} of 06</p>\n'
            f'  <p class="question">{s["question"]}</p>\n'
            f'  <p>{s["approach"]}</p>\n'
            f'  <div class="detail"><p class="kicker">Artifact</p><p>{s["artifact"]}</p></div>\n'
            f'  <div class="detail"><p class="kicker">In practice</p><p>{s["example"]}</p></div>\n'
            "</div>\n"
        )
    return (
        '<div class="stages" data-tabs>\n'
        f'  <div class="stage-list" role="tablist" aria-label="Product process stages" aria-orientation="vertical">\n{buttons}  </div>\n'
        f"  <div>\n{panels}  </div>\n"
        "</div>\n"
    )


def home():
    ld = (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person",'
        f'"name":"{S.NAME}","jobTitle":"Product Manager","url":"{S.SITE}",'
        f'"sameAs":["{S.LINKEDIN}"],'
        '"knowsAbout":["Product management","AI products","Product analytics","Workflow automation"]}'
        "</script>"
    )
    body = hero() + impact() + home_featured() + home_experience() + home_philosophy() + contact_band()
    return page(
        f"{S.NAME} · Product Manager",
        "Yash Jaiswal, Product Manager. I turn messy workflows and unclear problems into products people use, combining product thinking, analytics and AI.",
        "index.html", "", "home", body, extra=ld,
    )


# ------------------------------------------------------------------ experience

def story(e):
    actions = "".join(f"<li>{a}</li>" for a in e["actions"])
    impact_items = "".join(f"<li>{i}</li>" for i in e["impact"])
    impact_html = f"<ul>{impact_items}</ul>" if len(e["impact"]) > 1 else f"<p>{e['impact'][0]}</p>"
    return f'''<article class="exp reveal">
  <header class="exp-head">
    <div><h2>{e["title"]}</h2><p>{e["org"]}</p></div>
    <span class="period">{e["period"]}</span>
  </header>
  <div class="exp-body">
    <dl class="story">
      <div><dt>Context</dt><dd>{e["context"]}</dd></div>
      <div><dt>My role</dt><dd>{e["role"]}</dd></div>
      <div><dt>Actions</dt><dd><ul>{actions}</ul></dd></div>
      <div><dt>Impact</dt><dd>{impact_html}</dd></div>
    </dl>
  </div>
</article>
'''


def experience():
    edu = "".join(
        f'<div class="card reveal"><p class="card-cat">{kind}</p><h3>{field}</h3></div>'
        for kind, field in X.EDUCATION
    )
    body = (
        page_hero("Experience", "Product stories, not job titles.",
                  "For each role: the context, what I owned, the decisions I made, and what changed.")
        + '<section class="section paper"><div class="wrap">\n'
        + story(X.CURRENT) + story(X.PREVIOUS)
        + f'<p class="muted" style="margin-top:-8px">{X.EARLIER}</p>\n'
        + "</div></section>\n"
        + f'<section class="section tint"><div class="wrap">\n'
        + section_head("Education", "Academic background.")
        + f'<div class="grid grid-2">{edu}</div>\n'
        + "</div></section>\n"
        + contact_band()
    )
    return page(
        f"Experience · {S.NAME}",
        "Yash Jaiswal's experience, told as product stories: context, what I owned, the decisions I made, and what changed.",
        "experience.html", "", "experience", body,
    )


# ------------------------------------------------------------------ projects

def projects():
    cards = "".join(case_card(c) for c in C.CASES)
    search = (
        '<form class="search" role="search" onsubmit="return false">'
        '<label class="sr-only" for="project-search">Search case studies</label>'
        '<input id="project-search" type="search" placeholder="Search case studies" autocomplete="off">'
        '<button class="orb" type="submit" aria-label="Search"><svg viewBox="0 0 32 32" aria-hidden="true">'
        '<path fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" d="M13 23a10 10 0 1 0 0-20 10 10 0 0 0 0 20zm7-3 8 8"/>'
        '</svg></button></form>\n'
    )
    filters = (
        '<div class="filters" role="group" aria-label="Filter projects">'
        '<button class="filter" data-filter="all" aria-pressed="true">All</button>'
        '<button class="filter" data-filter="ai" aria-pressed="false">AI products</button>'
        '<button class="filter" data-filter="ops" aria-pressed="false">AtomicAds operations</button>'
        "</div>\n"
    )
    body = (
        page_hero("Projects", "Case studies, from problem to outcome.",
                  "Each case study covers the problem, the users, the constraints, the decisions, the metrics and what I learned.")
        + '<section class="section paper"><div class="wrap">\n'
        + search + filters
        + f'<div class="grid grid-3" id="project-grid">{cards}</div>\n'
        + "</div></section>\n"
        + contact_band()
    )
    return page(
        f"Projects · {S.NAME}",
        "Case studies by Yash Jaiswal: AI products, workflow tools and operations products, each told from problem to outcome.",
        "projects.html", "", "projects", body,
    )


# ------------------------------------------------------------------ case studies

def spendops_demo():
    buttons = ""
    panels = ""
    for i, d in enumerate(C.SPENDOPS_DEMO):
        n = f"d{i}"
        buttons += (
            f'<button role="tab" id="demo-{n}" aria-controls="demo-panel-{n}" aria-selected="{str(i == 0).lower()}"'
            f' tabindex="{0 if i == 0 else -1}">{d["label"]}</button>'
        )
        rows = "".join(
            f'<div class="demo-row"><span>{a}</span><span>{b}</span><span>{c}</span></div>'
            for a, b, c in d["rows"]
        )
        call = d["tool"] + "(" + d["args"] + ")"
        panels += (
            f'<div class="demo-body" role="tabpanel" id="demo-panel-{n}" aria-labelledby="demo-{n}"'
            + (" hidden" if i else "") + ">\n"
            f'  <p class="demo-call">spendops.{call}</p>\n'
            f'  <p class="demo-answer">{d["answer"]}</p>\n'
            f'  <div class="demo-rows">{rows}</div>\n'
            "</div>\n"
        )
    return (
        '<p>Each tab is one request an assistant can make to SpendOps. The tool names are real; the data and the argument shapes are simplified.</p>\n'
        f'<div class="demo" data-tabs>\n<div class="demo-bar" role="tablist" aria-label="Example requests">{buttons}</div>\n'
        f"{panels}"
        '<p class="demo-foot">Illustrative sample data, not real customer records.</p>\n'
        "</div>\n"
    )


def case_section(sid, title, inner):
    return f'<section class="cs-sec reveal" id="{sid}"><h2>{title}</h2>{inner}</section>\n'


def case_page(c):
    R = "../"
    toc = [("problem", "Problem"), ("users", "Users"), ("context", "Context"),
           ("constraints", "Constraints"), ("solution", "Solution"),
           ("decisions", "Product decisions")]
    if c["screens"] or c["slug"] == "spendops":
        toc.append(("screens", "Screens and interaction"))
    toc += [("metrics", "Metrics"), ("learnings", "Learnings")]
    toc_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in toc)

    users = "<ul>" + "".join(f"<li>{u}</li>" for u in c["users"]) + "</ul>"
    cons = "<ul>" + "".join(f"<li>{x}</li>" for x in c["constraints"]) + "</ul>"
    decisions = "".join(
        f'<div class="decision"><span class="decision-n">{n:02d}</span><div>'
        f"<h3>{t}</h3><p>{d}</p>"
        f'<p class="tradeoff"><strong>Tradeoff.</strong> {to}</p></div></div>'
        for n, (t, d, to) in enumerate(c["decisions"], 1)
    )
    metrics = '<div class="metric-list">' + "".join(
        f'<div class="metric"><span class="metric-num">{v}</span><span class="metric-label">{l}</span></div>'
        for v, l in c["metrics"]
    ) + "</div>"
    if c["note"]:
        metrics += f'<p class="note">{c["note"]}</p>'
    learnings = '<ul class="learn-list">' + "".join(f"<li>{x}</li>" for x in c["learnings"]) + "</ul>"

    if c["slug"] == "spendops":
        screens = spendops_demo()
    else:
        screens = c["screens"]

    main = (
        case_section("problem", "Problem", f"<p>{c['problem']}</p>")
        + case_section("users", "Users", users)
        + case_section("context", "Context", f"<p>{c['context']}</p>")
        + case_section("constraints", "Constraints", cons)
        + case_section("solution", "Solution", f"<p>{c['solution']}</p>")
        + case_section("decisions", "Product decisions", decisions)
        + (case_section("screens", "Screens and interaction", screens) if screens else "")
        + case_section("metrics", "Metrics", metrics)
        + case_section("learnings", "Learnings", learnings)
    )

    facts = "".join(f"<div><dt>{l}</dt><dd>{v}</dd></div>" for l, v in c["facts"])
    body = f'''<section class="page-hero"><div class="wrap">
  <a class="back" href="../projects.html">← All projects</a>
  <p class="kicker">{c["kicker"]}</p>
  <h1>{c["title"]}</h1>
  <p class="lede">{c["lede"]}</p>
  <dl class="case-facts">{facts}</dl>
</div></section>
<section class="paper"><div class="wrap case">
  <aside class="case-toc" aria-label="On this page"><p class="kicker">On this page</p>{toc_html}</aside>
  <article class="case-main">
{main}  </article>
</div></section>
'''
    plain = c["title"].replace("&amp;", "&")
    return page(
        f"{c['title']} · {S.NAME}",
        f"{plain}: {c['lede']}",
        f"projects/{c['slug']}.html", R, "projects", body,
    )


# ------------------------------------------------------------------ about

def about():
    principles = "".join(
        f'<article class="principle reveal"><p class="kicker">0{i}</p><h3>{t}</h3><p>{d}</p></article>'
        for i, (t, d) in enumerate(A.PRINCIPLES, 1)
    )
    caps = "".join(
        f'<div class="cap reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in A.AI_CAPS
    )
    bg = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in A.BACKGROUND)
    body = (
        page_hero("About", "How I think about products.", A.INTRO)
        + '<section class="section paper"><div class="wrap">\n'
        + section_head("Principles", "Four things I come back to on every product.")
        + f'<div class="grid grid-2">{principles}</div>\n'
        + "</div></section>\n"
        + '<section class="section tint"><div class="wrap">\n'
        + section_head("AI as a capability", "How AI fits into the work.",
                       "Not a list of tools. These are the places it changes what I can get done in a week.")
        + f'<div class="caps">{caps}</div>\n'
        + "</div></section>\n"
        + '<section class="section paper"><div class="wrap">\n'
        + section_head("Background", "Where I've worked and studied.")
        + f'<dl class="meta-grid">{bg}</dl>\n'
        + "</div></section>\n"
        + contact_band()
    )
    return page(
        f"About · {S.NAME}",
        "About Yash Jaiswal: how I think about products, where AI fits into my work, and my background in finance and analytics.",
        "about.html", "", "about", body,
    )


# ------------------------------------------------------------------ resume and contact

def resume():
    body = (
        page_hero("Resume", "Resume", "The full PDF, as it is. You can read it here, or download it.")
        + '<section class="section paper"><div class="wrap">\n'
        + '<div class="resume-card reveal">\n'
        + '  <div class="resume-bar"><strong>Yash Jaiswal · Resume (PDF)</strong>\n'
        + f'    <div class="actions"><a class="btn btn-primary btn-sm" href="{S.RESUME_DOWNLOAD}" target="_blank" rel="noopener">Download PDF</a>'
        + f'<a class="btn btn-secondary btn-sm" href="{S.RESUME_VIEW}" target="_blank" rel="noopener">Open in new tab</a></div>\n'
        + "  </div>\n"
        + f'  <iframe src="{S.RESUME_PREVIEW}" title="Yash Jaiswal resume, PDF preview" loading="lazy"></iframe>\n'
        + '  <p class="resume-foot">If the preview doesn\'t load, use Open in new tab.</p>\n'
        + "</div>\n</div></section>\n"
    )
    return page(
        f"Resume · {S.NAME}",
        "Yash Jaiswal's resume: view the PDF or download it.",
        "resume.html", "", "resume", body,
    )


def contact():
    if S.EMAIL:
        lede = "Email is the fastest way to reach me. Happy to talk about product problems, AI tools, and how you think about your users."
        email_card = (
            '<div class="contact-card reveal"><p class="card-cat">Fastest</p>'
            "<h3>Email</h3>"
            f'<p style="font-size:16px;color:var(--ink)">{S.EMAIL}</p>'
            f'<div class="links" style="margin-top:auto"><a class="btn btn-primary btn-sm" href="mailto:{S.EMAIL}">Write an email</a>'
            f'<button class="btn btn-secondary btn-sm" type="button" data-copy="{S.EMAIL}">Copy address</button></div></div>'
        )
    else:
        lede = "LinkedIn is the easiest way to reach me. Happy to talk about product problems, AI tools, and how you think about your users."
        email_card = ""
    body = (
        page_hero("Contact", "Let's talk about product.", lede)
        + '<section class="section paper"><div class="wrap"><div class="grid grid-3">\n'
        + email_card
        + f'<a class="card reveal" href="{S.LINKEDIN}" target="_blank" rel="noopener"><p class="card-cat">Professional</p>'
        + '<h3>LinkedIn</h3><p>Connect and message me there.</p><span class="card-link">Open LinkedIn →</span></a>\n'
        + '<a class="card reveal" href="resume.html"><p class="card-cat">Background</p>'
        + '<h3>Resume</h3><p>The full PDF, to read or download.</p><span class="card-link">View resume →</span></a>\n'
        + "</div></div></section>\n"
    )
    return page(
        f"Contact · {S.NAME}",
        "Contact Yash Jaiswal on LinkedIn, or by email if listed, to talk about product problems, AI tools and how you think about users.",
        "contact.html", "", "contact", body,
    )
