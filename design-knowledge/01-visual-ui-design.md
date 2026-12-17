# 01 · Visual & UI Design

> **What this chapter is for:** making a site *look* deliberate and professional. These rules cover color, shapes, text sizes and depth. Every rule has a short "why", so you can judge when to break it.

## Color

- **Build your palette in OKLCH instead of HSL or hex.**
  OKLCH is a way of writing colors where the *lightness* number matches how bright the color actually looks to people. In HSL, yellow and blue at "50% lightness" look completely different. In OKLCH they look equally bright. This makes even shade scales and accessible contrast much easier. All modern browsers support it.
- **Blend gradients in OKLCH too.** Write `linear-gradient(90deg in oklch, blue, orange)`.
  *Why:* normal gradients often pass through a muddy gray in the middle. OKLCH keeps them vivid.
- **Have one "signal" color, and use it only for things people can click or tap.**
  Everything else stays neutral: background, text, borders. When the signal color appears, people instantly know "I can press this". If visitors can't tell what to tap, this is usually the fix.
- **Pick your brand color on purpose.** AI tools fall back to the same few defaults, like soft green or purple-to-blue gradients. These make a site look generic, so choose a color that fits the brand.
- **Generate a full shade scale from one brand color.** Use [uicolors.app](https://uicolors.app) (free). Give it one color and it creates the 50 to 950 shades Tailwind uses, with a live preview.

## Shapes & borders

- **Nested corners: inner radius = outer radius − padding.**
  If a card has 24px rounded corners and 8px padding, the element inside should have 16px corners. If they don't match, the curves look "off" even when people can't say why.
- **Make borders semi-transparent instead of a solid gray.** Use `1px solid rgb(0 0 0 / 0.12)`.
  *Why:* a see-through border looks right on any background: white, tinted cards, even photos.
- **Match icon line thickness to the text next to it.** Thin icons next to bold text (or the reverse) look mismatched.

## Text sizes & hierarchy

- **Skip the middle sizes.** Make one thing big, keep everything else small, and leave little in between. Pages that "feel default" usually have too many similar text sizes, so nothing stands out.
- **Stage the focus.** If everything is loud, nothing is. When something needs attention, make the rest of the page quieter, for example by dimming it.
- **One main heading (H1) per page.** This helps both readers and search engines (see [07](07-launch-seo-checklist.md)).

## Depth & layering

- **Design in three layers:** big text or imagery at the back, your main subject in the middle, buttons and controls on top. Letting the layers overlap creates depth, and the page stops looking flat.
- **In dark mode, raise surfaces by making them lighter, not with shadows.** Shadows barely show on dark backgrounds, so a card that "floats" should be a slightly lighter gray than what's behind it.
- **Product photos on white backgrounds:** on a colored section, add `mix-blend-mode: multiply` to the image. The white disappears and the product appears to sit on the color.

## Layout

- **Full-screen sections: use `100dvh`, not `100vh`.** On phones, `100vh` ignores the browser's collapsing address bar, so content gets cut off. `dvh` ("dynamic viewport height") adjusts as the bar moves.
- **Fade the edges of sideways-scrolling rows (carousels)** instead of cutting them off hard. This tells people "there's more, keep scrolling":
  `mask: linear-gradient(90deg, transparent, black 15% 85%, transparent);`
- **Make important buttons big and close (Fitts's law).** The bigger and nearer a target is, the faster and easier it is to hit. Put primary actions within easy reach of the thumb or cursor.
- **Offer fewer choices (Hick's law).** Every extra option makes people slower to decide. Trim menus and keep only what matters.

## Copy-paste CSS

```css
/* Brand color and gradient in OKLCH */
:root { --brand: oklch(0.62 0.19 255); --brand-soft: oklch(0.92 0.05 255); }
.hero { background: linear-gradient(135deg in oklch, var(--brand), oklch(0.7 0.18 40)); }

/* See-through borders that work on any surface */
.card { border: 1px solid rgb(0 0 0 / 0.12); }
.dark .card { border-color: rgb(255 255 255 / 0.10); background: oklch(0.24 0 0); }

/* Nested corners: inner = outer - padding */
.outer { --r: 24px; --p: 8px; border-radius: var(--r); padding: var(--p); }
.outer > .inner { border-radius: calc(var(--r) - var(--p)); }

/* Carousel with faded edges */
.carousel { mask: linear-gradient(90deg, transparent, black 15% 85%, transparent); }

/* Full-height section that works on phones */
.section { min-height: 100dvh; }

/* Product photo with a white background, placed on a colored section */
.product-shot { mix-blend-mode: multiply; }
```
