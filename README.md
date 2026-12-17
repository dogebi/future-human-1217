# future-human-1217 — teardown of WeChat Channels `AehVlQvuSQ`

4-language (ko/en/zh/ja) teardown of 许龙焕's 112-second vertical motion-typography
video **《未来人类会怎么样？》** — “Xu Longhuan's AI” on 10,000 years of work,
2056's priciest summer camp, and the 2027 annual keynote “AI开始收账”.

- Live: https://dogebi.github.io/future-human-1217/
- Original share link: https://weixin.qq.com/sph/AehVlQvuSQ
- Author / channel: 许龙焕 · published 2026-11-27 15:51
- Snapshot date: 2026-12-17

## What is here

- `index.html` (ko), `en/index.html`, `zh/index.html`, `ja/index.html` — built by `scripts/build.py`
- `styles.css` — paper editorial sheet (yt-video-teardown-site v1.5 default) + dark-gold redrawn cards
- `assets/theme.js` — theme toggle + wide-table scroll wrappers
- `assets/frames/*.jpg` — 4 quoted frames (720×1280) at 0:02, 0:48, 0:56, 1:50; no people.
  **Retouched:** the on-frame `李尚龙` header on all four, the intro body line, and the 2027 CTA pill
  were composited to `许龙焕` by `scripts/rename_frames.py` (disclosed on the site).
- `motion/index.html` — deterministic 720×1280 kinetic-typography recreation of the original film from
  the latest site content (14 cards, 4 languages via `?lang=ko|en|zh|ja`, `?t=<sec>`, `?capture=1`).
  Single file, no external assets/CDN. Autoplays with play/pause/replay controls and language switch.
  Typing effect matches the source: a glowing gold cursor blinks at the end of the active line and each
  freshly typed character flashes bright for ~0.16 s before settling.
  Responsive: fills the viewport on desktop (height-fit vertical stage over a full-window starfield/ambient
  glow, compact bottom controls) and fills phones edge-to-edge (tall screens crop only the side padding;
  decorative frame pulls inward).
- `motion/future-human-motion.mp4` — 112.46 s, 720×1280, 24 fps, H.264/AAC, 6.5 MB; rendered frame by
  frame from `motion/index.html` (2,699 frames) with `scripts/render_motion.py`. Audio is typing-only:
  `scripts/make_audio.py` synthesises a short key click for each character actually typed (463 clicks over
  the 112.47 s timeline, 45 ms each, 32 ms minimum gap) and leaves every other moment silent — no BGM,
  no drone, no continuous pulse, no sampled material.
- `scripts/build.py` — one builder holding all four translations, the original Chinese card text and inline SVGs (10,000 card, 2056 card, 2027 end card)

The source mp4 is **not** hosted here. Frames are quotations; rights holders can request removal.

## Provenance

- Resolver `api.aiys.net/api/wxsph`: direct finder.video.qq.com mp4 (4.78 MB, expected 5,009,015 bytes;
  CDN cut twice, resumed with `curl -C -` until byte match), with Referer `https://channels.weixin.qq.com/`.
- ffprobe: 720×1280, 24 fps, H.264/AAC, 112.47 s (resolver's “1080p” is only a gear label).
- No caption track and **no narration**; the script is 41 lines of kinetic on-screen text.
  Chinese card text transcribed from full-res frames + rea-video OCR timeline.
- rea-video decompose (`--lang zh --ocr-lang zh --workers 2`): 2 shots, average 56.2 s, 1 dissolve,
  confidence 0.905 (no VLM); production mix by pixel statistics: code/template render 100%;
  voice ratio 0.0%; BGM 191.4 BPM (unconfirmed, likely library music) + 22 SFX;
  packaging: 41 text lines (hard in 19, type-on 15, scale pop 3), 4 SFX synced to text entrances.
  Palette sampled from frames: background #0e0d0a, accent gold #e4b552.

## Rebuild

```bash
python3 scripts/build.py          # static 4-locale teardown site
python3 scripts/make_motion.py    # motion/index.html
python3 scripts/make_audio.py     # ~/motion-work/typing.wav (typing-only clicks)
python3 scripts/render_motion.py --prepare
python3 scripts/render_motion.py --workers 4    # 2,699 frames -> ~/motion-work/frames
python3 scripts/render_motion.py --encode       # silent mp4
# then mux typing.wav into motion/future-human-motion.mp4
```

The 112.47-second motion piece uses the latest site content: name `许龙焕` everywhere, 14 scenes
matching the 14 cards / timestamps, four language variants, and the same palette (#0e0d0a / #e4b552).
Also mirrored in the `dogebi.github.io` root repo under `future-human-1217/`.

Unofficial study teardown, not affiliated with the author or WeChat. The historical and
futurological statements in the film are rhetorical; the page's fact-check notes flag them.
