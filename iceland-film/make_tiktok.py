#!/usr/bin/env python3
"""Write tiktok/index.html, the HyperFrames root, from tiktok/assets/shots/shots.json.

The root holds only the footage clips, the scene hosts, the music, the ambience and the
sound effects. Run after `python3 edit.py --cut viral`. The HTML it writes is ordinary
static markup, so it can be edited in the HyperFrames desktop app afterwards.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.join(HERE, "tiktok")
FRAME = 1 / 30

# scene hosts: id, start, duration
SCENES = [("hook", 0.0, 2.4), ("title", 3.0, 2.4), ("places", 12.0, 8.4), ("cta", 27.6, 2.4)]

# sound effects: id, file, the picture time it lands on, the file's measured peak, volume,
# optional (media_start, duration). Each peak lands one frame after its picture.
SFX = [
    ("sfx-strobe", "whoosh", 1.2, .162, .32, None),
    ("sfx-title", "impact-bass-2", 2.4, 1.986, .6, None),     # swells under the hook, hits the title
    ("sfx-crater", "whoosh-cinematic", 13.2, 2.503, .25, (1.9, 1.4)),
    ("sfx-gullfoss", "whoosh-short", 18.6, .162, .28, None),
    ("sfx-riser", "riser", 21.6, 3.472, .34, (0.0, 3.09)),    # stops 0.35 s early: a held breath
    ("sfx-drop", "impact-bass-1", 21.6, .073, 1.0, None),    # instant hit out of the silence
    ("sfx-whiteout", "whoosh-cinematic", 26.4, 2.503, .21, None),
]
DUR = {"whoosh": .575, "whoosh-short": .575, "whoosh-cinematic": 5.544, "riser": 10.032,
       "impact-bass-1": 2.116, "impact-bass-2": 2.592}


def main():
    man = json.load(open(os.path.join(PRJ, "assets", "shots", "shots.json")))
    total = round(man["total"], 3)
    clips, z = [], 0
    for i, s in enumerate(man["shots"]):
        z += 1
        clips.append(
            f'      <video id="shot-{i:02d}" class="clip" src="{s["file"]}" muted playsinline\n'
            f'        data-start="{s["start"]}" data-duration="{s["duration"]}" data-track-index="0"\n'
            f'        style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
            f'object-fit:cover;z-index:{z}"></video>')
    hosts = []
    for sid, start, dur in SCENES:
        z += 1
        hosts.append(
            f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"\n'
            f'        data-start="{start}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics"\n'
            f'        data-width="1080" data-height="1920" style="z-index:{z}"></div>')
    audio = [
        '      <audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" '
        f'data-duration="{total}" data-track-index="2" data-volume="0.7"></audio>',
        '      <audio id="ambience" class="clip" src="assets/audio/ambience.wav" data-start="0" '
        f'data-duration="{total}" data-track-index="3" data-volume="0.5"></audio>',
    ]
    lanes = []                                   # (end, lane) so overlapping effects get a new lane
    for sid, name, at, peak, vol, trim in sorted(SFX, key=lambda x: x[2] + FRAME - x[3] + (x[5] or (0,))[0]):
        ms, d = trim if trim else (0.0, DUR[name])
        start = round(at + FRAME - (peak - ms), 3)
        end = start + d
        lane = next((ln for ln, e in enumerate(lanes) if e <= start), None)
        if lane is None:
            lanes.append(end); lane = len(lanes) - 1
        else:
            lanes[lane] = end
        extra = f' data-media-start="{ms}"' if ms else ""
        if sid == "sfx-riser":
            extra += ' data-fade-out="0.12"'
        audio.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{name}.mp3" data-start="{start}" '
                     f'data-duration="{round(d, 3)}"{extra} data-track-index="{4 + lane}" '
                     f'data-volume="{vol}"></audio>')
    html = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Iceland — 30 s TikTok</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0b1016; }}
      #main {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="main" data-composition-id="main" data-start="0" data-duration="{total}"
      data-width="1080" data-height="1920">
      <!-- footage: graded shots from edit.py --cut viral, cut on a 100 BPM grid -->
{chr(10).join(clips)}
      <!-- type -->
{chr(10).join(hosts)}
      <!-- sound: music and ambience stems from score_viral.py; effects are bundled Pixabay files -->
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    open(os.path.join(PRJ, "index.html"), "w").write(html)
    print("wrote index.html:", len(clips), "shots,", len(SCENES), "scenes,", len(audio), "audio clips,", total, "s")


if __name__ == "__main__":
    main()
