# Stolen Power: build tools (not served)

Scripts that produced the site on `main` and the Houston launch page on `houston-launch`. They expect fixed paths.

## Set up in a fresh workspace
```
git clone https://github.com/scotthechinger/stolen-power /home/claude/stolen-power
cd /home/claude/stolen-power
git checkout build-tools && cp -r ./* /home/claude/ && cp tests/*.py /home/claude/
git checkout main && mkdir -p /home/claude/site && cp -r ./* /home/claude/site/
```
`/home/claude/site` is the working copy of the live site. `/home/claude/fav` holds the icons.

## Rebuild
`./rebuild.sh` rebuilds the four phone How It Happens pages from `hih_content.json`, then re-applies every post-step in order:
`build_hih_mobile.py → brand.py → links.py → finish.py → restore.py → fixes.py`, then copies `pcp-home.html` to `index.html`.
All post-steps are idempotent. `port_tl.py` and `port_hih.py` need Tubik's original deliveries, which are not here; do not run them.
`launch_houston.py` builds the Houston launch site into `/home/claude/launch` from `site/place-houston.html`.

Edits made directly to pages on `main` survive only if no post-step overwrites them. Pages the post-steps rewrite from scratch: the four `how-it-happens-mobile*.html`. Everything else is patched in place.

## Tests (Playwright; Chromium at /usr/bin/google-chrome, WebKit and Firefox via `python3 -m playwright install webkit firefox`)
`slow.py` How It Happens laptop routes on a throttled connection. `walk.py <page>` phone contact sheets. `ms.py` phone screenshots at selectors. `mt.py` map tap test. `jh.py` homepage colour bar. `ls.py` Houston launch page.
Always test How It Happens at the plain address, never with `?desktop`: that flag hid a crash once.
