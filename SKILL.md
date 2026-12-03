---
name: cinema-scroll-web
description: Step-by-step blueprint for building $200k-tier full-viewport scroll-scrub cinema websites with a centered interactive hero/product stage, generated 3D sunlit studio backdrops encoded as GOP-8/GOP-4 scroll-scrub MP4s, Apple spring physics, DPR Canvas particles, zero SaaS box clutter, and cache-safe deployment. Use when designing or redesigning flagship product landing pages that must look bespoke, editorial, tactile, and animated on scroll.
---

# Cinema Scroll Web — Full-Viewport Center-Stage Design & Engineering Playbook

A complete, repeatable step-by-step system for building flagship websites that escape the generic AI SaaS template (no boxed two-column hero, no clunky white pill navbar, no endless bento card grids). Instead, the **entire `100dvh` viewport** becomes a living, sunlit, full-bleed 3D studio stage where the product or character stays **anchored dead-center** as the user scrolls through chapters — backed by scroll-scrubbed H.264 MP4 camera flights, Apple-grade spring physics, and DPR-aware Canvas 2D effects.

---

## Core Design Philosophy (Non-Negotiable Rules)

1. **Kill the SaaS Template Skeleton:** Never open with a floating boxed navbar + left text / right card + 3-column bento wall. Start at pixel 0 with a full-bleed `100dvh` sticky stage (`position: sticky; top: 0; height: 100dvh;`).
2. **Center-Stage Safe-Zone Discipline:** Keep the middle **42% of the viewport completely clear** for the centerpiece subject (product, character, protocol visual, or transformation rig). Chapter typography and compact frosted-glass micro-HUDs glide strictly along the **outer left and right margins** on desktop, and sit cleanly in the lower half on mobile (`<= 920px`).
3. **One Cohesive Tactile Palette (Light Ceramic Default):** Avoid muddy dark-mode `#000`/`#0e0f0c` CRT walls and synthetic AI purple-blue neon gradients unless the brand explicitly mandates dark mode. Favor warm sunlit porcelain/ivory grounds (`#FAF6F0`, `#F5F6F3`), espresso or charcoal inks (`#1F1917`), soft cocoa/slate secondary copy (`#594B45`), and **one calibrated signature accent** plus low-saturation chapter aura washes (`< 18%` tint).
4. **Zero Emojis Anywhere:** Never place Unicode emojis in HTML, CSS, JS, or alt text. Use crisp `1.6px` stroke inline SVG icons or bespoke generated artwork.
5. **Expressive Local Typography (No Inter/Roboto/Arial):** Pair a sculpted geometric display face (`Bricolage Grotesque`, `Plus Jakarta Sans`, `Cabinet Grotesk`, or `Satoshi`) with a clean UI sans and a tabular monospace (`JetBrains Mono`) bundled locally as `.woff2` files for instant paint and zero third-party font tracking.
6. **Hardware-Accelerated Motion & Apple Fluid Physics:**
   - Animate **only** `transform` and `opacity` — never `top`/`left`/`width`/`height` or `transition: all`.
   - Never start entrances from `scale(0)` — use `scale(0.92–0.96) + opacity: 0`.
   - Use custom curves (`cubic-bezier(0.23, 1, 0.32, 1)` for UI ease-out, `cubic-bezier(0.32, 0.72, 0, 1)` for spring-like panels) and real JS spring dynamics (`setPointerCapture`, exponential momentum projection `project(v, 0.996)`, soft `rubberband()` boundary damping) for interactive centerpiece dragging.
   - Gate hover interactions behind `@media (hover: hover) and (pointer: fine)` and ship `@media (prefers-reduced-motion: reduce)` + `@media (prefers-reduced-transparency: reduce)` from day one.
7. **Detail Lives in a Slide-Over Drawer, Never Bloat:** Long reference tables (e.g., 34 tools, full protocol schemas, full API specs) belong in a crisp on-demand frosted slide-over drawer (`#detail-drawer`), keeping the scroll journey clean and cinematic.

---

## Step-by-Step Build Pipeline

Follow all 7 steps in exact order. Do not skip visual verification or cache-control hygiene.

