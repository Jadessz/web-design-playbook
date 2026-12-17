# 04 · Premium Effects, 3D & Scroll Experiences

> **What this chapter is for:** what separates a basic site from one clients pay a lot for. The difference is rarely more pages. It's **experience**: interaction, custom animation and storytelling, and a journey through the page that feels seamless. Use these effects sparingly: one memorable moment beats ten gimmicks.

## Effect catalogue

These are effects seen on award-winning sites. Use the names when briefing a developer or an AI tool.

| Effect | What the visitor sees |
|---|---|
| **Liquid cursor reveal** | Moving the cursor creates a fluid ripple that reveals a second image underneath |
| **3D page fly-through** | As you scroll, the whole page tilts back into a 3D space |
| **Physics objects** | Objects on the page can be pushed around by the cursor, with realistic momentum |
| **Particle disintegration** | A 3D model made of thousands of particles scatters as the cursor passes and then reforms |
| **Genie scroll** | Cards squeeze while scrolling (like the macOS Genie effect) and snap back when you stop |
| **3D product flip** | Scrolling spins a 3D product and changes its label halfway through |
| **Hyperspace tunnel** | Scrolling flies you down a tunnel lined with images, stretching at speed |
| **Path reveal** | The homepage is hidden under a mask that grows from a thin line to full screen |
| **Cylinder carousel** | Cards are wrapped around a giant, tilted 3D cylinder |

**Sites worth studying:** [lusion.co](https://lusion.co) · [igloo.inc](https://igloo.inc) · [landonorris.com](https://landonorris.com) · [jhey.dev](https://jhey.dev) · [metalab.com](https://metalab.com) · [offbrand.studio](https://offbrand.studio) · Shopify Editions (Shopify's twice-yearly product launch pages)

## Recipe 1: Apple-style scroll animation (no 3D skills needed)

This is the effect where a product turns or assembles itself as you scroll.
1. In **[Google Flow](https://labs.google/fx/tools/flow)** (Google's AI video tool), create two images: the product at the **start** and at the **end** of the movement.
2. Use Flow's **Frames to Video** feature: add the start and end images, describe the movement, and let it generate the clip in between. The start and end are reliable; check that the middle looks smooth.
3. Convert the video into individual images at about **30 frames per second**. Free tools like ezgif's "video to image sequence" do this.
4. Ask your AI coding tool: *"Build a scroll-linked image sequence on a `<canvas>`, so the animation plays frame by frame as the user scrolls."*

## Recipe 2: interactive 3D scroll site

1. Get a 3D model from **[Sketchfab](https://sketchfab.com)**. Many are free, but **check each model's license** before using it commercially.
2. Display it with **[Three.js](https://threejs.org)** (free 3D library for the web).
3. Tie the movement to scrolling with **[GSAP ScrollTrigger](https://gsap.com/scroll/)** (free).
4. Have your AI coding tool connect the three.

## Recipe 3: AI-generated motion graphics for content

1. Show Claude a reference video in the style you want, and ask it to write a detailed video-generation prompt.
2. Paste that prompt into Google Flow (which uses Google's Veo video models). The more detailed the prompt, the better the result.

## The difference between a cheap and an expensive site

Expensive sites invest in:
1. **Interaction:** the site responds to the visitor
2. **Custom animation:** nothing feels like a template
3. **Storytelling:** the page leads you through a narrative
4. **A seamless journey:** no jarring jumps between sections or pages
