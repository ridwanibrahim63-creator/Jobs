# SPEC — Iceland, 30 s TikTok

GOAL:    stop the scroll on frame 0, make a stranger feel the scale of Iceland in winter, and end on a reason to save the video.
OUTPUT:  HyperFrames, 1080 × 1920, 30 fps, H.264 + AAC, for TikTok.
TIME:    30.0 s × 30 fps = 900 frames. 100 BPM, 18 frames a beat, 50 beats. The drop is beat 36 (21.6 s).

LOOK:    ground = the footage itself, graded in edit.py: natural contrast, highlight roll-off on snow, 1.6% grain and 22% vignette baked into the plates.
         ink #F7F5F0 (warm white) with a soft drop shadow 0 3px 22px rgba(8,14,22,.55) for legibility over snow, no glow.
         accent #8EEBEC (glacier-water turquoise), only on the word "real" in the hook and the map pin in the place tags.
         hook: Inter 900, 96 px, tracking -2%, line height 1.0, two lines.
         title: ICELAND flicks through Inter 900 → Cormorant Garamond italic → League Gothic → Cormorant italic, settling on Cormorant Garamond 500 at 158 px, tracking 0.16 em; line under it Inter 700 30 px, tracking 0.32 em.
         place tags: pin + Inter 700, 42 px, left-aligned at x 120.
         CTA: Inter 900, 82 px, left-aligned at x 120, two lines.
OBJECTS: real places, filmed by the person: Gullfoss, Kerið crater, Seljalandsfoss, a glacier, the friends in snowmobile suits, the pilot, the northern lights. Nothing drawn except the pin.
MOTION:  words arrive by blur 8 → 0 px and opacity 0 → 1 in 0.13 s, 0.067 s apart, no translate (expo.out); exits blur-out 0.13 s (power2.in).
         landed type is dead still. The title swaps typeface every 4 frames, then holds. Picture motion comes from the footage and keyframed crops in edit.py.
SHOTS:   frames · shot · read · sound · hand-off
         0–36     ice curtain from above (hook) · "This place doesn't / look real." line 1 on frame 0, line 2 at 18 · water · holds across the cut
         36–72    strobe, six 6-frame previews: crater, huddle, gorge, convoy, silhouette, aurora · hook line still up · whoosh in · hard cut
         72–144   road hyperlapse · ICELAND from frame 90, flicks to 106 · impact on frame 72 · holds across the cut
         144–180  setting up the drone (photo, push-in) · title holds, off on frame 162 · —
         180–648  the trip, two beats a shot: take-off, car, watch, arms open, match-cut arms on the glacier, convoy, crater, Seljalandsfoss, huddle, crew, Gullfoss reveal · four place tags · pulse building, whooshes into the crater and Gullfoss
         612–648  canyon, letterbox closes · riser, silence from frame 636
         648–738  THE DROP: tilt-down over the gorge at true speed · no type · riser + bass impact on frame 649
         738–792  pilot eclipses the sun, bloom to white · cinematic whoosh through the white
         792–828  sun on the lake, dips to black · —
         828–900  northern lights (photo, push-in) · "Save this for / your Iceland trip" from frame 832 · music out by 900 · cut back to frame 0 (loop)
BANNED:  black or navy void, glow, lens flares, particles, gradients, glass cards, pill chips, corner labels, HUD readouts, logos in corners, everything centred, everything fading and sliding up, text moving while read, emoji, sound on every cut, the same whoosh twice in a row.
QA:      frame 0 (hook legible, not black) · 20 (line 2 landed) · 100 & 150 (title readable over sky, both shots) · 370 (place tag over crater) · 560 (Gullfoss tag) · 640 (letterbox) · 660 (drop) · 860 (CTA readable) · 899 (last frame). Phone sheet: every line readable at 360 px.
