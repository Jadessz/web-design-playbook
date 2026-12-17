# Web Design Playbook

My personal reference for designing, building and launching websites: visual rules, interaction patterns, performance, tools, and the launch, security and legal checklists. Everything was fact-checked in December 2026.

**To read it:** open [`guide.html`](guide.html) in any browser. It's the polished version of everything below, with search, dark mode and checklists that remember your ticks.

## Contents

| # | Chapter | What's inside |
|---|---|---|
| 01 | [Visual & UI Design](01-visual-ui-design.md) | Color, shapes, text sizes, depth, layout, plus copy-paste CSS |
| 02 | [UX, Interaction & Motion](02-ux-interaction-motion.md) | How interfaces should react; 10 polished micro-interactions |
| 03 | [Making Sites Feel Fast](03-performance.md) | 10 techniques for speed people can feel |
| 04 | [Premium Effects & 3D](04-premium-effects-3d.md) | Award-level effects and step-by-step recipes |
| 05 | [Tools, Libraries & Inspiration](05-resources-libraries.md) | Component libraries, icons, references, with costs labeled |
| 06 | [Designing with AI](06-ai-design-workflow.md) | Claude Code skills, connectors and settings |
| 07 | [Launch & SEO Checklist](07-launch-seo-checklist.md) | Search visibility, conversion, polish, after-launch |
| 08 | [Security & Reliability](08-security-reliability.md) | From must-haves to advanced protections |
| 09 | [Legal & Compliance](09-legal-compliance.md) | Privacy, terms, common legal traps, accessibility |
| 10 | [Business & Clients](10-business-clients.md) | Client system, pricing, portfolio ideas |
| 11 | [Spotting Marketing Traps](11-marketing-traps.md) | How to tell real tools from disguised ads |
| 12 | [Glossary](12-glossary.md) | Every technical term explained in plain words |

## Using this in a new project

The [`agent-rules/`](agent-rules/) folder holds short rule files written for AI coding tools:

- **`DESIGN_RULES.md`**: visual, motion, performance and accessibility rules for every interface.
- **`SHIP_CHECKLIST.md`**: SEO, polish, security, reliability and legal checks before launch.

To use them:
1. Copy both files into the new project's main folder.
2. Add these lines to that project's `CLAUDE.md`:
   ```
   Follow @DESIGN_RULES.md for all UI work.
   Before calling anything "done" or "ready to ship", audit against @SHIP_CHECKLIST.md.
   ```
3. Or simply tell Claude: *"Read DESIGN_RULES.md and apply it to this page."*

## Updating the guide

The `.md` files are the master copy. After editing any of them, rebuild the HTML guide:

```powershell
python "design-knowledge\build_guide.py"
```

It needs only Python 3, nothing else.

## Good to know

- Prices and features of tools change. Check the official site before you rely on one.
- The legal chapter is a practical checklist, **not legal advice**.
- Before installing any tool or AI skill, run through the checklist in [chapter 11](11-marketing-traps.md).
