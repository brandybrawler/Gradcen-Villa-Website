# Gradcen Villa website

A static, mobile-first preview for the hotel, restaurant and bar. The public site contains no backend, JavaScript, third-party dependencies, credentials, guest records, payment processing or connection to the hotel management system. Existing repository license is retained.

## Preview locally

Run `python -m http.server 8000 --directory docs` and open http://localhost:8000/. Run `python tests/check_site.py` before publishing. Python is only a development tool; no runtime server is required. The local preview does not serve production security headers.

## Recommended hosting: Cloudflare Pages

Connect only this GitHub repository to Cloudflare Pages. Select main as production branch, no framework, no build command, and docs as output directory. Cloudflare applies docs/_headers to static responses. Alternatively, use a static asset host supporting equivalent response headers. Enable HTTPS and redirect HTTP to HTTPS. Check the deployed response with `curl -I https://YOUR-HOST/`. See SECURITY.md for exact requirements.

GitHub Pages can serve an informational preview from main /docs (Settings > Pages), but does not apply the Cloudflare _headers file. It is not intended for sites primarily facilitating commercial transactions; use commercial-capable hosting for the live hotel website. The custom 404 home link assumes hosting at the domain root.

## Launch checklist

- Replace conceptual illustration and provisional identity with approved property photos and branding.
- Verify official address, phone, email, opening hours, menu and rates. Never invent these.
- Review the business privacy notice; add approved contact methods.
- Remove noindex from all HTML and docs/_headers when the site is ready to launch. It is not access control.
- Verify the production domain, HTTPS and security headers, and perform mobile/desktop/accessibility and link checks.
- Apply repository/account controls in SECURITY.md. Never publish internal data or secrets.
