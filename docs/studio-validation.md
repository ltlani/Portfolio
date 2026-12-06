# Personal studio validation

Status: complete-page source checks and independent visual review passed. Ready for local handoff; publication remains separate.

The revised brief is the acceptance source. The rejected Quartz composition is an intentional baseline, not a pixel-parity target. The review covers identity and visual impact, a compact four-project section, useful keyboard/touch interactions, factual copy, responsive layout and exact CV/contact destinations.

## Verification changes

- `studio.eslint.config.mjs` applies correctness rules to all application TypeScript/JavaScript. Retained Quartz source continues to use its original component rules. The previous all-application Quartz colour restriction is superseded by the user's bespoke-system direction, not silently disabled to hide errors.
- The Design.how checker scans all application source against `studio-tokens.css`. The fixed Studio palette is explicitly shared across themes because the retained but unused Quartz vendor source contains dark theme definitions. There is no new theme toggle.
- `graphic-paint.mjs` implements the token-mapping skill's graphical-artwork exception narrowly: only literal SVG paint attributes within the explicitly reviewed `StudioObject.tsx`. Surrounding UI styles and other SVG files remain scanned. Planted cases prove both sides.
- Local assets are checked across all source files. The supplied CV must retain SHA-256 `7af5164507f6c6b748c91de964b75fedea40e724d9ab34192730471b83f5edec`. Required public links and existing useful fragment destinations remain checked.
- Native links remain links. Primary-action links share the canonical `buttonVariants` styling; no fake button roles or nested controls were introduced for the checker.
- The old `trap/native-control` adoption rule is explicitly disabled for this bespoke system. It otherwise incorrectly demands the unused Quartz Button for the native email-copy action. Base UI manages tabs; the single copy action uses a labelled native button. Native semantics, invalid clickable elements, nested controls, contrast, keyboard behaviour and all other applicable checks remain covered. Planted native-control fixtures still prove that rule itself works.
- A scoped scanner correction recognises a media link's block layout when one class supplies `display:flex` and another supplies colour/padding. A new pair of fixtures proves that the block thumbnail passes while an inline button-style clone still fails.

## Checks completed during implementation

| Check | Result and scope |
| --- | --- |
| `node scripts/check-system.mjs --self-test` | 44 planted cases plus 16 auxiliary checks passed, including graphical paint, combined thumbnail classes and skip-link regression fixtures. |
| `node scripts/legacy.mjs --self-test` | Passed. New graphical-paint cases retain detection of adjacent UI colours and unreviewed SVG paint. |
| Studio ESLint planted `debugger;` via stdin | Failed with `no-debugger` as expected; proves application correctness rules run. No product file was created. |
| Pilot `node scripts/check-system.mjs --no-self-test --no-allowlist` | 25 source files, zero findings, zero allowlisted, after token consolidation. |
| Complete-page `npm run check` | Exit 0: seven local assets/CV references, exact URLs, unique IDs, all internal/legacy anchors, TypeScript and ESLint passed. |
| Complete-page `node scripts/check-system.mjs --no-self-test --no-allowlist` | Exit 0: 25 source files, zero findings, zero allowlisted. |
| `node scripts/legacy.mjs --zero import,raw,palette,mixed` | Exit 0: nine application files scanned, zero imports/raw colours/palette/mixed usage. Canonical vendor files remain separately guarded by the design checker. |
| `npm run build` | Exit 0 after the responsive keyboard-orientation fix: Vite production build, 231 modules; JS 304.80kB / 95.54kB gzip and CSS 27.35kB / 6.41kB gzip. Bundle size is not a measured runtime performance score. |
| Source palette contrast calculation | Ink/paper 12.87:1, muted/paper 5.07:1, cobalt/paper 5.40:1. Bright copper/paper 3.29:1 was unsuitable for small hover text; implementation now uses darker `--copper-text` for that role. |

## Browser and delivery evidence

The coordinator's actual browser inspection confirmed document width equal to client width at 320, 390, 768, 1440 and 1920px. The 15px difference between viewport and client width is the browser scrollbar, not page overflow. Measurements are saved in `.ui-review/final/responsive-dimensions.json`.

- Actual mode click and ArrowRight navigation changed selection and focus. Hero and abilities use the same selected mode.
- After a discovered orientation mismatch, desktop abilities now use vertical semantics: Down selected Operate and Up returned to Build. Mobile uses horizontal semantics with Right/Left. The saved desktop keyboard image shows a 3px accent focus ring. Skip-link Enter focused main and set its fragment.
- Actual reduced-motion state reported object transform `none` and HTML scrolling `auto`. Normal pointer movement produced approximately 1.1deg X / 1.8deg Y tilt. These checks are behaviour evidence, not a frame-rate or input-latency benchmark.
- The final browser error/warning log was empty during the coordinator's checks.
- Actual Copy email interaction showed its inline success state; browser clipboard contents exactly matched `me@ouadielaachkar.com`. Error recovery was source-reviewed and corrected so a later copy failure cannot retain a stale success state; denied-permission behaviour has not been simulated.
- The coordinator checked required rendered `href` destinations and local images with successful completion and nonzero natural width.
- Local HTTP GET of the CV returned 200, `application/pdf`, 74,444 bytes. The saved response `.design-system/tmp/verification/served-cv.pdf` has the same supplied SHA-256 stated above.

## Final visual evidence and limits

The independent reviewer opened actual desktop, tablet and mobile full-page/section captures. Final images are `.ui-review/final/desktop-full.png`, `tablet-full.png` and `mobile-full.png`; focus evidence is `desktop-keyboard.jpg`. The pilot name collision, mobile word separators, mobile overflow, orphaned contact arrow and tab-orientation mismatch were fixed and rechecked. The identified weakest section was improved with complete real screenshot previews, landscape tablet rows and a labelled robot capability sketch. Generic ability slogans were replaced with concrete titles. The final review is `.ui-review/2026-12-05-studio.md`.

No authentic personal or assembled-robot photograph was available; illustrations are intentional and are not represented as photographs. Physical devices, multiple browser engines, screen readers, CPU throttling, clipboard denial and Event Timing latency were not tested. No performance/accessibility score is claimed. There has been no production publication.
