#!/bin/sh
# rebuild the phone How It Happens pages and re-apply every post-step (all idempotent)
cd /home/claude && python3 build_hih_mobile.py >/dev/null && python3 brand.py >/dev/null && python3 links.py >/dev/null && python3 finish.py >/dev/null && python3 restore.py >/dev/null && python3 fixes.py >/dev/null && cp site/pcp-home.html site/index.html && echo rebuilt