### Step 1 — Concept & Chapter Architecture (`DESIGN.md`)
Write a concise `DESIGN.md` locking:
- **Movement & Palette:** Exact hex tokens for ground, ink, muted copy, singular accent, and per-chapter ambient aura tints.
- **Chapter Spine (5–9 chapters):** Every scroll chapter maps **one centered visual state/subject** to **one real product capability** (never vague marketing fluff).
- **3 World Backdrops:** Group the chapters into 3 cohesive 16:9 studio environments that share the same lighting grammar, camera elevation, and surface finish while evolving gently in mood as the user scrolls.

### Step 2 — Generate 3 Cohesive 3D Studio World Plates
Generate 3 matching widescreen (`16:9`) 3D studio environment images (via `image-generator` or `higgsfield generate create` if available):
- **World Grammar Lock:** Keep the exact same studio photography register across all 3 prompts (e.g., matte ceramic curves, frosted translucent glass arches/ribbons, subtle sunlit window caustics, silky shallow depth of field).
- **Mandatory Composition Rule:** Always instruct: *"Leave the entire center 50% of the frame completely open, calm, bright, and uncluttered with a soft diffused luminous glow so a foreground subject can float prominently in the dead center. NO text, NO letters, NO logos, NO characters."*
- **Inspect every generated image** before encoding. Re-roll any image with clutter in the center or baked-in text.

### Step 3 — Encode Seam-Locked Scroll-Scrub MP4s (`scripts/scroll-scrub-video.sh`)
Turn the 3 studio plates into 3 seamless 5-second (`150` frames @ `30 fps`) forward-gliding camera-flight clips where Clip 1 dissolves smoothly into Clip 2's exact opening frame and Clip 2 dissolves into Clip 3's exact opening frame:
1. Build raw 1080p dolly-flight clips (`zoom 1.00 → 1.14`, subtle vertical/horizontal camera drift) using `ffmpeg`:
   - **Critical `ffmpeg` pitfall:** Pass a single image input (`-i "$W3"`, NOT `-loop 1 -t 5 -i "$W3"`) into `zoompan=d=150`, or add explicit `trim=duration=5.0` — otherwise `zoompan` multiplies frames and produces a huge multi-minute file.
2. Encode every clip with `bash scripts/scroll-scrub-video.sh`:
   - `desktop`: 1080p, H.264 `yuv420p`, `CRF 20`, **GOP 8** (`-g 8 -keyint_min 8 -sc_threshold 0`), audio stripped (`-an`), `+faststart`. Target total desktop chain: **<= 15 MB**.
   - `mobile`: max 720p, `CRF 23`, **GOP 4** (`-g 4 -keyint_min 4 -sc_threshold 0`), `+faststart` for fast mobile seeks. Target total mobile chain: **<= 5 MB**.
   - `poster`: extract exact first frame (`-ss 0 -frames:v 1`) from **both** the encoded desktop MP4 and the encoded mobile MP4 so first paint matches frame 0 pixel-for-pixel (never show a black video box).

### Step 4 — Build the Full-Viewport Center-Stage Layout & Motion Engine
Consult `references/scroll-scrub-engine.md` for the exact JS/CSS patterns:
1. **Minimal Transparent Top Chrome (`.hud-top`):** Left = floating brand pill; Center = live chapter telemetry (`01 / 06 · CHAPTER` + hairline progress bar); Right = optional detail-drawer trigger + compact pill CTA. Zero opaque full-width header bar.
2. **Sticky `100dvh` Cinema Stage (`.cinema-stage`):**
   - **Layer 0 (`.ss-media`):** `<figure class="ss-layer">` stack with responsive `<picture>` first-frame posters; client JS fetches same-origin MP4s to **Blob URLs** (`URL.createObjectURL(blob)`), mounts `<video muted playsinline>`, hides the poster ONLY after `seeked` paints (`data-video-painted="true"`), coalesces seeks while `video.seeking === true`, primes videos on first touch for iOS, and skips all video fetches under `prefers-reduced-motion`.
   - **Layer 1 (`.cinema-halo`):** Radial aura tint behind the center stage smoothly reflecting the active chapter.
   - **Layer 2 (`.cinema-fx`):** Full-viewport DPR-aware `<canvas>` emitting lightweight per-chapter ambient & click-burst particles (paused cleanly under `prefers-reduced-motion`).
   - **Layer 3 (`.centerpiece`):** Anchored dead-center (`left: 50%; top: 50%`), hosting the monumental dual-layer crossfade/3D-morph subject rig (`--prev` / `--curr`) with soft pedestal shadow, continuous scroll buoyancy, and interactive **Apple Spring drag/flick/click-to-pat physics**.
   - **Right-Edge Vertical Chapter Rail (`.pet-rail`)** + **Optional Bottom State/Mode Pearl Dock (`.state-dock`)**.
