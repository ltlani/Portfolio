<!-- Component contract; final site-level interaction checks are recorded in studio-validation.md. -->

# StudioObject

## Description

StudioObject gives the personal introduction a visual identity and reflects the experience category selected by its parent.

`import {StudioObject} from '@/components/studio/StudioObject';` — browser-interactive React component, `src/components/studio/StudioObject.tsx`, original application artwork; not a third-party registry item. Vite renders it on the client. The component has no server dependency.

## Examples

Real call site in `src/App.tsx`, `Hero`:

```tsx
<StudioObject mode={mode}/>
```

The surrounding `Tabs.Root` owns the controlled value and uses `onValueChange={value => setMode(String(value))}`. Its `Tabs.List` has `aria-label="Explore my interests"` and `activateOnFocus`. Matching `Tabs.Panel` elements supply the useful description. This is the only production StudioObject call site found; the other experience section does not create another artwork instance.

### Example files

| File | Covers | Caption |
| --- | --- | --- |
| `src/App.tsx` | Actual hero composition, controlled selection and descriptions | The default application mode is `build`; the parent passes the selected value. |
| `src/data.ts` | The four supported mode IDs and visitor-facing labels | Build, Operate, Explore and Connect. |
| [Pilot desktop](../../.ui-review/pilot/desktop.jpg) | Desktop appearance in Build mode | Actual capture opened during the independent pilot review. |
| [Pilot mobile](../../.ui-review/pilot/mobile.jpg) | Mobile hero and artwork composition | Actual capture; this is pilot evidence, not the final page. |
| [Pilot mobile controls](../../.ui-review/pilot/mobile-controls.jpg) | Operate artwork and visible tab focus styling | Actual capture; the documentation author did not operate the keyboard during this review. |

Not applicable: no separate Storybook or example file exists. Explore, Connect, pointer tilt and reduced-motion behaviour are described from source rather than a captured story here.

## Variants

### mode

- `build`: code-bracket mark; the default copper treatment.
- `operate`: stacked server mark; the ring receives a 15-degree hue rotation.
- `explore`: connected-node mark; the ring receives a 190-degree hue rotation.
- `connect`: speech-bubble mark; the ring receives a 325-degree hue rotation.

These are source-defined values, not a TypeScript string union. An unrecognised string renders the instrument without a central mode mark or a matching mode colour rule. There is no fallback or validation message.

## States

- Rest: the object uses zero-degree pointer-tilt variables by default. Its illustrated perspective and angle remain part of the SVG artwork.
- Mouse movement: the wrapper measures its bounds and sets `--tilt-x` and `--tilt-y` on the inner object. Pointer leave resets both to `0deg`.
- Touch or pen movement: the handler returns without changing tilt. Selection remains available through the adjacent tabs.
- Reduced motion: the pointer handler returns early, and the stylesheet applies `.studio-object { transform: none; }`; the static SVG composition remains visible.
- Parent selection change: the central mark changes with `mode`, and CSS transitions the ring filter. The surrounding tab panel changes in the parent.

Not applicable: the artwork has no focus, pressed, disabled, pending, error or loading state. It does not initiate navigation or an asynchronous operation.

## Props

| Name | Type | Default | When to change |
| --- | --- | --- | --- |
| `mode` | `string`, required | None in the component; the application starts with `build` | Pass the same supported ID as the accessible parent tab selection. |

No `children`, `className`, event callback or accessible-name prop is exposed.

## Usage

### When to use

Use the artwork in Ouadie's personal introduction, paired with the experience selector and its textual explanations. Its role is identity and feedback, not evidence that a physical device exists.

### When not to use

For project evidence, use an authentic project image or clearly labelled schematic instead. For selecting a category, use the existing Base UI `Tabs` composition instead; the SVG is not a control.

### Rules

- `rule/studio-object-controlled-mode`: When the artwork accompanies the experience selector, pass the parent's selected value rather than a fixed mode, because the visual and the useful description must agree. Evidence: the single `Hero` call site and the user's requirement for an interaction that reveals useful information. Check: review the call site and select each tab in the parent UI.
  - Don't: `<StudioObject mode="build"/>` beside a selector whose controlled value is `mode`.
  - Do: `<StudioObject mode={mode}/>`.
