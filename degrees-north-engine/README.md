# Degrees North poster engine

Makes the continent / region map posters (1080x1350) used on the Degrees North Facebook page.

## Setup (once per session, fresh sandbox)
```
pip install -q pycountry opencv-python-headless numpy pillow --break-system-packages
mkdir -p /tmp/fl/png && cd /tmp/fl && npm install flag-icons   # flag SVGs; rsvg-convert renders them
```
Font: /usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf (Comic Relief Bold).

## Use
Write a script like `examples/africa.py` (run from any folder; it writes the jpg to the current folder):
`build(out, title, subtitle, C0, LAT0, PPD, fills, default, labels, facts, ...)`
- `C0` centre longitude, `LAT0` centre latitude, `PPD` pixels per degree (higher = more zoom; keep PPD under about 25 or the satellite goes blurry).
- `fills` = {country name as in data/countries.json: (R,G,B)}; `labels` = {country: text}.
- `facts` = 3 (label, value) pairs for the bottom bars. `legend=[(rgb,text),...]` optional.
- `label_pos={country:(lon,lat)}` to place a label by hand; `extra_labels` for seas/oceans.
- Always view the finished jpg and fix overlaps (title banner covers top 220 px, fact bars cover bottom 195 px).

Country names must match keys in data/countries.json (e.g. "Dem. Rep. Congo", "Bosnia and Herz.", "Czechia").

## Rules
- Facts must be ones you are certain of (official / well-known). Never invent numbers.
- Never put the Shahada (Saudi flag text) on a map: Saudi Arabia is plain green.
- posted.json lists topics already posted: never repeat one.
