# 12 · Glossary

> **What this chapter is for:** plain-language explanations of every technical term used in this guide, grouped by topic. Use the search box to find a word quickly.

## Design & front-end

| Term | Meaning |
|---|---|
| **OKLCH** | A way of writing colors (Lightness, Chroma = intensity, Hue = color angle) where lightness matches what people actually see |
| **HSL** | An older color format (Hue, Saturation, Lightness); easy to read, but its "lightness" doesn't match human perception |
| **Design system** | A brand's shared set of colors, fonts, spacing and components, so everything looks consistent |
| **Design tokens** | The named values in a design system, e.g. `--brand: #3355ff` |
| **DESIGN.md** | A text file describing a design system so AI tools can follow it |
| **Tailwind CSS** | A popular way of styling websites with small utility classes (`p-4`, `text-lg`) |
| **shadcn/ui** | A free set of React components you copy into your project and own |
| **React / Next.js** | The most popular library for building interfaces / a framework built on it for full websites |
| **Component** | A reusable building block of an interface: a button, card or menu |
| **Hero section** | The large first section at the top of a page |
| **Call to action (CTA)** | The main button you want people to press ("Book a call") |
| **Viewport / `dvh`** | The visible area of the screen / a CSS unit for its height that adjusts to mobile toolbars |
| **Fitts's law** | Bigger, closer targets are faster to hit |
| **Hick's law** | More choices mean slower decisions |
| **Doherty threshold** | People stay engaged when the system responds within ~400 milliseconds |
| **Easing** | How an animation speeds up and slows down; it's what makes motion feel natural |
| **GSAP / ScrollTrigger** | A free animation library / its add-on that ties animations to scrolling |
| **Three.js** | A free library for 3D graphics in the browser |
| **Canvas** | An HTML element you can draw images and animation onto with code |
| **Skeleton loader** | Gray placeholder shapes shown while content loads |
| **Optimistic update** | Showing an action as done instantly, before the server confirms it |
| **Virtualization** | Drawing only the list rows that are visible on screen |
| **Debounce** | Waiting until someone stops typing before acting |
| **Prefetch** | Loading the next page in the background before it's clicked |
| **AVIF / WebP** | Modern image formats, much smaller than JPG/PNG |
| **Source map** | A file that maps compressed code back to the original; useful for debugging, but shouldn't be public |
| **Bundle** | The combined JavaScript file(s) your site sends to the browser |
| **WCAG** | The international accessibility guidelines; level AA is the usual target |

## AI tools

| Term | Meaning |
|---|---|
| **Claude Code** | Anthropic's AI coding assistant that works directly in your project |
| **Skill** | A set of instructions an AI agent loads when relevant, like a specialist's handbook |
| **Plugin** | A bundle of skills, commands and tools installed together |
| **MCP** (Model Context Protocol) | A standard way to connect AI tools to outside services such as browsers, databases or component libraries |
| **CLAUDE.md** | A file in your project that tells Claude your rules and preferences |
| **Token** | The unit AI models count text in; roughly ¾ of a word. More tokens means more cost |
| **Rate limit** | A cap on how many requests you can make in a period of time |
| **Prompt** | The instruction you give an AI |

## SEO & marketing

| Term | Meaning |
|---|---|
| **SEO** | Search engine optimization: making your site easy for Google to understand and rank |
| **Meta description** | The short page summary shown under your link in search results |
| **H1** | The main heading of a page |
| **Canonical tag** | Tells search engines which URL is the official version of a page |
| **Sitemap (`sitemap.xml`)** | A list of all your pages for search engines |
| **`robots.txt`** | A file telling crawlers which parts of your site they may visit |
| **`llms.txt`** | A proposed summary file for AI tools; optional and not widely used |
| **Open Graph** | Tags that control the image and text shown when a link is shared |
| **Structured data / schema.org** | Hidden labels describing your content (business, product, event) to search engines |
| **Search Console / GA4** | Google's tool showing how your site appears in search / Google Analytics, its visitor statistics |
| **Conversion** | A visitor doing what you want: buying, booking or signing up |
| **Funnel** | The path from first seeing you to becoming a customer |
| **Heatmap** | A visual map of where visitors click and how far they scroll |
| **A/B test** | Showing two versions of a page to different visitors and keeping the better one |
| **Freemium** | A free tier with limits, with paid upgrades |

## Security & infrastructure

| Term | Meaning |
|---|---|
| **API key** | A secret password that lets your app use another service; never put it in browser code |
| **Environment variable** | A setting (often a secret) stored outside your code on the server |
| **Authentication / authorization** | Proving who you are (login) / checking what you're allowed to do |
| **MFA / 2FA** | Two-step login, e.g. password plus a code from your phone |
| **RLS** (row-level security) | Database rules that let each user access only their own data |
| **XSS** (cross-site scripting) | An attack that injects malicious scripts into your pages |
| **SQL injection** | An attack that sneaks commands into your database queries |
| **CSRF** | An attack that tricks a logged-in user's browser into taking actions |
| **CORS** | Rules about which other websites may talk to your server |
| **HTTPS** | Encrypted connection (the padlock in the browser) |
| **CDN** | A network of servers worldwide that delivers your site faster |
| **DNS** | The internet's address book, linking domain names to servers |
| **Webhook** | An automatic message one service sends another when something happens (e.g. "payment received") |
| **SRI** (Subresource Integrity) | A fingerprint check that stops a tampered third-party script from running |
| **UUID** | A long random ID like `3f2a…`, impossible to guess |
| **Storage bucket** | Cloud file storage; should be private unless files are meant to be public |
| **Background job** | A task that runs separately so users don't have to wait |
| **Cache** | A stored copy of data for faster repeat access |
| **Load test** | Simulating many users at once to find breaking points |
| **OSINT** | Open-source intelligence: information gathered from public sources |
| **Device fingerprinting** | Recognising a device from its browser and system characteristics |
| **Session replay** | Recording visitors' clicks and scrolling to replay later; needs consent in many places |

## Legal

| Term | Meaning |
|---|---|
| **GDPR** | The EU's data-protection law; applies to anyone with EU users |
| **CCPA** | California's privacy law |
| **COPPA** | US law protecting the data of children under 13 |
| **CAN-SPAM** | US law on marketing emails (unsubscribe link, postal address) |
| **CIPA** | California's anti-wiretapping law, used against session replay and chat tracking |
| **FTC** | The US consumer-protection authority |
| **DMCA agent** | The contact registered with the US Copyright Office for copyright complaints |
| **ADA** | US disability law, applied to websites in lawsuits |
| **European Accessibility Act** | EU law requiring many digital products and services to be accessible (since June 2025) |
| **Terms of service** | The rules for using your product, and your legal protection |
| **Data inventory** | A list of all personal data your product collects and where it goes |
