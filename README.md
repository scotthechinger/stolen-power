# Stolen Power (People-Centered Power)

Advancement Project's People-Centered Power site, built by [Zealous](https://zealo.us) with design by Tubik.

Static HTML. No build step, no dependencies. Render serves the folder as it is.

## Pages

| File | What it is | Status |
|---|---|---|
| `index.html` / `pcp-home.html` | Homepage | Designed |
| `history.html` | Timeline: nine eras, 29 events | Designed and animated (Tubik's build) |
| `how-it-happens.html` | Entry to the scrollytell. Sends screens 900px and wider to `how-it-happens/`, narrower ones to `how-it-happens-mobile.html` | Redirect |
| `how-it-happens/` | Tubik's animated build for desktop: intro plus three paths (`home/`, `school/`, `water/`) | Designed and animated |
| `how-it-happens-mobile.html`, `-mobile-home.html`, `-mobile-school.html`, `-mobile-water.html` | Phone and tablet version, plain HTML, laid out to the studio's phone frames | Designed |
| `tracker.html` | Legislative tracker | Designed |
| `voices.html` | First-hand accounts | Designed |
| `find-your-campaign.html` | Map of past and present fights | Designed |
| `place-houston.html`, `place-jackson.html`, `place-virginia.html`, `place-stlouis.html` | Place pages | Designed |
| `about.html` | About this project | Designed |

`index.html` is a copy of `pcp-home.html` so the site's root URL resolves. Edit `pcp-home.html` and copy it over.

## Folders

- `fonts/`: VTC Bayard and PP Editorial New (licensed web fonts). Confirm the licenses allow the files to sit in a public repository, or make the repository private.
- `img/`: portraits and cutouts (`por-*`, `cut-*`, `face-*`), homepage timeline prints (`tl-*`), Tubik's problem icons (`icon-*`) and quote marks (`qm-*`).
- `img/timeline/`: the 76 archival images used by `history.html`.

## Timeline notes

- Desktop: one horizontal strip. Scroll, drag, or use the arrow keys (`?` lists the shortcuts).
- 900px and narrower: a vertical list with the compact navigator at the bottom, following the studio's phone frames.
- Event text, eras and image captions live in the `ERAS`, `EV` and `IMG` blocks near the top of the page's script.

## How It Happens notes

- `how-it-happens/` is a saved copy of Tubik's compiled prototype (Nuxt). It must be served from `/how-it-happens/` at the site root; its paths are absolute.
- The block at the end of each of its four `index.html` files (marked "Stolen Power site wiring") connects its menu button, brand, "Find your campaign" and the closing timeline button to the rest of the site, and sends narrow screens to the phone pages.
- Desktop text lives in two places: the route's `index.html` and the main script in `how-it-happens/_nuxt/`. A copy change has to be made in both.
- The four phone pages are ordinary HTML. Edit their text directly. Bayard draws capital letters heavy and lowercase letters light, so the mixed case inside headlines ("So you do the THing you ARe") is deliberate: it sets the weight.
- The phone pages use the images in `how-it-happens/images/`, including the 15-frame scribble drawings in the `scribble-*` folders.
- Add `?mobile` or `?desktop` to a How It Happens address to stop the automatic switch while testing.
