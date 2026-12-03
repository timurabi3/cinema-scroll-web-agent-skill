# Cinema Scroll Web — Agent Skill

A step-by-step skill for AI coding agents (Claude Code, Codex, Antigravity, Hermes, zCode/GLM, OpenCode) to design and ship full-viewport scroll-scrub cinema websites with:

- **Zero SaaS template boilerplate** — full-bleed `100dvh` sticky stage from pixel 0
- **Generated 3D sunlit studio backdrops** with an uncluttered center safe-zone
- **Seam-locked H.264 scroll-scrub MP4s** (`scripts/scroll-scrub-video.sh`: GOP-8 desktop + GOP-4 720p mobile + exact first-frame posters, scrubbed via Blob URLs)
- **Centered interactive 3D centerpiece** with Apple fluid spring/momentum/rubber-band physics and DPR Canvas 2D particle FX
- **Cache-safe static server (`scripts/serve.py`)** preventing RFC 9111 browser heuristic disk caching
- **Mandatory Playwright visual + functional QA gate** across desktop (`1440×900`) and mobile (`390×844`)

## Install

```bash
git clone https://github.com/timurabi3/cinema-scroll-web.git ~/.agents/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.claude/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.codex/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.hermes/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.zcode/skills/cinema-scroll-web
ln -sfn ../../../.agents/skills/cinema-scroll-web ~/.gemini/config/skills/cinema-scroll-web
```

## Contents

- `SKILL.md` — 7-step design & engineering workflow
- `references/scroll-scrub-engine.md` — CSS/JS invariants for the Blob-URL MP4 scrub controller & Apple spring physics
- `scripts/scroll-scrub-video.sh` — deterministic `ffmpeg` encoder for desktop/mobile scroll-scrub clips & posters
- `scripts/serve.py` — zero-dependency static server with strict HTML `no-cache` headers

## License

MIT © Timur Oral
