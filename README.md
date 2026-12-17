# Web Design Playbook

A practical, fact-checked playbook for designing, building and launching websites, plus a demo dashboard that puts every rule into practice.

It has two parts:

| Folder | What it is |
|---|---|
| [`design-knowledge/`](design-knowledge/) | The playbook: 12 chapters on visual design, UX and motion, performance, effects, tools, AI workflows, SEO, security, legal and client work, plus rule files written for AI coding tools. |
| [`dashboard/`](dashboard/) | **Northfold**, a studio dashboard built with those rules. It's one HTML file with no libraries, no build step and no backend, and all its data is fictional. |

## Quick start

No install needed.

- **Read the playbook:** open `design-knowledge/guide.html` in a browser. It has search, dark mode and checklists that remember your ticks.
- **Try the dashboard:** open `dashboard/index.html` in a browser.

## The playbook

| # | Chapter | What's inside |
|---|---|---|
| 01 | [Visual & UI Design](design-knowledge/01-visual-ui-design.md) | Color, shapes, type sizes, depth, layout, with copy-paste CSS |
| 02 | [UX, Interaction & Motion](design-knowledge/02-ux-interaction-motion.md) | How interfaces should react; 10 micro-interactions |
| 03 | [Making Sites Feel Fast](design-knowledge/03-performance.md) | Techniques for speed people can feel |
| 04 | [Premium Effects & 3D](design-knowledge/04-premium-effects-3d.md) | High-end effects and step-by-step recipes |
| 05 | [Tools, Libraries & Inspiration](design-knowledge/05-resources-libraries.md) | Component libraries, icons and references, with costs labeled |
| 06 | [Designing with AI](design-knowledge/06-ai-design-workflow.md) | Working with AI coding tools |
| 07 | [Launch & SEO Checklist](design-knowledge/07-launch-seo-checklist.md) | Search visibility, conversion, polish, after launch |
| 08 | [Security & Reliability](design-knowledge/08-security-reliability.md) | From must-haves to advanced protections |
| 09 | [Legal & Compliance](design-knowledge/09-legal-compliance.md) | Privacy, terms, common traps, accessibility |
| 10 | [Business & Clients](design-knowledge/10-business-clients.md) | Client system, pricing, portfolio ideas |
| 11 | [Spotting Marketing Traps](design-knowledge/11-marketing-traps.md) | Telling real tools from disguised ads |
| 12 | [Glossary](design-knowledge/12-glossary.md) | Every technical term in plain words |

### Use it with an AI coding assistant

The [`design-knowledge/agent-rules/`](design-knowledge/agent-rules/) folder holds two short files that AI tools can follow:

- **`DESIGN_RULES.md`**: visual, motion, performance and accessibility rules for every interface.
- **`SHIP_CHECKLIST.md`**: SEO, polish, security, reliability and legal checks before launch.

Copy them into your project and tell your assistant to use them. For Claude Code, add this to the project's `CLAUDE.md`:

```
Follow @DESIGN_RULES.md for all UI work.
Before calling anything "done" or "ready to ship", audit against @SHIP_CHECKLIST.md.
```

### Rebuild the HTML guide

The `.md` files are the source. After editing them, run this (it needs only Python 3):

```bash
python design-knowledge/build_guide.py
```

## The dashboard

Northfold is a made-up web studio's dashboard. It shows the playbook's rules working together in one file.

**Sections:**
- Overview, Inbox, Tasks, Calendar and Team
- Projects, Clients, Invoices and Time tracking
- Analytics, Site health and Preferences

**Features:**
- Command palette (Ctrl/Cmd + K), notifications and global search (`/`)
- Optimistic saves with undo, and a "simulate failed saves" switch to see rollback
- Virtualized list of 1,100+ invoices; drag-and-drop project board
- Styled dropdowns, origin-aware menus, hold-to-confirm and other micro-interactions
- Light and dark themes in OKLCH colors, phone layouts, keyboard support and reduced-motion support
- **Playbook overlay** (Preferences): labels each element with the rule it demonstrates

Your changes are saved only in your own browser (`localStorage`), and Preferences can reset everything.

## Good to know

- Tool prices and features change, so check the official site before relying on one.
- The legal chapter is a practical checklist, **not legal advice**.
- Everything in the dashboard, including Northfold Studio and its clients, is fictional.
