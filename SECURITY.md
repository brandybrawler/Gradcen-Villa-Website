# Security policy

## Design and threat model

This repository is public. All published HTML, CSS and imagery can be viewed, copied and altered locally by visitors; this does not change the live deployment. The static site contains no JavaScript, database, user input submission, remote dependencies, analytics, browser storage, authentication, or payment flow. This avoids many common application attack paths but does not eliminate host, domain, account or deployment compromise.

The HTML meta CSP denies scripts, network connections, objects, forms and external assets. On a supporting host, the response CSP additionally denies framing and upgrades insecure requests. The _headers file adds anti-framing, MIME-sniffing, referrer, permissions and cross-origin protections and HSTS. GitHub Pages does not interpret _headers. Never claim header enforcement until verified on the live host. Keep site resources local. Noindex is not a security boundary.

## Required owner controls (manual)

- Enable GitHub and hosting-account passkeys or strong MFA; store recovery codes offline.
- Review active sessions, installed apps, deploy keys and tokens; revoke unnecessary access. Scope any integration to this repository and minimum required permissions.
- In GitHub Settings > Rules > Rulesets, protect main: require pull requests and the static-site check, prohibit force pushes and deletion, require review where a second trusted reviewer is available, and limit bypass privileges. Do not accidentally lock out a sole maintainer.
- In Settings > Actions > General, default workflow token to read-only and disallow Actions from approving pull requests. Restrict allowed actions and pin them to audited full commit SHAs.
- Enable secret scanning and push protection where available; review security alerts. Never commit credentials; ignoring files is not a substitute for secret scanning.
- Protect registrar and DNS accounts with MFA and domain lock. Configure HTTPS redirects and monitor deployment activity. Restrict production deploys to the protected main branch.
- Verify production headers via curl -I; CSP must include frame-ancestors 'none', and HSTS requires HTTPS. Test 404 and other asset responses.
- Maintain offline backups and rehearse rollback to a known-good revision. If compromise occurs, revoke credentials, investigate and restore a trusted release; do not merely edit defaced files.

## Future online services

Do not connect the public site directly to POS, inventory, staff, or customer databases. If reservations or payments are added, use a separately secured backend or reputable hosted booking/payment provider. Require server-side validation, authentication and authorization where appropriate, rate limits, audit logs, secure secret storage and data minimization. Never embed administrative tokens in client code.

Report suspected vulnerabilities privately through the repository owner's verified channel; do not post credentials or sensitive customer data in public issues. No official business security contact is published yet.
