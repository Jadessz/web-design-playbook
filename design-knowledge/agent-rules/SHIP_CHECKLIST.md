# Ship checklist (for AI agents)

Copy into a project and tell your agent: "Audit the app against SHIP_CHECKLIST.md, report which items fail, and fix them." Not legal advice; adapt the legal items to the target country.

## SEO & metadata
- Custom domain; unique `<title>` and meta description per page; one H1 per page.
- Canonical tags, `sitemap.xml`, `robots.txt` (allow or block AI crawlers as a deliberate choice). `llms.txt` is optional (mainly for developer docs).
- Open Graph images, structured data (schema.org), `<html lang>`, favicon, alt text.
- Content is present in the server-rendered HTML.
- Google Search Console + GA4 + conversion tracking.

## Polish
- No horizontal scroll or mobile overflow; working mobile menu; sticky mobile CTA.
- Custom 404; no broken links or buttons; logo links home; current copyright year.
- Clickable phone (`tel:`) and email (`mailto:`); thank-you page after forms.
- Compressed images; no console errors; no production source maps; bundle size checked.

## Security
- No secrets in client code or git history; env vars server-side only.
- Auth via a provider; authorization on every request; admin routes protected and behind MFA.
- Row-level security; no `SECURITY DEFINER` functions bypassing it.
- Server-side validation and sanitization; XSS/SQLi/CSRF protection.
- Rate limits on auth, signup and AI endpoints; API limits and spending caps.
- Private storage buckets; upload type/size limits; deleted uploads actually deleted.
- HTTPS, security headers, secure cookies, correct CORS, debug off.
- Webhooks verify signature **and** reject replayed timestamps.
- Third-party scripts with SRI; UUIDs not sequential IDs; logs scrubbed of secrets.
- CDN never caches authenticated pages; no dangling DNS; CI actions pinned to commit SHAs.

## Reliability
- Loading, empty and error states; handle timeouts and failed requests.
- Idempotency: no duplicate submissions or duplicate payments.
- Indexes, pagination, caching; heavy work in background jobs.
- Uptime monitoring, error logging, load test, backup restore test.

## Legal & privacy
- Privacy policy that matches a written data inventory, mentions AI use and names third-party processors.
- Terms (liability limits, governing law, subscriptions, suspension, indemnification, data deletion).
- Cookie consent; "Delete my data" action; GDPR/CCPA opt-in where needed.
- Self-hosted web fonts (no Google Fonts CDN for EU users).
- Session replay off, or consent + input masking.
- Age gate if minors could sign up.
- Marketing emails: unsubscribe link + postal address.
- Subscriptions: renewal terms next to the subscribe button; cancelling is as easy as signing up (required by many US state laws and EU consumer law); reminder before a trial converts.
- No fake reviews or testimonials.
- AI chat features include a self-harm safety response.
- DMCA agent registered if users upload content.
- Accessibility: WCAG 2.2 AA (no 'overlay' widgets as a substitute) plus an accessibility statement page.
- App name checked against trademarks, domains and handles before branding.
