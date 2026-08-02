#!/usr/bin/env python3
"""Generate the ranked 50-concept playable table with weighted Latico scores."""

# (family, name, mechanic one-liner, P showcase, I intent, H hook, C completion, F feasibility)
# Weights: P .30, I .25, H .15, C .15, F .15  -> score out of 100
C = [
 ('Customize','Colorway Studio ★ shipped','Tap swatches, real product photos swap live; deep-links chosen variant',9,9,8,9,10),
 ('Customize','Monogram It','Type your initials, watch them embossed on the leather',8,9,7,8,8),
 ('Customize','Strap Swap','Toggle sling / crossbody / shoulder on model photos — the 3-way-wear claim, played',9,8,7,9,9),
 ('Customize','Build Your Carry Set','Bundle bag + wallet + belt bag; total updates as you build (AOV play)',8,9,6,8,9),
 ('Customize','Outfit Matcher','Pick an outfit card, see the best-pairing colorway on-figure',7,8,7,8,8),
 ('Customize','Leather Lab','Choose pebbled / smooth / bubble finish, macro texture crossfades',8,7,6,8,8),
 ('Customize','Hardware Picker','Swap zipper/hardware finishes on a close-up',6,6,5,8,7),
 ('Customize','Size It Up','Drag familiar objects (phone, iPad, bottle) next to the bag for true scale',8,8,6,9,9),
 ('Reveal','Spin the Wheel','Spin for a tiered offer, lands on discount + colorway',4,5,9,9,9),
 ('Reveal','Scratch to Reveal','Scratch foil to uncover offer or hidden colorway',5,5,8,9,8),
 ('Reveal','Mystery Gift Box','Tap the box, bag pops out with confetti',5,5,8,9,9),
 ('Reveal','Slot Machine','Pull to match 3 colorways, match = offer',5,4,8,8,8),
 ('Reveal','Unwrap It','Swipe away tissue paper — the unboxing moment as the hook',7,6,8,9,8),
 ('Reveal','Claw Machine','Guide the claw to grab your bag',4,4,8,7,6),
 ('Reveal','Golden Ticket','Pick 1 of 3 bags, one hides the offer',5,5,8,9,9),
 ('Reveal','Peel the Swatch','Peel a leather corner to reveal the next colorway',6,6,8,9,8),
 ('Quiz','Which Callie Are You?','3-tap style quiz ends on your matched colorway',7,9,7,8,9),
 ('Quiz','This-or-That Swipe','Rapid swipe on looks; taste profile picks your bag',7,8,8,8,9),
 ('Quiz','Gift Finder','Who + occasion → the right bag, gift-wrapped end card (Q4 gold)',6,8,6,8,9),
 ('Quiz','Bag Personality Test','What you carry says who you are; playful result card',6,7,8,8,9),
 ('Quiz','Occasion Picker','Travel / work / night-out → bag configured for it',7,8,6,8,9),
 ('Quiz','Real vs Fast Fashion','Would-you-rather taps on quality trade-offs, lands on craftsmanship',5,6,7,8,9),
 ('Skill','Pack the Bag ★ shipped','Tap 4 essentials, they fly into the organizer',8,8,8,9,10),
 ('Skill','Tetris Fit (Cargo Cram)','Drag odd-shaped items into the interior grid — everything fits',9,8,8,7,7),
 ('Skill','Catch the Essentials','Slide the bag to catch falling keys/phone, dodge clutter',7,6,9,8,7),
 ('Skill','Speed-Pack Challenge','Pack it before the timer; beat the "average shopper"',8,7,8,8,8),
 ('Skill','Memory Match','Flip cards to pair colorways',6,5,7,7,9),
 ('Skill','Spot the Real Leather','Tap the 3 tells that separate full-grain from fake',8,7,7,7,8),
 ('Skill','Zip Run','One clean swipe zips the bag edge-to-edge; buttery close',6,5,8,9,8),
 ('Skill','Stack the Layers','Tap-stack lining, leather, hardware — watch the bag get built',7,6,7,8,8),
 ('Skill','Whack-a-Clutter','Tap away purse chaos until only the organized interior remains',6,6,8,8,8),
 ('Skill','Balance the Load','Keep items balanced as the bag fills — lightweight claim',5,5,7,7,6),
 ('Skill','Gate Dash','Weave the bag through an airport-crowd maze',4,4,7,7,7),
 ('Skill','Shine It','Rub the screen to bring up the leather\'s glow',6,5,8,9,8),
 ('Skill','Clip the Strap','Timing-bar tap to clip the strap at the sweet spot',5,4,7,8,8),
 ('Explore','360 Spin','Drag to rotate the bag full circle (24-frame sequence)',9,7,7,9,7),
 ('Explore','X-Ray the Interior','Slide a lens over the bag to expose the organizer cutaway',9,8,7,9,8),
 ('Explore','Hotspot Tour','Tap 4 glowing pins; each reveals a feature close-up',8,7,6,9,9),
 ('Explore','Before / After Slider','Drag: chaos tote → organized Callie (your proven ceiling theme)',8,8,8,9,9),
 ('Explore','Zoom Inspect','Tap regions to magnify grain, stitching, edge paint',8,6,6,8,8),
 ('Explore','Stress Test','Tap to add weight; the strap holds, counter climbs',7,6,8,8,8),
 ('Explore','Patina Timeline','Drag a years-slider; full-grain ages beautifully, fake peels',8,7,7,9,8),
 ('Explore','Rain Check','Tap to splash water; it beads and wipes clean',6,5,8,9,7),
 ('Story','Airport Dash','3 taps: pack, sling on, breeze security — hands-free travel story',7,7,8,8,8),
 ('Story','Day in the Life','Morning / office / dinner: tap to re-wear the bag 3 ways',8,7,6,8,8),
 ('Story','Pickpocket Proof','Tap to zip just in time; security-pocket story',6,5,8,8,7),
 ('Story','The Gift Reaction','Wrap it, send it, tap to see her reaction',5,6,7,9,8),
 ('Story','One Bag, One Trip','Choose what makes the cut; the Callie swallows it all',7,7,7,8,8),
 ('Story','Artisan\'s Bench','Tap cut / stitch / burnish — small-batch craft in 3 beats',7,6,6,8,8),
 ('Story','Free-Ship Meter','Swipe items to the cart, watch the free-shipping bar fill',5,7,6,9,8),
]

W = (.30,.25,.15,.15,.15)
rows = []
for fam,name,desc,p,i,h,c,f in C:
    score = round(10*(p*W[0]+i*W[1]+h*W[2]+c*W[3]+f*W[4]),1)
    rows.append((score,fam,name,desc,p,i,h,c,f))
rows.sort(key=lambda r:-r[0])

print(f'{len(C)} concepts')
print()
print('| # | Score | Concept | Family | Mechanic | P | I | H | C | F |')
print('|---|-------|---------|--------|----------|---|---|---|---|---|')
for n,(s,fam,name,desc,p,i,h,c,f) in enumerate(rows,1):
    print(f'| {n} | **{s}** | {name} | {fam} | {desc} | {p} | {i} | {h} | {c} | {f} |')
