"""Site-wide details.

The contact email is read from the PORTFOLIO_EMAIL environment variable at
build time, so it is never written into a source file. If it is not set,
the email links are left out and LinkedIn is the contact route.
"""
import os

SITE = "https://yuvraajjayswal.github.io/portfolio/"
NAME = "Yash Jaiswal"
EMAIL = os.environ.get("PORTFOLIO_EMAIL", "").strip()
LINKEDIN = "https://www.linkedin.com/in/yashjaiswal02/"

RESUME_ID = "1se_l9qixnhWIRdSyvnbWaQ3aXkELmTfu"
RESUME_PREVIEW = f"https://drive.google.com/file/d/{RESUME_ID}/preview"
RESUME_DOWNLOAD = f"https://drive.google.com/uc?export=download&id={RESUME_ID}"
RESUME_VIEW = f"https://drive.google.com/file/d/{RESUME_ID}/view?usp=sharing"

# (file, label, key used to mark the current page)
NAV = [
    ("index.html", "Home", "home"),
    ("experience.html", "Experience", "experience"),
    ("projects.html", "Projects", "projects"),
    ("about.html", "About", "about"),
    ("resume.html", "Resume", "resume"),
    ("contact.html", "Contact", "contact"),
]

TAGLINE = "Building products from ambiguity to execution."
SUPPORT = "I turn messy workflows and unclear problems into products people actually use."
