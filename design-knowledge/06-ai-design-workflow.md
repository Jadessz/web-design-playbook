# 06 · Designing with AI (Claude Code & similar tools)

> **What this chapter is for:** getting AI coding tools to produce design that doesn't look generic. The tools below are **free and open source** unless marked otherwise. Before installing any of them, read [11 · Spotting Marketing Traps](11-marketing-traps.md), especially the part about installing from the official source only.
>
> **Quick vocabulary** (more in the [Glossary](12-glossary.md)):
> - **Skill:** a set of written instructions an AI agent loads when it's relevant, like a specialist's handbook.
> - **Plugin:** a bundle of skills and tools you install in one go.
> - **MCP:** a standard way to connect an AI tool to outside services (a component library, a browser, a database).

## The core idea

AI tools aren't bad at design. They lack **taste and references**, so they fall back to safe, average choices. Instead of "make it better":
1. **Give it a design system:** your colors, fonts and spacing in a file. It can come from a skill, from your brand, or be extracted from a site you admire.
2. **Give it 2–3 concrete references** and say exactly what you like about each.
3. **Give it eyes:** let it open the page in a real browser, take screenshots and check its own work.

## Design skills

| Skill | What it does |
|---|---|
| **[Impeccable](https://impeccable.style)** | One skill with about 23 commands (`/impeccable audit`, `polish`, `critique`…) that catch common "AI-looking" design mistakes. Builds on Anthropic's own frontend-design skill |
| **[Taste Skill](https://github.com/Leonxlnx/taste-skill)** | "Anti-slop" rules for layout, typography, motion and spacing, so results look less templated |
| **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** | A searchable database of UI styles, color palettes, font pairings and UX rules the AI can draw from |
| **[Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md)** | A collection of design-system files describing real brands' styles, for AI tools to follow |
| **[SkillUI](https://www.npmjs.com/package/skillui)** | Point it at a website and it extracts the colors, fonts and spacing into a folder Claude can read. It doesn't use AI itself. ⚠️ Use it to learn a style, not to copy someone's site |
| **[Design Motion Principles](https://github.com/kylezantos/design-motion-principles)** | Adds sensible timing and easing to animations |
| **Frontend Design** (by Anthropic) | Anthropic's official skill for better fonts, colors and layouts. Available in Claude's official skills |
| **[Web Design Guidelines](https://github.com/vercel-labs/agent-skills)** (by Vercel) | Checks finished code against 100+ rules for accessibility, performance and UX before you publish |

## Connectors (MCPs) and helper tools

| Tool | What it does | Cost |
|---|---|---|
| **shadcn MCP** | Lets the AI pull official shadcn/ui components instead of inventing its own | Free |
| **21st.dev MCP** (formerly "Magic MCP") | Lets the AI pull components from 21st.dev | Small free allowance, then paid |
| **Playwright / Chrome DevTools MCP** | Lets the AI open a real browser, take screenshots and spot errors | Free |
| **[Context7](https://context7.com)** | Gives the AI up-to-date library documentation, so it doesn't use outdated code | Free tier |
| **[screenshot-to-code](https://github.com/abi/screenshot-to-code)** | Turns a screenshot into working code; good for recreating a layout you sketched | Free, open source (needs your own AI key; hosted version is paid) |
| **[Strix](https://github.com/usestrix/strix)** | An AI security tester that attacks your app to find holes, then reports how to fix them. ⚠️ Only run it on apps you own | Free, open source (paid cloud version exists) |

## General-purpose skill packs (popular, open source)

| Pack | What it does |
|---|---|
| **[Superpowers](https://github.com/obra/superpowers)** | Makes the AI plan, write tests and debug methodically before writing code. In Claude Code's official plugin marketplace |
| **[Matt Pocock's skills](https://github.com/mattpocock/skills)** | A set of real-world engineering workflows (test-driven development, planning, issue triage) |
| **[Karpathy guidelines](https://github.com/forrestchang/andrej-karpathy-skills)** | One short CLAUDE.md with four rules: think before coding, keep it simple, make small precise changes, work toward a clear goal. A community project, not by Karpathy himself |
| **[Agent Skills](https://github.com/addyosmani/agent-skills)** | 24 skills covering the full cycle: spec, plan, build, test, review, ship |
| **[Ponytail](https://github.com/DietrichGebert/ponytail)** | Pushes the AI to write the *least* code that works, without skipping security or error handling |
| **[Graphify](https://github.com/safishamsi/graphify)** | Maps your codebase into a searchable graph so the AI finds things faster. Note: documents and images get sent to the AI service for analysis |
| **[Caveman](https://github.com/JuliusBrussee/caveman)** | Makes the AI answer very tersely to save tokens. The project's own measured savings are far smaller than the viral claims |
| **[claude-mem](https://github.com/thedotmack/claude-mem)** | Gives Claude Code memory between sessions, stored locally on your computer |

## Practical settings & tips

- **Remove the "Co-Authored-By: Claude" line from commits.** In Claude Code's `settings.json`, set:
  ```json
  { "attribution": { "commit": "", "pr": "" } }
  ```
  (The older `includeCoAuthoredBy` setting is deprecated.)
- **Privacy in the Claude app:** under *Settings → Privacy*, decide whether your chats may be used to improve the models.
- **Connect your everyday apps** (connectors) and add skills, so Claude can work with your real files and tools.
- **Image prompts:** naming a specific illustration style ("x-ray view", "blueprint", "cutaway", "anatomy chart") together with an uploaded photo gives far more striking results than "make it cool".
- **Videos from code:** [Remotion](https://remotion.dev) builds videos with React code, and AI tools can write it for you. It's free for individuals and teams of up to 3; bigger companies need a license.
- **Automation:** [n8n](https://n8n.io) (free to self-host) connects an AI model to apps like WhatsApp or email, for example a customer-service assistant that answers around the clock.
