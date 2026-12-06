# Rebuild validation

Reviewed on 5 December 2026. Local preview: http://127.0.0.1:4181/. Branch: `redesign/quartz`. The original checkout and deployed website were not changed.

## Implemented scope

The complete portfolio includes introduction, Verba product exploration and engineering responsibilities, the robot head, Austin Julio Broughton's website, additional projects, About and direct contact. Existing useful section hashes and the downloadable CV remain available. No empty detail pages or pretend contact submission were introduced.

Quartz is the new visual source of truth. The requested changes to composition, typography, palette, navigation and media are intentional; the old screenshots are not pixel-parity targets. See `design.md`, `component-sources.md` and `research.md` for design rules and evidence.

## Checks

| Check | Result |
| --- | --- |
| `npm run check` | Passed: source/asset checks, TypeScript and Quartz ESLint |
| `npm run build` | Passed: production output in `build/` |
| Design-token scanner | 22 files; zero failing or allowlisted findings |
| Legacy import, mixed-style, raw-value and palette checks | Zero findings across six application caller files |
| Scanner self-tests | 40 planted cases and 16 checks passed; legacy self-test passed |
| Built HTTP artifact | Root, PDF, favicon, project WebP media, compiled JS and CSS returned HTTP 200 |
| CV preservation | Public and built PDF match the supplied CV byte-for-byte |
| Browser console | No error or warning entries during the reviewed local interactions |

## Rendered and interaction review

Actual screenshots were opened and reviewed at approximately 1440px desktop, 768px tablet and 390px mobile. Additional page-width probes at 320px, 1280px and 1920px found no horizontal overflow. An independent agent reviewed the screenshots against the brief and installed Design.how `ui-review` guidance.

Observed browser checks: native destination links; product tab selection with arrow keys; titled media expansion; Escape closing and focus return; keyboard scrolling inside enlarged mobile media; a visible keyboard focus ring; skip-link focus reaching the main element; and contact-copy success feedback. Exact destination URLs and CV bytes were checked separately. No message was sent.

Reduced-motion emulation produced static transitions and automatic anchor scrolling; the emulation and temporary viewport override were reset after review. Measured body-text contrast was approximately 9.53:1 on paper and 8.92:1 on the grey section surface. These are checks of those text/background pairs, not a whole-site accessibility score.

Review fixes included missing Tailwind heading utility generation, native anchor semantics, larger image inspection, mobile media positioning and replacing a misleading portrait-only asset with an actual capture of Austin Julio Broughton's live website.

Local screenshot evidence is saved in `.ui-review/final/`, including:

- `desktop-viewport.jpg` and `mobile-viewport.jpg`
- `desktop-verba.jpg` and `desktop-verba-responsibilities.jpg`
- Desktop, tablet and mobile captures of the remaining sections
- `mobile-dialog.jpg` and `mobile-focus.jpg`

Viewport and section screenshots were used because full-page capture timed out in the available browser. The independent visual report is `.ui-review/2026-12-05-portfolio.md`.

## Tools actually used

Installed Design.how skills: design-system-boss, build-design-system, migrate-design-system, token-mapping, component-docs and ui-review. Also used: OpenAI frontend-skill, shadcn skill, canonical Quartz instructions/source and a React best-practices review. Context7 supplied framework/Tailwind/Base UI integration documentation. The shadcn MCP retrieved real Quartz registry components and its audit checklist. CUA supplied actual browser interaction and screenshot evidence.

The directory and named libraries were researched; only Quartz/Base UI components were selected. No custom-font, logo-generation, motion-video or image-generation workflow was needed.

## Remaining limits

- A genuine photograph or video of the working robot head is missing. Its temporary media notice is explicitly labelled; no generated or rendered robot is represented as the actual build.
- Browser interaction checks used the available Chromium-based in-app browser, not physical phones, Safari or Firefox. No device-performance or accessibility score is claimed.
- The copy control reported success, but the browser tool's separate clipboard reader did not expose the OS clipboard. Exact email payload and success feedback were verified; OS clipboard contents were not independently read back.
- Verba media is genuine archived product imagery. It is not presented as a live analytics feed.
- Publishing remains a separate task.
