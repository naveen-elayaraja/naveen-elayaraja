#!/bin/bash
# Draws the pictures of the profile again and puts them into ../assets.
set -e
cd "$(dirname "$0")"
[ -d node_modules ] || npm install --silent
python3 -c "import fontTools, brotli, uharfbuzz, svgelements" 2>/dev/null || python3 -m pip install -q -r requirements.txt
python3 cards.py
python3 building.py
for f in out/*.svg; do npx svgo --config svgo.config.mjs -q "$f" -o "../assets/$(basename "$f")"; done
echo "Done. The new pictures are in assets/."
