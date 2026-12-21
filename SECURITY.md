# Security Policy

## Scope

This is a static HTML/CSS/JS site with no build step, no backend, and no
runtime dependencies — `package.json` only pulls in dev-time linting tools via
`npx`, none of which ship to production. There's no database, no server code,
and no user accounts, so most traditional web vulnerability classes (SQLi,
auth bypass, SSRF, etc.) don't apply here.

Realistic risk areas for this repo:

- **XSS via content edits** — `assets/js/scripts.js` writes some user-influenced
  values into the DOM (e.g. the availability form's error messages). Any change
  there should keep using safe DOM APIs (`textContent`, not `innerHTML` with
  unsanitized input).
- **Third-party CDN dependencies** — Swiper and Font Awesome are loaded from
  `unpkg.com`/`cdnjs.cloudflare.com`. `assets/css/styles.css` and
  `assets/js/scripts.js` are self-hosted and version-pinned deliberately; the
  CDN scripts should stay version-pinned too (see `docs/prds/PRD-002-media-performance.md`).
- **GitHub Pages deploy integrity** — every push to `main` is live within
  minutes (see `CLAUDE.md`). There's no staging gate beyond CI
  (`.github/workflows/ci.yml`) and manual review.

## Reporting a Vulnerability

Please report security issues privately rather than opening a public GitHub
issue:

1. Preferred: use GitHub's private vulnerability reporting for this repository
   (the "Security" tab → "Report a vulnerability"), if enabled for this repo.
2. Otherwise: contact the owner via the WhatsApp number listed on the site
   (`https://juanelopezm.github.io/san-antero-condo/`) — the same number used
   for the booking funnel.

This is a small, unpaid-maintenance project — there's no formal SLA, but
reports will be looked at and, if valid, fixed and deployed promptly given how
fast changes to `main` go live.

## Pre-deployment security sweep (2026-12-21)

Reviewed before publishing to Vercel. Full repo + git history scan, no secrets
or credentials found anywhere (tracked files or history). CI workflows use
`pull_request` (not `pull_request_target`), no secrets, official pinned
actions. No mixed content, no stray inline event handlers beyond one hardcoded,
non-interpolated `onload` (the Font Awesome async-load swap). GA4 analytics is
inert by default (empty `GA_MEASUREMENT_ID` — see `docs/prds/PRD-007-analytics.md`),
so nothing is sent anywhere until the owner configures a real property. The
Google Maps iframe is a trusted first-party embed with `loading="lazy"` and
`referrerpolicy` already set.

**Fixed:**
- Every `target="_blank"` link (28 across `index.html`, `en/index.html`,
  `404.html`) was missing `rel="noopener noreferrer"` — classic
  reverse-tabnabbing gap (a destination page could use `window.opener` to
  redirect the original tab). Added to all of them.
- Added `vercel.json` with baseline security headers for the Vercel deploy
  (GitHub Pages can't set custom headers at all, so this is strictly new
  protection): `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`,
  `Permissions-Policy`, `Strict-Transport-Security`, and a `Content-Security-Policy`
  scoped to the hosts this site actually loads (`unpkg.com`, `cdnjs.cloudflare.com`,
  `www.google.com` for the Maps iframe, `googletagmanager.com`/`google-analytics.com`
  for when GA4 activates). Tested by enforcing the exact proposed headers against
  the real pages in a headless browser (Playwright route interception, which the
  browser's CSP engine honors identically to a real server response) — zero CSP
  violations, carousel/Font Awesome/hero background/availability form all
  confirmed working under the policy.
- `script-src`/`style-src` include `'unsafe-inline'` — required by the current
  architecture (the Font Awesome preload→stylesheet swap uses an inline
  `onload` attribute; hero slides set `background-image` via an inline `style`
  attribute) and **not** removed, because doing so risked breaking icon/hero
  rendering sitewide in a way this sandbox couldn't fully re-verify against the
  live CDNs. This means the CSP mainly restricts *which hosts* can be loaded
  from, not inline script/style execution — real protection, but not a full
  mitigation against an XSS that could inject inline content.

**Recommended, not applied (risk of silently breaking the site outweighed doing
it blind):**
- Subresource Integrity (`integrity=` + `crossorigin="anonymous"`) on the
  Swiper and Font Awesome CDN `<script>`/`<link>` tags. This sandbox's network
  policy blocks `unpkg.com`/`cdnjs.cloudflare.com` directly, so a hash computed
  from elsewhere (e.g. the npm package) couldn't be verified against the exact
  bytes the CDN serves — a wrong hash makes the browser refuse the resource
  entirely, which would silently break the carousel or every icon on the site.
  To add safely: fetch each URL from a machine that isn't behind this proxy,
  `curl -s <url> | openssl dgst -sha384 -binary | openssl base64 -A`, add
  `integrity="sha384-<hash>" crossorigin="anonymous"` to the tag, then load the
  live page and confirm no console errors before merging.
- `sitemap.xml`, `robots.txt`, and the `canonical`/`og:url`/`twitter:image`
  meta tags are hardcoded to `https://juanelopezm.github.io/san-antero-condo/`
  — not a vulnerability, but these need updating to the real Vercel production
  domain once it's assigned, or search engines and social previews will point
  at the wrong site.

