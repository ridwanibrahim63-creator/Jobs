# REVIEW — Iceland, 30 s TikTok

Files: `exports/iceland_tiktok_30s.mp4` (with music) and `exports/iceland_tiktok_30s_no-music.mp4` (ambience and effects only, for adding a TikTok sound in the app).

## Creative calls

- **Hook on frame 0.** The ice curtain from above, with "This place / doesn't look" already on screen; "real." lands in turquoise on beat 1. The line holds while six 0.2 s previews strobe beneath it (reference A). Frame 0 is the thumbnail.
- **The title answers the hook.** "ICELAND" flicks through four typefaces at 3.0 s, settles, and holds across the cut to the drone-setup photo.
- **Saveable information.** Place tags on the glacier, Kerið, Seljalandsfoss and Gullfoss. The last frame asks for the save: "Save this for your Iceland trip" over the aurora.
- **One payoff.** Letterbox to black and a held breath of silence, then the tilt-down over Gullfoss at true speed on the biggest hit (21.6 s).
- **Loop.** The music is out by 30.0 s and the film ends on the aurora, so TikTok's replay cuts straight back to the hook.
- **Storylines not built:** a friends-first cut that opens on the helmet huddle; a pure landscape cut with no text.

## Measured and only looked at

- `check`: 0 errors. Kept warnings: the four title typefaces are each on screen for 0.13 s (`line_unread`); that is the flicker, and the word holds for 1.9 s once it settles. The places scene holds four timed tags (`timeline_track_too_dense`).
- Safe zone: checked against TikTok's (`--safe-zone tiktok`); no findings.
- Looked at: the review sheets (beats, seams, phone width) and a one-frame-per-beat sheet of the rendered file.
- Sound was **measured, not heard**: loudness, peaks and where the hits land (`hyperframes audio` and an RMS envelope). Nobody has listened to this mix.

## Review rounds

1. Place tags were 42 px; raised to 48 px for phones.
2. First render: −11 LUFS, and the breath before the drop was filled by the riser and the impact's swell (−6 dB, so the drop did not stand out). Fixed: the riser stops 0.35 s early, the drop uses the instant impact, the title uses the swelling one, and the bed is 3 dB lower.
3. Final render: −13.1 LUFS, −1.1 dBFS peak; the breath before the drop measures −43 dB and the drop lands at −7 dB. The no-music file measures −11.5 LUFS.

## Weakest points

- The music is the synthesised score from `score_viral.py`. The HyperFrames sound guide advises against code-written music, and the HeyGen music catalogue needs a sign-in. For reach, post the no-music file with a trending TikTok sound.
- The footage is 720p landscape proxies, cropped to 9:16 and upscaled 2.7×. Camera originals through `edit.py --cut viral` would sharpen every shot.
- Place names are my identification from the footage: Gullfoss and Kerið are certain; **check Seljalandsfoss**, and whether you want the glacier named.
