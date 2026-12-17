# 02 · UX, Interaction & Motion

> **What this chapter is for:** making a site *feel* good to use. This covers how it reacts when people click, scroll and wait. Small, well-chosen movements make an interface feel solid and alive. Too much movement makes it tiring.

## Core principles

- **Respond within 0.4 seconds.** Known as the *Doherty threshold*: people stay focused when the system reacts in under about 400 milliseconds. If real work takes longer, show something right away, like a pressed state, a loading skeleton or a progress bar.
- **Animate rarely used things more, and frequently used things less.** A celebration when someone finishes onboarding is lovely. A bouncy animation on a button they press 50 times a day gets annoying.
- **Confirm success with a small pulse, not just text.** A quick scale-up or glow on "Saved" makes people *feel* it worked, so they don't wonder whether it went through.
- **Expand things in place instead of swapping screens.** When a card opens into a detail view, let the card itself grow so the eye can follow it.
- **Add a little stretch at scroll edges.** Content that resists and bounces back ("rubber-banding") feels physical. A hard stop feels broken.
- **Reveal important content with a mask.** A shape that wipes open feels like a real entrance; a plain fade-in feels flat.
- **Blur icons when they swap.** When one icon changes into another (menu to close), briefly blur the outgoing one with `filter: blur(4px)` while crossfading. It reads as a smooth morph instead of a glitch.
- **Respect people who turn motion off.** Some users get dizzy from animation and set "reduce motion" on their device. Check `prefers-reduced-motion` and tone animations down for them.

## 10 polished micro-interactions

Ask your developer or AI tool for these by name:

| Pattern | What it does |
|---|---|
| **Toggle squash** | The switch knob stretches as it slides, then lands round again |
| **Hold to confirm** | Dangerous actions (delete) need a press-and-hold; let go early and the fill drains back |
| **Magnetic button** | The button leans slightly toward the cursor when it gets close |
| **Tab pill glide** | The highlight behind the active tab slides over: front edge first, back edge catching up |
| **Skeleton handoff** | The shimmering placeholder smoothly turns into the real content, with no hard swap |
| **Button → progress bar** | After clicking, the button itself becomes the progress bar, then turns back |
| **Origin-aware menu** | Dropdowns grow out of the button you clicked, not from nowhere |
| **Search expand** | A search icon unrolls into a full search field |
| **Velocity tilt** | A dragged item tilts depending on how fast you drag it |
| **Liquid like button** | The heart fills like a glass of liquid, sloshes, then settles |

## Motion tools & learning resources

| Resource | What it is | Cost |
|---|---|---|
| **[Design Motion Principles](https://github.com/kylezantos/design-motion-principles)** | An AI skill that adds sensible timing and easing to generated interfaces. Based on the published work of well-known motion designers | Free, open source |
| **[GSAP](https://gsap.com)** | The industry-standard JavaScript animation library: timelines, scroll-linked animation (ScrollTrigger) | Free, including all plugins, since 2025 |
| **[Motion](https://motion.dev)** | Animation library for React and plain JavaScript | Free (optional paid extras) |
| **[Prompt Motion](https://prompt-motion.com)** | A gallery of motion-graphics videos, each shown with the AI prompt that made it | Free to browse |
| **[EyeCandy](https://eyecannndy.com)** | A library of film and video-editing techniques (slit-scan, glitch, morphing…) with GIF examples. Use it to learn the *name* of an effect so you can ask for it precisely | Free to browse |

**Recipe: auto-playing card slider (GSAP).** Cards advance on their own, the active card grows slightly, and a progress bar under the cards shows the timing. It's a simple, premium-feeling hero section.
