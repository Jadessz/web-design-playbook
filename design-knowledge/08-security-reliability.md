# 08 · Security & Reliability

> **What this chapter is for:** making sure your site or app can't easily be broken into, and keeps working under pressure. The list goes from must-haves for *every* project to advanced protections. Unfamiliar terms are explained in the [Glossary](12-glossary.md).

## Must-haves for every app

- [ ] **Keep secret keys out of the browser.** API keys and passwords belong on the server, in environment variables, never in front-end code. Also check your **git history**: a key that was committed once and later deleted is still visible there.
- [ ] **Use a proven login provider** (Clerk, Supabase Auth, Firebase Auth) instead of building your own. "Sign in with Google/Apple" also builds trust.
- [ ] **Check permissions on every request.** Logging someone in isn't enough; every action must check they're *allowed* to do it. Protect admin pages especially.
- [ ] **Row-level security (RLS).** A database rule that lets each user see and change only their own data.
- [ ] **Validate all input on the server.** Never trust what the browser sends, even if the form already checked it.
- [ ] **Protect against the classic attacks:**
  - **XSS**: someone injects malicious scripts into your pages.
  - **SQL injection**: someone sneaks commands into your database queries.
  - **CSRF**: someone tricks a logged-in user's browser into taking actions.
- [ ] **Rate limiting**: cap how often someone can try to log in, sign up or call expensive features (especially AI). Also set **spending caps** with your AI and cloud providers.
- [ ] **Safe file uploads:** limit file types and sizes, and keep storage buckets **private**, never public.
- [ ] **HTTPS everywhere**, security headers, secure cookies, and a correct CORS setup (which other websites may talk to your server).
- [ ] **Debug mode off** in production, with production settings double-checked.

## Reliability

- [ ] Every screen has **loading, empty and error states**
- [ ] Failed requests and timeouts are handled gracefully
- [ ] **No double submissions**, and especially **no double payments** if someone clicks twice
- [ ] Database queries are fast (indexes, pagination for long lists)
- [ ] Uploads are compressed and size-limited; repeated requests are cached
- [ ] Slow tasks (emails, AI, PDFs) run in the **background**
- [ ] **Uptime monitoring** and **error logging** are set up
- [ ] You've tested many users at once, and you've **actually restored a backup** at least once

## Advanced protections

- [ ] Database functions that run with elevated rights (`SECURITY DEFINER` in Postgres/Supabase) don't bypass your row-level security
- [ ] Your CDN (the network that serves cached copies of your site) **never caches logged-in pages**; otherwise one user's private page could be shown to another
- [ ] **No "dangling" DNS records** pointing at services you've deleted, which attackers can take over
- [ ] GitHub Actions are **pinned to exact commit hashes**, not version tags that could be changed under you
- [ ] **Webhooks** check both the signature *and* the timestamp, so an old valid message can't be replayed
- [ ] **No source maps** on the live site; they expose your original code
- [ ] Third-party scripts use **SRI** (a fingerprint check), so a tampered script won't run
- [ ] Record IDs are **random (UUIDs)**, not 1, 2, 3…, so people can't guess other users' records
- [ ] **Logs never contain** passwords, tokens or personal data
- [ ] The admin panel requires **two-factor authentication (MFA)**

## Stopping free-trial abuse

Blocking "one free trial per IP address" also blocks real people who share an internet connection: families, offices, universities and mobile networks. A better approach combines several signals: email verification, payment-card checks, and device characteristics like browser, screen and timezone (*device fingerprinting*).
⚠️ In the EU, fingerprinting counts as processing personal data under GDPR, so mention it in your privacy policy and keep it proportionate.

## Check your own exposure

Security researchers use public-information tools ("OSINT") to find exposed databases, leaked keys on GitHub and forgotten subdomains. Run similar checks on **your own** projects, or use an automated tester like [Strix](https://github.com/usestrix/strix). Never scan systems you don't own or have permission to test.
