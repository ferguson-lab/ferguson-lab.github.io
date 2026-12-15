# ferguson-lab.github.io

Source for the Ferguson Lab website (Boise State University, Department of Physics).
This branch (`site-refresh`) rebuilds the site as a small static site with a dedicated
simulation gallery. No build step, no framework, no external JavaScript or fonts on the
new site pages.

## Preview locally

```bash
cd site   # repo root
python3 -m http.server 8000
# open http://localhost:8000/
```

Everything is plain HTML/CSS/JS, so any static file server works. Keep the URL paths
relative — every link on the new pages is relative so the site also works under a
subpath preview (for example a fork at `https://<user>.github.io/ferguson-lab.github.io/`).

Run the link checker before every commit:

```bash
python3 tools/check_links.py
```

It verifies that every local link, asset, iframe source, and `#fragment` resolves.
External `http(s)` links are listed but not fetched.

## What is on the site

| Path | Purpose |
|---|---|
| `index.html` | Homepage: hero, cover image, "Try a simulation" band (5 featured demos), what we study, links to People/Publications/Contact |
| `research/index.html` | Research narrative: question, approach, what we study, models and limitations, funding |
| `simulations/index.html` | Simulation gallery with topic/level filters |
| `simulations/<slug>/index.html` | One page per published simulation: description, embedded demo, controls, model, limitations, attribution, related demos |
| `people/index.html` | PI and a pointer to the faculty profile for current lab members |
| `publications/index.html` | Top 15 most-cited papers from Google Scholar plus the most recent poster abstract |
| `contact/index.html` | Compact contact details |
| `404.html` | Custom not-found page (uses root-relative links because it is served for arbitrary URLs) |
| `assets/css/site.css` | Shared stylesheet for all new pages; dark theme by default with a light/dark toggle |
| `assets/js/site.js` | Theme toggle and simulation gallery filter (progressive enhancement) |
| `assets/favicon.svg` | Site mark / favicon |
| `assets/img/*.jpg` | Cover image and screenshots of the five published demos used as gallery/homepage card thumbnails |
| `tools/check_links.py` | Link and anchor checker |
| `FCS.html`, `monte_carlo.html`, `wedge_v2.html`, `wedge_v3.html`, `wedge_v4.html` | Legacy demos kept at their original public URLs but **unlinked** from the new pages, pending repair or retirement (see `REVIEW_NOTES.md`) |
| `REVIEW_NOTES.md` | What was migrated, what is pending owner approval, and build/test results |

The five standalone simulation files (`transcription_bursting_confocal_sim.html`,
`Qwen_html_20261117_3DOT_simulation.html`, `Qwen_html_20261118_3DOT_FCCS_simulation.html`,
`Wedge Gravitational Billiard.html`, `Chaos in the Wedge Billiard.html`) are kept at the
repository root **unchanged** so their original public URLs keep working. The new
`simulations/<slug>/index.html` pages embed them in an iframe and supply the explanatory
layer. Do not rename those files without keeping a redirect: old links point at them.

## How to edit a page

Every page is a complete, readable HTML file. There is no templating engine, so the
header and footer are repeated in each file.

1. Open the page in a text editor (for example `research/index.html`).
2. Edit the content inside `<main>`. Keep the `<h1>` and heading order (one `h1` per
   page, then `h2`/`h3` in order) so screen-reader navigation stays correct.
3. If you add or rename an internal link, use a **relative** path appropriate to the
   page's depth:
   - root pages (`index.html`, `404.html` excepted): `simulations/index.html`
   - one level deep (`research/index.html`): `../simulations/index.html`
   - simulation pages (two levels deep): `../../index.html`, `../orbital-track-3d/index.html`
4. If you change the **navigation** (the six items in `<nav class="primary-nav">`),
   update it in every page: `index.html`, `404.html`, `research/index.html`,
   `simulations/index.html`, the five `simulations/<slug>/index.html` pages,
   `people/index.html`, `publications/index.html`, and `contact/index.html`.
   Keep "Simulations" as the third item and keep the `nav-simulations` class. Do not
   hide it behind a collapsed menu on mobile.
5. Set `aria-current="page"` on the current page's nav link.
6. Update the "Last updated" date in the footer when you publish a change.
7. Run `python3 tools/check_links.py` and preview the page at desktop and phone widths.

Styles live in `assets/css/site.css`. Common classes: `.card`, `.sim-card`, `.badge`,
`.button` (with `.button-primary`, `.button-ghost`, `.button-small`), `.callout`,
`.limits`, `.wrap`, `.wrap-narrow`, `.side-panel`. To change a colour, edit the custom
properties at the top of the stylesheet. Card thumbnails live in `assets/img/` at
1120 × 630 JPEG; replace a file (or add one for a new demo) if a demo's look changes.

