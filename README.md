# future-human-1217 — teardown of WeChat Channels `AehVlQvuSQ`

4-language (ko/en/zh/ja) teardown of 李尚龙's 112-second vertical motion-typography
video **《未来人类会怎么样？》** — “Li Shanglong's AI” on 10,000 years of work,
2056's priciest summer camp, and the 2027 annual keynote “AI开始收账”.

- Live: https://dogebi.github.io/future-human-1217/
- Original share link: https://weixin.qq.com/sph/AehVlQvuSQ
- Author / channel: 李尚龙 · published 2026-11-27 15:51
- Snapshot date: 2026-12-17

## What is here

- `index.html` (ko), `en/index.html`, `zh/index.html`, `ja/index.html` — built by `scripts/build.py`
- `styles.css` — paper editorial sheet (yt-video-teardown-site v1.5 default) + dark-gold redrawn cards
- `assets/theme.js` — theme toggle + wide-table scroll wrappers
- `assets/frames/*.jpg` — 4 quoted frames (720×1280) at 0:02, 0:48, 0:56, 1:50; no people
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
python3 scripts/build.py
```

Unofficial study teardown, not affiliated with the author or WeChat. The historical and
futurological statements in the film are rhetorical; the page's fact-check notes flag them.
