# PDP Playable Builder

Turn any product page into an AppLovin-ready HTML5 playable ad.

Paste a PDP URL, pull the brand's real product photos and copy, and ship a
30-second interactive ad: pick your colorway, pack the bag, tap Shop Now.
Output is one self-contained HTML file — every image inlined, zero external
requests, under AppLovin's 5MB cap — plus a zip ready for dashboard upload.

**[Open the example](examples/latico-callie/latico-callie-playable.html)**
(download and open in a browser — built from the
[Latico Leathers Callie Sling](https://laticoleathers.com/products/callie-sling-crossbody) PDP, 0.41MB).

## What the playable does

1. **Hook** — lifestyle photo, brand line, one button.
2. **Pick your colorway** — live image swap across real product photos.
3. **Pack it** — tap 4 items, they fly into the bag. Re-skinnable per category
   (skincare: routine steps, supplements: ingredients, shoes: terrains).
4. **End card** — "Your {product}, in {color}", price, Shop Now that deep-links
   to the exact variant the user picked.

## Quick start

```bash
# 1. Pull product data (Shopify: append .js to any product URL)
curl -s "https://<store>/products/<handle>.js" -o product.json

# 2. Download one front shot per colorway + a lifestyle shot, then compress
curl -s "<image_url>&width=700" -o img/<Color>.orig
sips -Z 640 -s format jpeg -s formatOptions 62 img/<Color>.orig --out img/<Color>.jpg

# 3. Edit the CONFIG block in build_playable.py (copy, palette, colorways, CTA URL)

# 4. Build
python3 build_playable.py my-brand-playable_v1.html

# 5. Zip for AppLovin upload
cp my-brand-playable_v1.html index.html && zip my-brand-playable_v1.zip index.html && rm index.html
```

Full step-by-step, QA checklist, and compliance checklist: [PLAYBOOK.md](PLAYBOOK.md).

## AppLovin compliance (built in)

- Single self-contained HTML file, ≤5MB, no external network requests
- `mraid.js` as the first script tag; start gated on mraid ready + viewable
- Clickthrough via `mraid.open()` with `window.open` fallback for preview
- Persistent Shop pill from the first interaction on
- Portrait and landscape, no sound, completes in under 30 seconds

## Repo layout

```
build_playable.py   # config-driven builder — edit CONFIG, run
PLAYBOOK.md         # the full process: data pull, image prep, QA, ship
CONCEPTS.md         # 50 playable concepts + conversion-scoring rubric (Latico scored first)
tools/score_concepts.py  # re-score the 50 concepts for a new brand (edit subscores, run)
skill/SKILL.md      # Claude Code skill — copy to ~/.claude/skills/pdp-playable/
examples/           # full Latico build: playable, upload zip, source images
```

## Using with Claude Code

Copy `skill/SKILL.md` to `~/.claude/skills/pdp-playable/SKILL.md`, then ask:
"make a playable for `<PDP URL>`". The whole pipeline runs — scrape, compress,
configure, build, browser QA, versioned output.
