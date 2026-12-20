---
name: slop-test
description: Check a finished web page, dashboard screen or rendered video frame for the tells of generated design (purple gradients, eyebrows, icon-card grids, invented metrics, fake form success, missing focus, contrast and reduced-motion failures) before calling it done. Use before shipping a page or a visible UI change, when Kurt asks for a slop test or design QA, or when reviewing frames from the video editor. Not for planning or code-only changes.
---

# Slop test

Kurt's own wrapper. The two reference files are copied unmodified:

- `references/gates.md` from https://github.com/Nutlope/hallmark (`skills/hallmark/references/gates.md`) @ `04977e15f3dfd6ee4b74c887dac3eb52665d6c92`, MIT (`LICENSE-hallmark`).
- `references/operate.md` from https://github.com/pbakaus/impeccable (`.claude/skills/impeccable/reference/operate.md`) @ `ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f`, Apache-2.0 (`LICENSE-impeccable`).

## How to run it

1. Look at the rendered output first (screenshot the page at 1280 and 375 wide, or render the video frames). Source alone is not a check.
2. Pick the surface, then walk the gates in `gates.md` § 4 that apply to it, and § 5 Finish checks.
   - **Marketing or freelance page:** all of § 4.
   - **Dashboard or app screen:** read `operate.md` first. Skip the landing-page gates (6, 8, 9, 44a to 44c, 58, 59, 77 to 79, 83, 85). Keep colour, type, chrome and copy, motion, and assets and access.
   - **Video frame:** colour (2a, 7, 22, 23, 29, 74), type (1, 25, 38, 55, 64, 67, 75), copy (19), 30a, 40, 41, 46a, 47a, 80 to 82. The web motion and focus gates do not apply.
3. Report findings in the reply as one list: gate number, where, the fix. Tiers are severity: **Floor** = fix it; **Reflex** = fix it or give a one-line reason; **Finish** = mention it.

## What to ignore in gates.md

It was written for Hallmark's full workflow, which is not installed here. Skip the CSS stamp (gate 20), waiver comments (§ 2), the pre-emit critique stamp (§ 3), `sloplint.mjs`, `theme.mjs`, `.hallmark/log.json` (gates 8 and 32's log comparison), `data-slot` and library-photo rules (68, 81, the credit half of 76) and the § 6 reviews. Don't fetch or run any Hallmark script. `operate.md` mentions impeccable's SKILL.md and craft-floor.md; they are not installed either.

## Precedence

The project's `DESIGN.md` and existing style, then Kurt's words, then these gates. Hallmark's house rules (54 eyebrows, 58 word budget, 63 middle dots, 67 tracked caps, the em-dash ban in 19) are one designer's taste: on an existing project, flag them, don't rewrite unasked. Ponytail still sets the scope of any fix.
