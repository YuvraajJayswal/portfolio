#!/usr/bin/env python3
"""Builds the portfolio site.

Usage:
    PORTFOLIO_EMAIL="you@example.com" python3 build/build.py

Reads content/ and writes HTML pages, sitemap.xml and robots.txt into the
repository root. Set PORTFOLIO_EMAIL to show email links; leave it unset to
omit them. The email is never stored in the repository.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from content import site as S  # noqa: E402
from content import cases as C  # noqa: E402
from build import render as R  # noqa: E402


def pages():
    out = {
        "index.html": R.home(),
        "experience.html": R.experience(),
        "projects.html": R.projects(),
        "about.html": R.about(),
        "resume.html": R.resume(),
        "contact.html": R.contact(),
    }
    for c in C.CASES:
        out[f"projects/{c['slug']}.html"] = R.case_page(c)
    return out


def write(pages_map):
    for rel, html in pages_map.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")

    urls = [S.SITE + k for k in pages_map]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{u}</loc></url>" for u in urls]
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {S.SITE}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    built = pages()
    write(built)
    print(f"wrote {len(built)} pages; email links {'on' if S.EMAIL else 'off (set PORTFOLIO_EMAIL)'}")
