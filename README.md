<p align="center">
  <img src="assets/hero-studio-monitor.jpg" alt="A cinema scroll website built with the Cinema Scroll Web agent skill, shown on a studio monitor" width="100%">
</p>

# Cinema Scroll Web — Agent Skill for Apple-Style Scroll Websites

**Tell your coding agent "build a cinema scroll landing page for my product" and get the Apple product-page feel: a full-screen stage where video plays as you scroll, not another boxed SaaS template.**

<p align="center">
  <img src="assets/demo-autolister-scroll.gif" alt="Live scroll recording of autolister.eu, a landing page built with this skill: the scroll-scrubbed hero, chapter rail and floating cards" width="640"><br>
  <sub>Live scroll recording of <a href="https://autolister.eu/en">autolister.eu</a>, built with this skill.</sub>
</p>


A step-by-step skill for AI coding agents (Claude Code, Codex, Antigravity, Hermes, zCode/GLM, OpenCode) to design and ship full-viewport scroll-scrub cinema websites with:

- **Zero SaaS template boilerplate** — full-bleed `100dvh` sticky stage from pixel 0
- **Generated 3D sunlit studio backdrops** with an uncluttered center safe-zone
- **Seam-locked H.264 scroll-scrub MP4s** (`scripts/scroll-scrub-video.sh`: GOP-8 desktop + GOP-4 720p mobile + exact first-frame posters, scrubbed via Blob URLs)
- **Centered interactive 3D centerpiece** with Apple fluid spring/momentum/rubber-band physics and DPR Canvas 2D particle FX
- **Cache-safe static server (`scripts/serve.py`)** preventing RFC 9111 browser heuristic disk caching
- **Mandatory Playwright visual + functional QA gate** across desktop (`1440×900`) and mobile (`390×844`)

## Install (one-liner)

Install across Claude Code, Codex, Cursor, Windsurf, Antigravity, OpenCode, and Hermes via **[skills.sh](https://skills.sh)**:

```bash
npx skills add timurabi3/cinema-scroll-web-agent-skill
```

<details>
<summary><b>Manual git clone + symlinks</b></summary>

```bash
git clone https://github.com/timurabi3/cinema-scroll-web-agent-skill.git ~/.agents/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.claude/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.codex/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.hermes/skills/cinema-scroll-web
ln -sfn ../../.agents/skills/cinema-scroll-web ~/.zcode/skills/cinema-scroll-web
ln -sfn ../../../.agents/skills/cinema-scroll-web ~/.gemini/config/skills/cinema-scroll-web
```

</details>

## Contents

- `SKILL.md` — 7-step design & engineering workflow
- `references/scroll-scrub-engine.md` — CSS/JS invariants for the Blob-URL MP4 scrub controller & Apple spring physics
- `scripts/scroll-scrub-video.sh` — deterministic `ffmpeg` encoder for desktop/mobile scroll-scrub clips & posters
- `scripts/serve.py` — zero-dependency static server with strict HTML `no-cache` headers

## License

MIT © Timur Oral
