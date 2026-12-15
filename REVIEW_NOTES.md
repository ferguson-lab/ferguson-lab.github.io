# Review notes — site refresh (`site-refresh` branch)

**Date:** 2026-12-15
**Base:** `main` @ `e457fe9` ("Completed Wedge Gravitational Billiard Tutorial.", production snapshot 2026-12-14)
**Status:** Local review branch only. Not pushed, no pull request opened, production unchanged.
The agent has no GitHub credential (see `DEPLOYMENT_PLAN.md` in task `t_c9cc7471`), so the
branch and a `git bundle` are delivered for the owner to push or review.

**Variant note (`site-refresh-legacy-safe`):** this branch is `site-refresh` (commit
`d58323f`) plus one commit that keeps the five legacy demos (`FCS.html`,
`monte_carlo.html`, `wedge_v2.html`, `wedge_v3.html`, `wedge_v4.html`) at their original
public root URLs so no existing link breaks on the first deploy. They stay **unlinked**
from the new homepage and gallery; nothing else differs. Pick this branch if the old
URLs should keep working; pick `site-refresh` if they should be retired (their URLs then
return 404).

## What this branch changes

| Area | What changed |
|---|---|
| Homepage (`index.html`) | Replaced the flat link list with the drafted hero, a five-card "Try a simulation" band, "What we study", and People/Publications/Contact strip |
| Navigation | Six shared items (Home, Research, Simulations, People, Publications, Contact) with a prominent Simulations button; wrapped on mobile rather than hidden behind a hamburger |
| New pages | `research/`, `simulations/` (gallery with topic/level filters), five `simulations/<slug>/` pages, `people/`, `publications/`, `contact/`, custom `404.html` |
| Simulation pages | Each of the five ready demos gets: short explanation, embedded live demo (same files, iframe), controls list, model and assumptions, limitations block, attribution/source/licence note, related demos, "Open full screen" link |
| Thumbnails | Screenshots of the five demos in `assets/img/` used on homepage and gallery cards |
| Shared shell | `assets/css/site.css`, `assets/js/site.js` (gallery filter only; all cards visible without JS), `assets/favicon.svg` |
| Legacy demos (variant) | The five blocked demos stay at their original root URLs, unlinked from the new pages; `_blocked/` staging is not used on this branch |
| Maintainer docs | `README.md` (edit pages, add a simulation, preview, deploy, rollback), `tools/check_links.py` |

Unchanged: the five standalone demo HTML files remain at their original root paths so
old public URLs and the embedded iframes keep working. `_config.yml` keeps the legacy
`jekyll-theme-midnight` setting and adds `exclude` entries for maintainer-only files.

## Sources used

- `migration-inventory.csv`, `audit-report.md`, `navigation-structure.md`,
  `homepage-draft.md`, `research-page-draft.md` (task `t_5544b809`).
- `SIMULATION_READINESS_REPORT.md`, `featured_set_copy.md`, `simulation_inventory.csv`
  (task `t_4b740a88`).
- `DEPLOYMENT_PLAN.md` and the 2026-12-14 backup bundle (task `t_c9cc7471`).

## Owner decisions still open (built conservatively)

The audit package explicitly marked the inventory and copy as **proposed, not approved**.
Nothing below was treated as approved; the branch makes the smallest defensible choice
and flags each item for the owner.

1. **Featured set.** Published the five demos that the readiness report calls
   gallery-ready with zero console errors (three Qwen 4, two Claude Sonnet 5.5). They
   appear on the homepage and in the gallery. No legacy demo is featured.
2. **Old demos / retirement.** `FCS.html`, `monte_carlo.html`, `wedge_v4.html`,
   `wedge_v2.html`, and `wedge_v3.html` are **not linked** from the new homepage or
   gallery (blocked by known load/console/mobile defects; fixes are listed in the
   readiness report). On this variant they **remain published at their old URLs**
   unchanged, so nothing that already links to them breaks. **Decision needed:** repair
   and publish them under "μLecture classics", or retire them (switch to `site-refresh`,
   which moves them to the excluded `_blocked/` directory and returns 404 for the old
   URLs).
3. **Funding/support wording.** The old webpage's wording is restored: Research Corporation for Science Advancement and the Gordon and Betty Moore Foundation through Grant GBMF5263.10, and National Institute of General Medical Sciences through Grants 1R15GM123446-01 and 2R15GM123446-02A1. Research's Support section now carries this text; the footer still omits support. Owner to confirm the grant numbers are current.
4. **AI-assistance disclosure and license.** Each demo page credits "Generated with
   Qwen 4" / "Generated with Claude Sonnet 5.5" (matching the existing public labels and
   readiness report) and states the code licence wording is pending lab confirmation.
   Owner must approve the wording and choose a licence (e.g., CC BY 4.0 / MIT / GPL) or
   direct it to be removed. Do not imply peer review or validation.
5. **Biographical/personal content.** Only public professional facts were used
   (Associate Professor, Department of Physics, Boise State; public contact details).
   No portrait, lab photo, group photo, biography, or personal/family details were
   copied. People now points to the faculty profile for current lab members rather
   than carrying a placeholder about pending photos.
6. **Publications scope.** `publications/index.html` now carries the top 15
   most-cited papers from the Google Scholar profile (viewed 2026-12-15) plus the
   most recent poster abstract (BPS2026). The Boise State profile remains the
   authoritative list of selected articles and pre-2013 papers. Owner to confirm the
   citation counts and poster abstract are current.