## How to add a simulation

A demo is published only when it passes the gates in the site audit and readiness report.
Work on a branch and open a pull request; do not push to `main`.

1. **Pass the publication gates.**
   - At least one obvious control changes something visible; there is a clear way to
     pause, reset, or restart.
   - Works in current Chrome/Firefox with **zero console errors** on load and on the main
     interactions. No blocking external dependency (a slow or blocked CDN/image must not
     stall initialization — use `DOMContentLoaded`, not `window.onload`, and self-host or
     remove badges/fonts).
   - Tested at phone width (about 390 px) and with a keyboard: Tab reaches every control,
     focus is visible, Space/Enter activate buttons. If the demo is not usable on a phone,
     say "Best on desktop" on the card and in the page's "At a glance" panel.
   - You can write a short plain-language summary, a controls list, model assumptions, and
     an explicit limitations list ("didactic, not calibrated").
   - Attribution is agreed: author/credit line, source file, license wording. AI-assisted
     demos need the lab's approved disclosure wording. Never imply peer review or
     experimental validation.
2. **Add the demo file.** Preferred for new demos: put the self-contained file at
   `simulations/<slug>/demo.html` (assets beside it if it needs any). For existing
   demos that are already at the repository root, keep the root file in place so old
   URLs keep working and point the iframe at it with a relative path such as
   `../../my_demo.html`.
3. **Create the wrapper page** at `simulations/<slug>/index.html`. Copy an existing page
   (for example `simulations/wedge-gravitational-billiard/index.html`) and change:
   - `<title>`, meta description, breadcrumb, badges, `h1`, `.lede`;
   - the iframe `src` and `title`, and the "Open full screen" link;
   - "What this shows", "Controls", "Model and assumptions", "Limitations", the
     "At a glance" list, "Attribution and source", and "Related simulations".
   - Use `sim-frame-tall` for dense instrument panels and `sim-frame-short` for compact
     demos; adjust the heights in `assets/css/site.css` if needed.
   - Every page must state, in visible text, that the demo is a didactic model and what it
     does not model.
4. **Add a gallery card** in `simulations/index.html`:
   ```html
   <article class="card sim-card" data-topics="gene-expression single-particle-tracking" data-level="intermediate">
     <ul class="badges" aria-label="Topic and level">
       <li class="badge">Gene expression</li>
       <li class="badge badge-level">Intermediate</li>
     </ul>
     <h3><a class="card-title-link" href="<slug>/index.html">Short title</a></h3>
     <p>One or two sentences on what it shows.</p>
     <p class="card-actions"><a class="button button-small" href="<slug>/index.html">Open simulation <span aria-hidden="true">→</span></a></p>
   </article>
   ```
   Use existing topic tokens (`gene-expression`, `single-particle-tracking`,
   `dynamical-systems`) or add a new filter button in the same file plus its
   `data-filter` value. `data-level` is `introductory`, `intermediate`, or `advanced`
   (the "Advanced" filter uses it). Update the initial "N simulations shown." status
   line. If the demo is not phone-friendly, add
   `<li class="badge badge-desktop">Best on desktop</li>`.
5. **Optionally feature it on the homepage.** Add a card to the "Try a simulation" band
   in `index.html`. Keep it to six cards in that band. Every featured demo must also be in
   the gallery and linked from Research or another page (no orphans).
6. **Check it.** Run `python3 tools/check_links.py`, load the gallery and the new page at
   desktop and phone widths, check the console for errors, exercise the main controls,
   and tab through the page. Add the demo to `REVIEW_NOTES.md` if any owner decision is
   still open.
7. **Unfinished demos stay unpublished.** New unfinished files go in `_blocked/` (Jekyll ignores leading-underscore directories) and are not linked from any page. The five legacy demos already published at the root (`FCS.html`, `monte_carlo.html`, `wedge_v2.html`, `wedge_v3.html`, `wedge_v4.html`) stay at their URLs until the owner decides to repair or retire them; they are not linked from the gallery.

## Deploying

The repository is published by GitHub Pages from `main`, root directory, using the
legacy `pages-build-deployment` workflow. Merging a pull request to `main` rebuilds and
deploys automatically (about 40 seconds). No Pages settings need changing.

- Keep the branch preview local (`python3 -m http.server`) or use a fork preview; GitHub
  Pages has no per-branch preview for this repo.
- Rollback: revert the merge commit on `main`, or restore the `production-2026-12-14`
  tag / the backup bundle from the deployment plan (`DEPLOYMENT_PLAN.md` in task
  `t_c9cc7471`).
- Preserve `_config.yml` as is unless you intentionally switch to `.nojekyll`. Avoid
  leading underscores in published filenames unless `.nojekyll` exists.