3. **Scroll-Flowing Margin Chapters (`.cinema-chapters`, `margin-top: -100dvh`):**
   - 3-column desktop grid: `minmax(270px, 375px) minmax(240px, 1fr) minmax(270px, 365px)` with `padding-right: 108px` so right-hand cards NEVER collide with the right-edge chapter rail.
   - Soft radial frosted-porcelain halos (`::before`) behind editorial typography for effortless legibility over animated video.
   - Alternate copy left/right across chapters; place compact **real interactive capability widgets** (working toggles, live demos, language/policy switchers, copy buttons) opposite the copy.
4. **Finale Sanctuary (`.finale`, `z-index: 10`):** Slides cleanly up over the end of the cinema stage with a gathered centerpiece visual, primary conversion CTA, concise 3-step quickstart, verification/checksum info, and minimal footer.
5. **Mobile Collapse (`<= 920px`):** Hide desktop telemetry and right rail; pin `.centerpiece` to `top: 26%` at `172px`; pad chapters `padding-top: 47dvh` in a single-column stack; enforce `white-space: nowrap` on top pills so nothing wraps awkwardly or overflows horizontally.

### Step 5 — Cache-Busting & Server Cache-Control Hygiene
Never deploy static sites behind bare `python3 -m http.server` without `Cache-Control` headers — browsers apply RFC 9111 heuristic disk caching (10% of file age) and will keep serving weeks-old `index.html` without even querying the server!
1. Use **versioned asset filenames** (`styles.v4.css`, `app.v4.js`) whenever shipping a major redesign so Cloudflare/CDN edge caches cannot serve stale CSS/JS.
2. Serve static sites with `scripts/serve.py` (or equivalent Nginx/Node headers):
   - `/` and `*.html` → `Cache-Control: no-cache, no-store, must-revalidate`, `Pragma: no-cache`, `Expires: 0`
   - Versioned `.v*.css`, `.v*.js`, `.woff2`, `.mp4` → `Cache-Control: public, max-age=31536000, immutable`

### Step 6 — Mandatory Playwright Visual & Functional Verification Gate
Before deploying live, serve locally and run headless Playwright checks across **Desktop (`1440×900`, 2x DPR)** and **Mobile (`390×844`, 2x DPR)**:
- Assert **0 console errors**, **0 uncaught page errors**, **0 failed network requests (`>= 400`)**.
- Assert **0 horizontal overflow** (`document.documentElement.scrollWidth <= window.innerWidth`) on both desktop and mobile.
- Scroll through every chapter and confirm active chapter telemetry updates, all 3 scroll-scrub `<video>` elements mount cleanly, and interactive controls + drawer work.
- **Visually inspect screenshots** of Hero, mid-scroll chapters, Finale, and Mobile — fix any rail collisions, text wrapping, contrast dips, or overlapping pills before shipping.

### Step 7 — Deploy, Verify Live Headers & Clear Any Stale Browser Cache
1. Back up the existing live directory/unit before overwriting.
2. Sync cleanly (`rsync -av --delete` for static sites, or clean Docker rebuild for SSR apps).
3. Verify live production via `curl -sSLI` for `HTTP/2 200`, `cache-control: no-cache, no-store, must-revalidate` on HTML, and `HTTP/2 200` on versioned CSS/JS/MP4 assets.
4. Open/verify in a real browser (and evict any stale pre-fix disk cache on open tabs).
