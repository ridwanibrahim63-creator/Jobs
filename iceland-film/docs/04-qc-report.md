# Quality-control report

File: `exports/iceland_final_9x16.mp4`

## Technical (measured on the exported file)

| Check | Result |
|---|---|
| Container / codecs | MP4 (faststart), H.264 High, AAC-LC |
| Resolution / aspect | 1080×1920, 9:16 |
| Frame rate | 30 fps constant, 1116 frames |
| Duration | 37.2 s |
| Video bitrate | 14.0 Mbps (66 MB) |
| Audio | 48 kHz stereo, 256 kbps, −12.8 LUFS integrated, −1.0 dBFS peak |
| Colour tags | Rec.709, yuv420p |
| Black frames | None except three intended ones: the letterbox close before the drop (0.1 s), the dip between sunset and aurora (0.13 s) and the final fade-out |
| Watermarks | None |
| Source footage | Untouched (read-only) |

## How it was reviewed

I reviewed the export as stills: one frame per beat for the whole film (`docs/contact-sheet.jpg`), full-resolution crops, and frame-by-frame strips across each transition. **I cannot play video or hear audio**, so motion feel and the soundtrack are verified by construction and measurement (cut positions, loudness, waveform), not by watching and listening. Please treat a real playback on your phone as the final check.

## Creative checks

| Question | Finding |
|---|---|
| Does the first second grab? | Map punch-in from frame 1, strobe from 0.6 s, hero shot and first impact at 2.4 s. |
| Built on the strongest shots? | 21 shots, all from the top of the ranking; the two weakest images of the last version are gone. |
| Does it use the references' language? | Hard cuts only; strobe then two-beat rhythm; held title; match cut; letterbox close; one long hold. See `03-timeline.md`. |
| Grade consistent? | Yes. With the Fuji clips cut, every remaining source grades cleanly. |
| Repeated shots? | Only the strobe previews, by design. |
| Story coherent? | Map → road → setting up and flying → friends and places → Gullfoss build → payoff → sunset → northern lights. |
| Ending deliberate? | Silhouette, bloom to white, sun on the lake, dip to black, aurora, fade with a 2.6 s audio tail. |
| TikTok safe areas? | Title at 25–34% of the height, centred. Subjects kept in the central column. |

## Review rounds on this version

**Round 1 (half-resolution preview).**
1. The held title crossed onto the car-follow shot, where it sat on the horizon and was hard to read → the title now holds onto the drone-setup photo, which has clean sky behind it.
2. Three photos ran back to back (3.6 s of stills) → reordered so no more than two are adjacent, with the crater and Seljalandsfoss video between.

**Round 2 (full resolution).**
3. **Photos were cross-fading between their start and end framing instead of moving.** It showed as a double exposure on the crew pan and as softness on every other photo. This defect was also in the previous version I sent. Fixed: each photo frame is now a single sharp crop, and the pan is clean.

**Earlier rounds, still in force:** ghosting on the drop removed (plays at true speed), motion-interpolated blur on the two sped-up shots, bitrate capped at 14 Mbps.

## Known limitations

- **Resolution.** The supplied files are 720p landscape proxies. A 9:16 crop uses about 405×720 pixels of each frame, upscaled 2.7× to 1080×1920. It holds up at phone size with a light sharpen and fine grain, but it is visibly softer than native footage would be. Dropping the camera originals into the source folder and re-running `edit.py` fixes this with no other changes.
- **References are 16:9; the film is 9:16** as the brief specifies. Say if you want a landscape version.
- **Six shots are photos** with added movement. They are sharp, but they are stills, and the film ends on one (the aurora).
- **The match cut is approximate.** The two figures are framed alike with an arm raised, but they are different people at different scales; it reads as a rhyme rather than a seamless join.
- **Soundtrack is synthesised** (pad, felt-piano motif, drums, impacts, wind and water). It is original and safe to publish, but it is not a recorded or mastered piece of music, and I could not listen to it. If you prefer a licensed track or a TikTok sound, cut points are on a 100 BPM grid: a 100 BPM track will line up directly.
- **Camera audio is not used**, for the reason given in the inventory.
- **Slow motion** is limited to the final shot because all footage is 30 fps.