- `rule/studio-object-decorative`: When integrating the artwork, keep meaningful text and actions outside its hidden SVG subtree, because `aria-hidden="true"` removes that subtree from assistive technology. Evidence: `StudioObject.tsx` and the named accessibility principle of keeping interactive content out of hidden subtrees. Check: source review and inspect the parent tab/panel accessibility tree.
  - Don't: `<div className="studio-object" aria-hidden="true"><button>Explore my work</button></div>`.
  - Do: keep the artwork decorative and place a labelled tab or native link beside it.
- `rule/studio-object-reduced-motion`: When changing the pointer effect, preserve both the reduced-motion early return and the stylesheet override, because the user explicitly requires reduced-motion support. Evidence: `paint` in `StudioObject.tsx` and the existing reduced-motion media query. Check: review those two guards and exercise the page with reduced motion enabled.
  - Don't: `if (event.pointerType !== 'mouse') return;` as a replacement for the existing combined guard.
  - Do: `if (event.pointerType !== 'mouse' || matchMedia('(prefers-reduced-motion: reduce)').matches) return;`.

The violating snippets above are documentation counterexamples identified by source review, not new automated tests. Final runtime probes belong in the site validation record.

### Content

The SVG's fixed decorative inscriptions are `OUADIE / STUDIO`, `SOFTWARE × CURIOSITY` and `CURIOUS, ALWAYS.` They are not props or accessible labels. Experience titles and descriptions live in `studioModes` in `src/data.ts`; do not move essential facts into the illustration.

### Anti-slop

Not applicable: no fresh-agent generation comparison was performed for this component. The illustration is original portfolio artwork, not a rendered product photograph or a completed robot claim.

### Limits

NEEDS REVIEW (not measured): low-end-device frame cost, simultaneous-instance limits and pointer-response latency. The SVG uses gradients, filters and a pointer-controlled CSS transform; this source inspection establishes no performance score or frame-rate guarantee. Pilot screenshots show layout at desktop and mobile sizes, not animation performance.

## Accessibility

The outer element is a nonfocusable `div`. The shadow and inner artwork have `aria-hidden="true"`; no interactive descendants are present. The SVG does not have a keyboard action or an accessible name in any mode, intentionally, because adjacent content carries its meaning.

The parent uses Base UI Tabs, with a named tab list and matching tabs/panels. Its `activateOnFocus` prop enables selection as keyboard focus moves between tabs. The component itself does not move focus. The visible focus styling in the mobile-controls pilot capture is image evidence only; keyboard-path and timing claims require the parent's runtime checks.

Reduced-motion handling and the mouse-only pointer check are confirmed from source. Touch users do not need to reproduce a hover gesture to read the content or select a mode.

## Tokens

The following token names are referenced by the component's selectors in `src/styles.css` and defined in `src/studio-tokens.css`:

| Role | Tokens |
| --- | --- |
| Perspective and shadow | `--art-perspective`, `--art-shadow-blur`, `--ink` |
| Transform and filter transitions | `--art-duration`, `--duration`, `--ease` |
| Desktop/mobile positioning | `--s4`, `--s10`, `--s5`, `--s3` |

`--tilt-x` and `--tilt-y` are per-instance runtime state variables, not design tokens. Literal SVG paint values are artwork-specific: `scripts/check-system.config.json` narrowly lists this file under `graphicPaintFiles`. That exception does not cover surrounding UI colours or other SVG files. The lettering inside the SVG uses its own explicit font settings; page typography still uses the studio font tokens.

## Related

- Base UI Tabs owns category selection and keyboard semantics; use it for the control rather than making the illustration clickable.
- `StudioAction.tsx` provides the shared native-link/button appearance; use it for contact and CV actions rather than embedding those actions in the artwork.
- [Studio research](../studio-research.md) records material references, fonts and the source-selection decisions.
- [Studio validation](../studio-validation.md) records site-level checks. Its implementation-stage token and graphical-paint checks are relevant to this component; they are not claims of final runtime or performance verification. No tests were rerun for this documentation-only task.

Sources: `src/components/studio/StudioObject.tsx`; `.studio-art`, `.studio-object`, `.art-shadow`, `.object-ring` and mobile/reduced-motion rules in `src/styles.css`; `src/studio-tokens.css`; `Hero` and application state in `src/App.tsx`; `studioModes` in `src/data.ts`; `scripts/check-system.config.json`; the three linked pilot captures; `docs/studio-validation.md`.

Conflicts: the prop accepts any `string`, but source rendering supports only the four listed IDs. Documented as implemented; no fallback or stricter type was invented. No second production call site or independent story was found.

Guessed at: none. Usage rules are bounded by the current call site, source behaviour and the user's accessibility requirements. Performance limits remain explicitly unmeasured.
