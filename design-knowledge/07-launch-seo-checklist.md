# 07 · Launch & SEO Checklist

> **What this chapter is for:** everything to check before and after a site goes live, so it can be found on Google, turns visitors into customers, and doesn't look unfinished. Tick items off as you go; the guide remembers your ticks.
>
> **SEO** (search engine optimization) means making your site easy for search engines to understand, so it shows up when people search.

## Technical SEO

- [ ] **Your own domain** (yourbrand.com, not a free `something.vercel.app` address)
- [ ] **A unique page title on every page.** Not the default "Vite + React", and not the same title everywhere
- [ ] **A unique meta description on every page.** This is the short summary Google shows under your link
- [ ] **Exactly one main heading (H1) per page**
- [ ] **Canonical tags**, which tell Google which URL is the "official" version of a page when several URLs show the same content
- [ ] **`sitemap.xml`**: a list of all your pages for search engines
- [ ] **`robots.txt`**: tells crawlers what they may visit. Decide *on purpose* whether to allow AI crawlers (ChatGPT, Claude, Perplexity). Allowing them can bring visibility in AI answers; blocking them keeps your content out of training data
- [ ] **Social share images (Open Graph)**: the picture and text that appear when your link is shared on WhatsApp, LinkedIn or X
- [ ] **Structured data** (schema.org): invisible labels that tell Google "this is a business, these are its opening hours". Local businesses should use the *LocalBusiness* type
- [ ] **Language set on the page:** `<html lang="en">` (or `ka` for Georgian, etc.)
- [ ] **A favicon**, the small icon in the browser tab
- [ ] **Alt text on every image**: a short description for screen readers and search engines
- [ ] **Internal links and breadcrumbs** ("Home › Services › Web design") between related pages
- [ ] **Real content in the page source.** If "View source" shows an empty page, search engines may see little. Use server-side rendering or static generation for important pages
- [ ] **Google Search Console** set up (see how Google sees your site) and an analytics tool, such as Google Analytics 4
- [ ] *Optional:* **`llms.txt`**, a proposed file that summarises your site for AI tools. Google has said it doesn't use it, and few AI crawlers read it, so it's mainly worthwhile for developer documentation

## Content that turns visitors into customers

- [ ] A clear main **call to action** ("Book a call", "Get a quote") visible without scrolling
- [ ] A **sticky call-to-action button on mobile** that stays on screen
- [ ] **A separate page for each service** (and each location, for local businesses)
- [ ] **An About page with a real story**, and real team photos rather than stock images
- [ ] **Case studies** or a before/after gallery
- [ ] **Real customer reviews.** Never fake ones: fake reviews are illegal in many countries (see [09](09-legal-compliance.md))
- [ ] **An FAQ** answering the 5 or so questions people always ask
- [ ] **Trust signals:** guarantees, accepted payment methods, certifications
- [ ] **Practical details:** expected response time, opening hours, map and directions
- [ ] **Easy contact:** visible email, tap-to-call phone number, clickable email link
- [ ] **A thank-you page** after someone sends a form, which also makes conversions easy to track
- [ ] **A few helpful blog posts** answering customer questions
- [ ] **An email sign-up** to stay in touch with visitors
- [ ] **Tooltips** that explain unclear terms or icons

## Polish: common things to fix

- [ ] Nothing scrolls sideways on mobile; nothing sticks out of the screen
- [ ] The mobile menu opens and closes properly, and every page works on a phone
- [ ] No broken links or buttons, including in the footer
- [ ] A friendly custom **404 page** ("page not found") that links back home
- [ ] Every form shows a clear **success message** and clear **error messages**. It never fails silently
- [ ] No leftover placeholder text ("Lorem ipsum") and no menu items leading nowhere
- [ ] The logo links to the homepage, and the copyright year is current
- [ ] Social media icons link to the right profiles
- [ ] Images are compressed
- [ ] A working cookie banner where needed (see [09](09-legal-compliance.md))
- [ ] Privacy policy and terms pages are linked in the footer
- [ ] No errors in the browser console, no source maps on the live site, and the JavaScript bundle isn't huge

## After launch: measure & improve

- [ ] Run a speed test (e.g. [PageSpeed Insights](https://pagespeed.web.dev))
- [ ] Track conversions from ads, if you run any
- [ ] Use a heatmap tool to see where people click and how far they scroll
- [ ] A/B test important pages: show two versions and keep the better one
- [ ] Keep collecting reviews
- [ ] Set up uptime monitoring (alerts when the site is down) and error logging
