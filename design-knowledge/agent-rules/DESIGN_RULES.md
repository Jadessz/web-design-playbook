# Design rules for AI-built UI

Copy this file into a new project and reference it from `CLAUDE.md` (e.g. `See design-rules: @DESIGN_RULES.md`), or paste its contents directly. Apply these rules to every UI you generate.

## Visual
- Build palettes in OKLCH. Interpolate gradients in OKLCH: `linear-gradient(<angle> in oklch, …)`.
- One signal color that only means "interactive / tap this". Everything else is neutral.
- Never use a default-looking palette (e.g. generic light green or the default purple gradient). Choose the brand color on purpose.
- Borders use alpha, not solid hex: `rgb(0 0 0 / 0.12)` (light), `rgb(255 255 255 / 0.10)` (dark).
- Nested radius: inner radius = outer radius − padding.
- Icon stroke weight matches the adjacent text weight.
- Type scale: one very large element, the rest small. Avoid many similar mid sizes. Exactly one H1 per page.
- Depth through layering: background type → subject → controls on top, overlapping.
- Dark mode: elevate with lighter surfaces, not shadows.
- Product photos on white backgrounds over colored sections: `mix-blend-mode: multiply`.
- Full-height sections: `100dvh`, never `100vh`.
- Carousels fade at the edges: `mask: linear-gradient(90deg, transparent, black 15% 85%, transparent)`.

## Interaction & motion
- Respond to every input within 400ms (show a pressed/loading state immediately). Menus and tabs may open on `pointerdown`; submit/delete buttons stay on `click`.
- Confirm success with a small pulse, not just text.
- Expand elements in place instead of swapping them; menus grow from their trigger (origin-aware).
- Icon swaps crossfade with `filter: blur(4px)` on the outgoing icon.
- Scroll/drag past bounds rubber-bands; never hard-stops.
- Entrances use mask reveals rather than plain fades for hero content.
- Frequently used controls animate less; rare moments animate more.
- Destructive actions use hold-to-confirm.
- Dim non-focused content when something needs attention (stage the focus).
- Keep menus short (Hick's law); make primary targets big and close (Fitts's law).
- Respect `prefers-reduced-motion`.

## Perceived performance
- Skeletons, not spinners; the skeleton shimmer hands off into the real content.
- Optimistic updates for likes, sends and toggles.
- Show cached data first, refresh in the background.
- Blur placeholders for images; serve AVIF/WebP with correct `srcset` sizes.
- Debounce search and abort stale requests.
- Virtualize lists longer than about 100 rows.
- Prefetch on hover/touchstart.
- Preload key fonts and use a size-matched fallback (`size-adjust`) to avoid layout shift.

## States & copy
- Every async view has loading, empty, error and success states.
- Forms never fail silently: inline error messages plus a success message or thank-you page.
- No placeholder text, dead links or unused nav items in shipped UI.

## Accessibility
- Visible keyboard focus, full keyboard navigation, labelled controls, alt text on all images.
- WCAG AA contrast (check OKLCH lightness).

## Workflow
- Before building, pick a design system and 2–3 named references; state what to borrow from each.
- After building, open the result in a real browser (Playwright/DevTools), screenshot it, and fix issues before reporting done.
