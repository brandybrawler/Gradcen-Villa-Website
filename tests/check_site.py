"""Dependency-free static checks. Not a penetration test."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re

ROOT = Path(__file__).resolve().parents[1] / "docs"
errors = []
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.csp = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in {"script", "iframe", "object", "embed", "form", "input", "base", "link"}:
            if tag != "link" or a.get("rel") not in {"stylesheet", "icon"}:
                errors.append(f"{self.path.name}: forbidden {tag}")
        if any(k.startswith("on") or k == "style" for k in a):
            errors.append(f"{self.path.name}: inline executable/style attribute")
        if a.get("id"):
            if a["id"] in self.ids:
                errors.append(f"{self.path.name}: duplicate id {a['id']}")
            self.ids.add(a["id"])
        if tag == "meta" and a.get("http-equiv", "").lower() == "content-security-policy":
            policy = a.get("content", "")
            self.csp = all(x in policy for x in ("default-src 'none'", "script-src 'none'", "form-action 'none'", "base-uri 'none'", "connect-src 'none'"))
        for k in ("href", "src", "action", "poster", "srcset"):
            if k in a:
                self.links.append(a[k])
    handle_startendtag = handle_starttag

pages = {}
for path in ROOT.glob("*.html"):
    p = Page(path)
    p.feed(path.read_text(encoding="utf-8"))
    pages[path.resolve()] = p
    if not p.csp:
        errors.append(f"{path.name}: missing restrictive CSP")
for path, p in pages.items():
    for link in p.links:
        if link == "/" and path.name == "404.html":
            continue
        u = urlsplit(link)
        if u.scheme or u.netloc or link.startswith("/") or "\\" in link:
            errors.append(f"{path.name}: nonlocal link {link}")
            continue
        target = (path.parent / unquote(u.path)).resolve() if u.path else path
        if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
            errors.append(f"{path.name}: broken or unsafe link {link}")
        elif u.fragment and target in pages and u.fragment not in pages[target].ids:
            errors.append(f"{path.name}: missing fragment {link}")
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in {".js", ".json", ".db", ".sqlite", ".pem", ".key", ".php"}:
        errors.append(f"unexpected public asset: {path}")
for path in ROOT.rglob("*.css"):
    if re.search(r"@import|url\s*\(", path.read_text(), re.I):
        errors.append(f"external CSS dependency risk: {path}")
headers = (ROOT / "_headers").read_text()
for required in ("frame-ancestors 'none'", "script-src 'none'", "X-Frame-Options: DENY", "X-Content-Type-Options: nosniff", "Strict-Transport-Security:", "Referrer-Policy: no-referrer"):
    if required not in headers:
        errors.append("missing header: " + required)
if errors:
    raise SystemExit("\n".join(errors))
print(f"Static checks passed for {len(pages)} pages.")
