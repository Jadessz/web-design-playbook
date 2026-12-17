# 11 · Spotting Marketing Traps

> **What this chapter is for:** a lot of "free tool" and "must-have" content online is advertising in disguise. Everything in this guide was checked against these warning signs, and anything that failed was removed. Use this chapter to judge new tools yourself.

## Warning signs

| Sign | What's really going on | What to do |
|---|---|---|
| **"Comment WORD and I'll send you the link"** | A growth trick: comments boost the post's reach, and the DM often leads to a newsletter, course or paid product | Search the tool's name yourself and go straight to its official site or GitHub |
| **"#ad", "Paid partnership", "#brandpartner"** | The post is paid advertising, even when it's presented as a tip | Treat the recommendation as an ad, not a review |
| **"Free unlimited AI" websites** | Often collect your data, push paid upgrades, or are simply unreliable | Avoid them; use the official tools from known companies |
| **"Free" libraries whose best demos are "Pro"** | Freemium model: the free version is real, but marketing shows off the paid parts | Check which components are actually free before you plan around them |
| **Huge GitHub star counts** | Stars measure popularity, not quality, and they can be bought | Check instead: recent updates, open issues, a clear license, and who maintains it |
| **"Never hit a rate limit" / "free tokens" proxies** | Software that routes your AI requests and keys through someone else's system, or juggles many free accounts. It can break the AI provider's terms and puts your keys at risk | Don't route your keys or code through tools you can't fully trust |
| **Copycat repositories** | Popular projects attract copies and forks, and some contain malware | Install only from the official repository or package linked from the project's own site |
| **Courses, "fellowships", "secret prompts"** | Usually the real product being sold, with the free tip as bait | The official documentation is usually better, and free |
| **Big legal fines in scary videos** | Numbers are often exaggerated or out of date. Rules also get struck down: the US "click-to-cancel" rule, for example | Check the official source (see [09](09-legal-compliance.md) for checked figures) |

## Before installing any tool or AI skill

1. **Find the official source.** Get it from the project's own website or its main GitHub organization, not a link in a comment or DM.
2. **Check it's alive:** recent commits or releases, and maintainers who answer issues.
3. **Check the license:** MIT, Apache or BSD mean free use, including commercial. Watch for "free for personal use only".
4. **Check what it can access.** AI skills and plugins can run scripts and read your files. Skim the instructions and scripts before installing.
5. **Check where your data goes.** Does it send your code, files or keys to an outside service?
6. **Start in a test project**, not in a client's live codebase.

## Tools reviewed for this playbook

| Status | Items |
|---|---|
| ✅ **Kept, free / open source** | shadcn/ui, Cult UI, componentry, coss ui, daisyUI, GSAP, Motion, Anime.js, Three.js, Lucide, unDraw, Open Peeps, uicolors, public-apis, Scrapling, World Monitor, Impeccable, Taste Skill, UI UX Pro Max, Awesome DESIGN.md, SkillUI, Design Motion Principles, Superpowers, Matt Pocock's skills, Karpathy guidelines, Agent Skills, Ponytail, Graphify, Caveman, claude-mem, screenshot-to-code, Strix, Remotion (free for small teams), n8n |
| ✅ **Kept, with the paid part labeled** | React Bits, Aceternity UI, Magic UI, Skiper UI, 21st.dev and its MCP, Refero, Context7, bolt.new, Termly, iubenda |
| ✏️ **Corrected** | "Click-to-cancel" (struck down in 2025, but state and EU rules still apply) · Google Fonts case (€100 *damages*, not a fine) · `llms.txt` (optional, not an SEO requirement) · "Particles" (part of coss ui, formerly Origin UI) · EyeCandy (a film-technique library) · "React on pointerdown saves 100 ms" (unproven, so softened) · Claude commit setting (now `attribution`) |
| ❌ **Rejected** | A paid UI asset pack advertised as a "free tip" · Paid AI courses · An AI-gateway "free tokens" proxy (OmniRoute and similar) · Tools that couldn't be verified (an unnamed site cloner, an "app to iOS" converter, several prompt and pattern sites) · A sponsored AI-agent platform · "Free unlimited AI generator" sites |