7. **News/People maintenance.** No News page was created (Google News items are from
   2020). People has a PI entry and a pointer to the faculty profile for current
   members. Owner to name a maintainer and cadence.
8. **Domain/host.** Relative links preserve the existing `ferguson-lab.github.io` host
   and also work under a fork/subpath preview. No custom domain changes.
9. **Google Sites retirement.** Not touched. Old Google Sites URLs still point to the
   Google site; no redirect layer can be added there from this repo. Retiring it remains
   an owner decision.
10. **Accessibility/privacy/contact.** Contact page uses email and a notice that an
    accessibility statement and privacy note will be added once approved. No contact
    form.
11. **Scientific review.** The old "condition necessary for equilibrium thermodynamics"
    sentence was replaced with the corrected formulation from the research draft
    (low copy number is the discreteness/nonequilibrium regime). An HTML comment in
    `research/index.html` flags it for scientific review before publication.

## Verification performed

All checks run against a local static server (`python3 -m http.server`) on the
`site-refresh` worktree, using headless Chromium 158 at 1440×900 and 390×844.

**Link checker** (`python3 tools/check_links.py`): 17 HTML files checked (12 site pages +
5 standalone demos); all local links, assets, iframe sources, and `#fragment` anchors
resolve; 23 external links are listed but not fetched (all expected: Boise State pages
and Google Fonts used by the two ORBITAL·TRACK demos).

**Desktop 1440×900** — home, research, simulations, all five simulation pages, people,
publications, contact, 404:
- all loaded; one `h1` per page; 0 broken images; 0 horizontal page overflow;
- **0 console errors, 0 console warnings, 0 uncaught exceptions, 0 failed network requests**;
- each of the five simulation iframes loaded same-origin (`readyState=complete`) with
  expected canvas/control counts.

**Mobile 390×844** (touch emulation, DPR 2):
- 0 horizontal overflow on every page after wrapping long source filenames in side
  panels (3DOT and 3DOT-FCCS initially overflowed by 19 px / 66 px);
- all six navigation items visible on every page; no page text below 12 px; iframes fit
  at 348 px CSS width.

**Keyboard**:
- first Tab on every tested page reaches the skip link with a visible 3 px outline;
  Enter on the skip link moves focus to `main`;
- Tab order on Home: skip link → brand → six nav items (Simulations third) → hero CTAs →
  Browse all simulations → first simulation card; all focus rings visible;
- gallery: Tab reaches the filter buttons; **Enter on "Gene expression"** switches the
  filter to 2 cards and updates the `aria-live` status;
- simulation page: the iframe is reachable by Tab (12 steps on the wedge page) after the
  page links; the demo iframes have their own keyboard handlers (`Space` pause in 3DOT /
  3DOT-FCCS; arrow keys in the Chaos tutorial).

**Core simulation interactions through the embedded iframes** (same files, zero console
errors or exceptions throughout):
- **Transcriptional Bursting:** simulation clock advanced (2.40 → 3.30 s) and canvas
  signatures changed while live; Pause live / Resume live toggled; GFP channel toggled;
  expression slider changed; Reset worked; Capture time-lapse start/stop had no errors.
- **ORBITAL·TRACK 3D:** PAUSE → RESUME → PAUSE toggled; "Blinking QD" preset and KICK
  changed the rendered canvas; RESET worked.
- **3DOT-FCCS:** PAUSE/RESUME toggled; "Strong enhancer" preset plus BIND TF changed the
  canvas and bound-TF readout (18 → 26); CLEAR TF and RESET worked.
- **Wedge Gravitational Billiard:** Launch from sliders + Random orbits changed the
  canvas; half-angle changed 30° → 45° and "Animate one random orbit" ran; Pause/Resume
  and Clear section worked.
- **Chaos in the Wedge Billiard:** Free lab tab opened at θ = 40.4°, preset 40.4°,
  Find fixed point (F) → Start there (I), Random orbits updated canvases, Start over (S)
  worked.

## Known limitations and follow-ups

- The embedded demos are original files and were not modified. Their own accessibility
  gaps remain: canvases have no ARIA descriptions, many inputs lack explicit labels, and
  3DOT / 3DOT-FCCS are dense on phones. The wrapper pages supply the text descriptions,
  controls, limitations, and a desktop note; a future pass should add ARIA/labels inside
  the demo files.
- 3DOT and 3DOT-FCCS load Google Fonts (an optional styling dependency). Self-hosting or
  removing the `@import` is recommended and was left out to keep the demo files
  byte-identical on this branch.
- The transcription demo's `#view { min-width: 520px }` mobile issue remains inside its
  iframe; the page warns that it is cramped on phones. Fixing it in the demo file is a
  follow-up.
- The 404 page uses root-relative links because GitHub Pages serves it for arbitrary
  paths; it is the only page that will not work under a subpath fork preview.
- Local preview and QA ran on localhost only. A shareable preview requires the owner to
  push the branch to a fork/preview repo (deployment plan section 4), and production
  publishing requires merging to `main`.

## How to preview and publish

```bash
# preview
cd site && python3 -m http.server 8000   # http://localhost:8000/
# push + PR (owner, with credentials)
git push -u origin site-refresh
gh pr create --base main --head site-refresh --title "Refresh lab site and simulation gallery"
# publish: merge the PR; pages-build-deployment redeploys main in ~40 s.
# rollback: git revert -m 1 <merge-commit> && git push origin main (or restore tag production-2026-12-14)
```
