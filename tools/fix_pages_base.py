#!/usr/bin/env python3
"""Rewrite root-absolute site paths in a built static site so it works under a
GitHub Pages project subpath such as /alley/. Only touches the build output,
never the source. Usage: fix_pages_base.py <dist_dir> <base>   e.g. /alley"""
import os, re, sys

dist, base = sys.argv[1], "/" + sys.argv[2].strip("/")
top = set(os.listdir(dist))
TEXT_EXT = {".html", ".js", ".mjs", ".css", ".json", ".webmanifest"}
SKIP = {os.path.join("vendor", "supabase.js"), os.path.join("vendor", "homoleen-three.min.js")}

def is_site_path(p):
    # p starts with "/"; keep API routes and anything that is not part of this site
    if p.startswith("/api/") or p == "/api":
        return False
    seg = p[1:].split("/")[0].split("?")[0].split("#")[0]
    if seg == "":
        return False  # bare "/" is usually a separator; only href/src="/" attributes are rewritten
    return seg in top or (seg + ".html") in top  # e.g. /phone -> phone.html

# quoted string literal that starts with "/" but not "//"
LIT = re.compile(r"""(?P<q>['"\`])/(?!/)(?P<p>[A-Za-z0-9_\-./?=&%#]*)(?P=q)""")
ATTR = re.compile(r"""(?P<pre>\b(?:href|src|action|poster|content)\s*=\s*(?P<q>['"]))/(?!/)(?P<p>[^'"\s]*)(?P=q)""")
CSSURL = re.compile(r"""url\(\s*(?P<q>['"]?)/(?!/)(?P<p>[^'")\s]*)(?P=q)\s*\)""")

stats = {}
def bump(k): stats[k] = stats.get(k, 0) + 1

def fix_lit(m):
    p = "/" + m.group("p")
    if not is_site_path(p):
        return m.group(0)
    bump(p.split("?")[0] if not p.startswith("/assets/") else "/assets/...")
    q = m.group("q")
    return f"{q}{base}{p}{q}"

def fix_attr(m):
    p = "/" + m.group("p")
    if p != "/" and not is_site_path(p):
        return m.group(0)
    bump("attr " + p)
    return f"{m.group('pre')}{base}{p}{m.group('q')}"

def fix_css(m):
    p = "/" + m.group("p")
    if not is_site_path(p):
        return m.group(0)
    bump("css " + p)
    q = m.group("q")
    return f"url({q}{base}{p}{q})"

# Known bare "/" home links assigned via JS (kept narrow on purpose)
SPECIAL = {"hamouline-orientation.html": [("rooms change.','/']", "rooms change.', '{B}/']")]}

changed = 0
for root, _, files in os.walk(dist):
    for f in files:
        full = os.path.join(root, f)
        rel = os.path.relpath(full, dist)
        if os.path.splitext(f)[1] not in TEXT_EXT or rel in SKIP or rel.startswith("netlify" + os.sep):
            continue
        s = open(full, encoding="utf-8").read()
        t = ATTR.sub(fix_attr, s)
        t = CSSURL.sub(fix_css, t)
        if not f.endswith(".html") and not f.endswith(".css"):
            t = LIT.sub(fix_lit, t)
        else:
            # inline scripts inside HTML: rewrite quoted literals too, attributes already handled
            t = LIT.sub(fix_lit, t)
        for old, new in SPECIAL.get(rel, []):
            if old in t:
                t = t.replace(old, new.replace("{B}", base)); bump("special " + rel)
        if t != s:
            open(full, "w", encoding="utf-8").write(t)
            changed += 1
print(f"base={base} changed_files={changed}")
for k, v in sorted(stats.items()):
    print(f"  {v:4d}  {k}")
