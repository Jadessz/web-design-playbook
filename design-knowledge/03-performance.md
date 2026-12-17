# 03 · Making Sites Feel Fast

> **What this chapter is for:** speed that people *feel*. A site doesn't have to be faster on paper to seem fast. Most of these tricks change what people see while they wait. They're ordered from basic to advanced.

## 10 techniques

| # | Technique | In plain words | Why it works |
|---|---|---|---|
| 1 | **Skeleton loaders instead of spinners** | Show gray blocks in the shape of the content that's coming | People see progress, and the wait feels shorter |
| 2 | **Optimistic updates** | When someone likes or sends something, show it as done immediately and save it in the background | The app feels instant; you only show an error if saving actually fails |
| 3 | **Show cached data first** | Open on what the person saw last time, then quietly refresh | No blank screen on return visits |
| 4 | **Blurred image placeholders** | Show a tiny blurred version of each image until the real one loads | Nothing "pops in" and shifts the layout |
| 5 | **Debounce search + cancel old requests** | Wait until the user pauses typing before searching, and throw away outdated results | Old results never overwrite newer ones |
| 6 | **Virtualize long lists** | Only draw the rows that are actually on screen | A list of 1,000 items scrolls as smoothly as 10 |
| 7 | **Modern image formats at the right size** | Serve AVIF/WebP, and give phones smaller images than desktops (`srcset`) | Much less data to download |
| 8 | **Prefetch on hover** | Start loading the next page when the cursor hovers over a link (or a finger touches it) | The page is often ready before the click lands |
| 9 | **Preload fonts + a matching fallback** | Load key fonts early, and size the backup font to match (`size-adjust`) | Text doesn't jump when the real font arrives |
| 10 | **React on press for menus and tabs** | Open menus and tabs on `pointerdown` (when the finger or mouse goes down) instead of on release | Feels snappier. Keep normal `click` for buttons that submit or delete, so a slip of the finger doesn't trigger them |

## When real traffic arrives

- **Cache repeated requests.** If many people ask for the same data, store the answer for a short time instead of recalculating it (tools like Redis do this).
- **Move slow work to the background.** Sending emails, calling AI models and processing PDFs shouldn't make the user wait. Queue them as background jobs.
- **Load-test before launch.** Simulate many users at once to see what breaks. Also practise restoring a backup *before* you need it.
- **Keep the JavaScript small** and don't ship *source maps* (files that reveal your original code) to the live site.
