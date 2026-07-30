---
name: pdp-playable
description: >
  Turn any product page (PDP URL) into an AppLovin-compliant HTML5 playable ad —
  an interactive color-picker + pack-the-bag mini game built from the brand's real
  product photos, shipped as one self-contained HTML file (<5MB, mraid.js) plus an
  index.html zip for dashboard upload. Use when the user says "make a playable for
  [brand/URL]", "AppLovin playable", "interactive ad from this PDP", "playable ad
  for [product]", or shares a PDP link asking for an interactive/HTML5 ad unit.
---

# PDP → AppLovin Playable

Follow the full playbook in the pdp-playable-builder repo
(https://github.com/kevinwarp/pdp-playable-builder): `PLAYBOOK.md` for the
process, `build_playable.py` for the config-driven builder. Clone or locate the
repo locally, read both before starting.

## Condensed flow

1. **Data**: `curl https://<store>/products/<handle>.js` (Shopify) → title, price,
   variants (color name, variant id, featured_image), description bullets.
   Non-Shopify: parse the ld+json Product schema.
2. **Images**: download front shot per colorway + 1 lifestyle shot at `&width=700`,
   compress via `sips -Z 640 -s format jpeg -s formatOptions 62`. Keep JPEG total
   < 2.5MB (base64 ×1.37 must stay under the 5MB single-file cap).
3. **Build**: copy `build_playable.py` into a working folder, edit the CONFIG
   block (copy, palette tokens, colorways with variant IDs, 4 pack icons,
   base_url + utm), run it. Default-selected color = the variant in the URL the
   user shared. Re-skin the "pack it" scene to the category (skincare = routine
   steps, supplements = ingredients, shoes = terrains) — it's a "tap N things"
   mechanic, keep total experience < 30s.
4. **QA in the browser — mandatory**: serve locally, click through all 4 scenes,
   verify every swatch swaps the image, pack scene carries the selected color,
   CTA URL contains the right variant id, landscape 812×375 has no clipping, zero
   console errors. The playbook lists the known failure modes (boot order, no
   transitionend image setting) — do not refactor those guards away.
5. **Ship**: versioned `_vN.html` (never overwrite, bump every regen) + zip with
   the file renamed `index.html` inside. Deliver both files.

## Compliance non-negotiables

Single file, zero external requests, `mraid.js` as first script tag, gate start on
mraid ready+viewable (with setTimeout fallback), CTA via `mraid.open()` with
`window.open` fallback, persistent Shop pill from scene 2 on, portrait AND
landscape, no sound, ≤5MB.
