# Portfolio verification

Preview the [feedback strips](http://127.0.0.1:4187/#testimonials), [selected work](http://127.0.0.1:4187/#work) or [contact film](http://127.0.0.1:4187/#contact).

## Build and content

`npm run check` verified 36 local asset and CV references, contact links, fragment IDs, TypeScript and ESLint. The supplied CV retains SHA-256 `7af5164507f6c6b748c91de964b75fedea40e724d9ab34192730471b83f5edec`.

The static build passed browser checks at 1440 × 900, 1366 × 768, 768 × 1024, 390 × 844, 320 × 568 and 844 × 390. The tested page and Verba dialog had no reported WCAG A/AA axe violations, page exceptions or horizontal overflow in those Chrome viewports. [Build verification](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/portfolio-polish/production.json>)

## About and testimonials

The About artwork was checked from 320 to 3440 pixels wide. Its transparent base carries the desk, chair and floor shadows. A masked 178 KB H.264 layer animates the programmer and screen. Checks covered playback, leaving and re-entering the section, and the still under reduced motion. Sampled background pixels outside the shadows matched the page color during playback. [Before and after](<C:/Users/ouadie/AppData/Local/Temp/about-shadow-review/shadow-comparison.jpg>)

The client row reproduces Austin Julio Broughton’s supplied message. The two other rows reproduce three YouTube comments and two Reddit comments. Each public comment was checked against its original author and wording. All six avatars are served locally. The Verba Discord reviews channel was verified through a read-only API request and linked for members. [Sources and context](components/testimonials.md)

The static site was checked at phone, tablet and desktop widths. The single client entry has no carousel controls. Both multi-entry rows support keyboard navigation and wrapping. Current Chrome snapped to the second entry during native touch checks on both rows. An older Chromium headless shell occasionally stopped between slides during the same mixed keyboard and touch sequence. The skip link was checked on first Tab and in the tall mobile capture. [Browser evidence](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/real-reviews/qa>)

## Selected work and dialogs

Chrome cycled through the three featured projects on desktop and phone with measured intervals between 3.005 and 3.014 seconds. The browser reported the directional arrival animation for each project and the page stayed at the same scroll position. The standalone playback button is gone. [Timing results](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/kestrel-footer/gallery.json>)

The landing, dashboard, Explore and status captures each measured 1920 × 1080 pixels. Their smaller versions each measured 960 × 540 and retain the same framing. Chrome at three viewport widths, Firefox desktop and WebKit phone passed gallery flip, tab selection, opening original images and focus restoration checks. [Rendered views](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/atelier/audit/verba-widescreen/portfolio-review.jpg>) · [Capture sources and delivery](components/verba-inspector-media.md)

The compact Verba dialog fit all 12 tested viewport sizes at default text size, including a 1366 × 768 laptop and a 667 × 375 landscape phone. In short landscape viewports the tabs and image sit alongside the text. The images retain their keyboard-accessible links to the originals. [Dialog measurements](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/atelier/audit/compact-inspector/after.json>)

## Contact film and footer

The continuous crown measures about 40 pixels at the sides of a 1440-pixel page and 11 pixels on a 390-pixel phone. Model bounds were checked over all 288 frames against 14 viewports ranging from 320 to 5120 CSS pixels. Both Kestrel views stayed inside the visible scene with at least 15 pixels to spare. The reduced-motion state shows the corresponding poster.

FFmpeg decoded all 864 final frames across the three video files. Chromium played the film at 320, 390, 768, 1440 and 3440 pixels and selected a new source when resized across its breakpoints. Firefox and WebKit also played the phone rendition. [Film and poster comparison](<C:/Users/ouadie/AppData/Local/Temp/portfolio-contact-crown-review/contact-final-frames.jpg>)

The GitHub, LinkedIn and Website links form a centered row. The revised footer places Download CV at the left endpoint of the rule and Back to top at its right endpoint at all four tested widths. The CV link returned a PDF and Back to top returned to the hero. [Film measurements](<C:/Users/ouadie/Documents/Codex/portfolio-reference-study/kestrel-footer/results.json>)

[Full desktop capture](review/desktop.png) · [Full mobile capture](review/mobile.png)
