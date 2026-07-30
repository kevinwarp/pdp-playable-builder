# PDP → AppLovin Playable — Playbook

Turn any product page into an AppLovin-compliant HTML5 playable ad: a 30-second
interactive (color-picker game → pack/feature game → end card) built entirely
from the brand's real product photos and copy, shipped as ONE self-contained
HTML file plus a zip.

Reference implementation: `build_playable.py` (repo root). Built example:
`examples/latico-callie/latico-callie-playable.html` (Latico Leathers Callie
Sling, 0.41MB).

---

## Inputs you need

1. **PDP URL** (the only required input).
2. Optional: which variant to default-select (if the URL has `?variant=`, use that one).
3. Optional: brand palette/fonts if the brand has a guide. Otherwise derive from the site.

---

## Step 1 — Pull product data

**Shopify stores** (most DTC brands): append `.js` to the product URL —
`https://<store>/products/<handle>.js` returns clean JSON:

```bash
curl -s "https://<store>/products/<handle>.js" -o product.json
```

From it take: `title`, `price` (in cents), `variants[]` (id, title/color,
available, featured_image.src), `images[]`, `description` (HTML — mine it for
feature bullets).

**Non-Shopify**: fetch the page HTML and read the `application/ld+json`
Product schema; variant IDs may not exist — then the CTA just links to the
bare PDP URL and you drop the per-color deep link.

**Pick 4–6 colorways**, prioritizing: (a) the variant from the brief, (b) `available: true`
only, (c) visually distinct colors. Record for each: display name, a swatch hex
(eyeball it from the product photo), variant ID.

## Step 2 — Download + compress images

You need: one front-view photo per colorway (consistent angle — Shopify variant
`featured_image` is usually the matched front shot), one lifestyle photo for the
intro. Optionally an interior/detail shot.

```bash
# Shopify CDN accepts a width param — request small
curl -s "<image_url>&width=700" -o img/<Color>.orig
# compress: 640px, JPEG q62 (sips on macOS)
sips -Z 640 -s format jpeg -s formatOptions 62 img/<Color>.orig --out img/<Color>.jpg
```

**Size budget**: base64 inflates bytes ×1.37. Keep the compressed JPEG total
under ~2.5MB so the final HTML stays comfortably under AppLovin's 5MB cap.
6–8 images at 640px/q62 ≈ 300–500KB total — lots of headroom. If a PNG has
transparency, sips flattens to white when converting to JPEG, which matches the
white product-card background.

## Step 3 — Configure and build

Copy `build_playable.py` into a new working folder `<brand>-<product>-playable/`, edit
the `CONFIG` block at the top:

- **Copy**: eyebrow, headline (product name + strongest material/craft claim),
  step titles, price, price subline (shipping/guarantee), 2 feature lines
  (translate PDP jargon into plain customer language), CTA labels.
- **Clickthrough**: `base_url` = the PDP, `utm` campaign string per brand.
- **Colors**: the 4–6 colorways from Step 1. First entry = default selected.
- **Palette**: swap the 10 tokens to the brand's colors. Rules: `bg` is a soft
  tint of the brand neutral (never pure white), `accent` must contrast with
  `accent_text` (buttons), `intro_bg` is a dark version of the brand color
  (sits behind the lifestyle photo at 55% opacity).
- **Items**: pick 4 pack-game icons from the built-in library (phone, cards,
  pen, shades, keys, lipstick, wallet, bottle) that match what the product
  actually holds/does.

```bash
python3 build_playable.py <brand>-<product>-playable_v1.html
```

The script prints the final size and warns if over 5MB.

**Adapting the game to non-bag products** — the two mechanics generalize:

- Scene 2 (variant picker) works for anything with colorways/flavors/finishes.
- Scene 3 ("pack it") is really a "tap N things" mechanic. Re-skin it to the
  category: skincare = tap the 3 routine steps; supplements = tap the
  ingredients; shoes = tap terrain icons; apparel = tap occasions. Change
  `step2_title`, the icons, and the completion line ("Packed. Zipped. Ready.").
  Keep it to 3–5 taps — the whole playable should complete in under 30 seconds.

## Step 4 — QA (do not skip; both bugs below happened on the first build)

Serve locally and click through EVERY scene in the browser:

```bash
cd <folder> && python3 -m http.server 8787
```

Checklist:
- [ ] Intro renders, CTA advances.
- [ ] Every swatch swaps the product image (crossfade, no flash of broken img).
- [ ] Continue button appears after first swatch tap.
- [ ] Pack scene: product image carries the SELECTED color; all items render;
      each tap flies the item in and increments the meter; completion fires
      confetti then the end card.
- [ ] End card: correct color name in title, correct image, price, CTA.
- [ ] CTA URL: verify in console `BASE_URL+'?variant='+state.color.vid`
      matches the chosen color's variant. Test the URL in a browser — it must
      open the PDP with that color pre-selected.
- [ ] Landscape (812×375): no scroll, no clipping.
- [ ] Console: zero errors.
- [ ] File size printed by the build < 5MB.

**Known failure modes** (why the template is shaped the way it is):
1. `boot()` must be called at the END of the script — `var` assignments don't
   hoist, so booting early leaves icon/config objects undefined and scenes
   render empty. The template already does this; don't "clean it up".
2. Don't set scene images via `transitionend` handlers — set them directly in
   the `go()` scene switch. The event is unreliable and leaves broken images.

## Step 5 — AppLovin compliance checklist

- [ ] Single self-contained HTML file — every image base64-inlined, zero
      external network requests (fonts: system stacks only).
- [ ] ≤ 5MB.
- [ ] `<script src="mraid.js"></script>` is the FIRST script tag (AppLovin's
      container injects it; it 404s harmlessly in local preview).
- [ ] Experience waits for mraid `ready` + `isViewable` before starting, with
      a `setTimeout` fallback for preview.
- [ ] Clickthrough uses `mraid.open(url)` with `window.open` fallback.
- [ ] CTA reachable at all times (persistent Shop pill from scene 2 on).
- [ ] Playable completes in < 30s; no sound; no close button of our own (the
      SDK renders its own).
- [ ] Works portrait AND landscape.

## Step 6 — Ship

1. Version every export: `_v1`, `_v2`, … — never overwrite a shipped file.
2. Zip for upload with the entry file renamed `index.html`:

```bash
cp <name>_vN.html index.html && zip -q <name>_vN.zip index.html && rm index.html
```

3. Keep both the `.html` (for preview/QA) and the `.zip` (for the AppLovin
   dashboard upload).

---

## File layout per playable

```
<brand>-<product>-playable/
├── build_playable.py      # copied from playable-builder/, CONFIG edited
├── img/                   # compressed 640px JPEGs (source, not shipped)
├── <name>_v1.html         # built playable (one per iteration)
└── <name>_v1.zip          # index.html inside, for upload
```
