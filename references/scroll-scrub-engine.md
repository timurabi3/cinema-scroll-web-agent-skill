# Scroll-Scrub Engine & Centerpiece Reference Architecture

Use this reference when wiring the sticky `100dvh` cinema stage, Blob-URL MP4 scrub controller, and Apple-spring interactive centerpiece.

## 1. Sticky Stage + Outer-Margin Chapters CSS Contract

```css
.cinema-journey { position: relative; isolation: isolate; }
.cinema-stage {
  position: sticky; top: 0; z-index: 1;
  width: 100%; height: 100dvh; overflow: hidden;
}
.ss-media, .ss-layer, .ss-layer picture, .ss-poster, .ss-video {
  position: absolute; inset: 0; width: 100%; height: 100%;
}
.ss-poster, .ss-video { display: block; object-fit: cover; object-position: 50% 50%; }
.ss-layer { margin: 0; opacity: 0; will-change: opacity; }
.ss-layer:first-child { opacity: 1; }
.ss-layer[data-video-painted="true"] .ss-poster { visibility: hidden; }

.centerpiece {
  position: absolute; left: 50%; top: 50%; z-index: 4;
  transform: translate3d(-50%, -50%, 0);
  perspective: 1100px; pointer-events: none;
}
.cinema-chapters { position: relative; z-index: 5; margin-top: -100dvh; pointer-events: none; }
.chapter {
  min-height: 118dvh; display: flex; align-items: center;
  padding: 96px 108px 96px clamp(24px, 4vw, 64px); /* 108px right clears vertical rail */
}
.chapter-grid {
  width: 100%; max-width: 1380px; margin-inline: auto;
  display: grid; grid-template-columns: minmax(270px, 375px) minmax(240px, 1fr) minmax(270px, 365px);
  gap: 24px; align-items: center;
}
.chapter-copy, .chapter-hud { pointer-events: auto; position: relative; }
```

## 2. Blob-URL Scroll-Scrub Video Invariants (JS)

- Fetch same-origin MP4s to Blob URLs (`URL.createObjectURL(blob)`) so `video.currentTime` stays seekable even when CDN byte-range responses vary.
- Mount `<video muted playsinline preload="auto">` only for the active and adjacent world segments.
- Set `layer.dataset.videoPainted = "true"` inside a `{ once: true }` `"seeked"` listener so the exact first-frame poster stays visible until a real decoded frame paints (zero black flashes).
- Coalesce seeks: skip setting `video.currentTime` while `video.seeking` is true or when `Math.abs(video.currentTime - targetTime) <= epsilon` (`0.009` desktop, `0.024` mobile).
- Prime muted inline videos on the first `pointerdown` / `touchstart` event for iOS Safari (`video.play().then(() => video.pause())`).
- Skip all video fetches under `window.matchMedia("(prefers-reduced-motion: reduce)").matches`.

## 3. Apple Fluid Spring Physics on the Centerpiece

```js
const rubberband = (over, dim, c = 0.55) => (over * dim * c) / (dim + c * Math.abs(over));
const project = (v, d = 0.996) => ((v / 1000) * d) / (1 - d);
```

- Track 1:1 pointer drag with `element.setPointerCapture(e.pointerId)` and keep the last 5 `{ x, y, t }` samples.
- On release with movement `< 8px`: trigger a cute squash-stretch pat reaction + DPR Canvas particle burst.
- On flick release: compute velocity `(last - first) / dt`, project resting target via `project(v)`, clamp softly, and integrate a critically damped spring (`stiffness: 165, damping: 19`) in the unified `requestAnimationFrame` loop before smoothly settling back to center.

## 4. Generating Seamless 3-Clip World Chains with `ffmpeg`

```bash
# Clip 1: World 1 dolly zoom -> 0.85s fade into World 2 frame 0
ffmpeg -v error -y -loop 1 -t 5 -i world1.jpg -loop 1 -t 1.2 -i world2.jpg \
  -filter_complex "
    [0:v]scale=3840:2160,zoompan=z='1+0.14*(on/150)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)-18*(on/150)':d=150:s=1920x1080:fps=30,format=yuv420p[a];
    [1:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p[b];
    [a][b]xfade=transition=fade:duration=0.85:offset=4.15,trim=duration=5.0,setpts=PTS-STARTPTS[v]
  " -map "[v]" -c:v libx264 -crf 14 -pix_fmt yuv420p raw-leg1.mp4

# Clip 3 (final clip, single input image — NEVER -loop 1 without trim!):
ffmpeg -v error -y -i world3.jpg \
  -filter_complex "scale=3840:2160,zoompan=z='1+0.13*(on/150)':x='iw/2-(iw/zoom/2)-14*(on/150)':y='ih/2-(ih/zoom/2)+10*(on/150)':d=150:s=1920x1080:fps=30,format=yuv420p" \
  -t 5 -c:v libx264 -crf 14 -pix_fmt yuv420p raw-leg3.mp4
```
