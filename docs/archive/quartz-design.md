# Portfolio design brief

## Purpose

Help founders, engineering teams and clients understand what Ouadie Laachkar has built and operated. Present his availability for paid, fully remote work for 8–12 hours per week. Make the evidence easy to inspect before asking anyone to make contact.

## Visual source

[Quartz](https://design.how/systems/quartz), from the [canonical MIT-licensed source](https://github.com/arla6ka/design.how), supplies typography, semantic colours, spacing, controls and interaction conventions. Use its light theme by default. Quartz Sans and Quartz Mono resolve to system fonts when no optional font is supplied; this avoids an unnecessary font download.

Use the paper/page, surface/grey and ink/text roles rather than importing a separate palette. Accent hues belong to meaningful words and selection, not large decorative backgrounds. The visual interest comes from project media and composition. Quartz explicitly avoids glass, so this portfolio uses solid, readable navigation despite the brief allowing selective glass.

Use the display and heading typography tokens for introductions, body-lg for prose, and small text only for short supporting labels. Keep Quartz's 4px spacing scale and 6px control/10px frame treatments. Flat surfaces are the default; overlay depth is reserved for an actual overlay. Icons are the Quartz Font Awesome Free solid family.

## Composition

1. A direct introduction led by Ouadie's name, useful availability and CV/work actions. One substantial genuine Verba visual.
2. Verba receives the largest project treatment. A keyboard-accessible product lens changes between genuine archived screens; explanations connect each screen to engineering responsibility. The hero image is not repeated here.
3. The portable robot head: working and planned capabilities are separated. Missing real photography is labelled plainly; no imaginary finished humanoid or render passed off as a photograph.
4. Austin Julio Broughton: a large actual website capture, contribution and direct destination.
5. Additional engineering projects: compact entries with specific implementation evidence and full wrapping URLs.
6. About and direct contact: location, education when useful, how Ouadie works, exact availability and contact destinations.

This is a custom editorial portfolio shell. Quartz's application sidebar/table shell and agent-console blocks do not fit the task and are intentionally not used.

## Intentional visual changes

The requested rebuild replaces the old green/neon-lime palette, italic slogans, tilted screenshot collage, floating metric sticker, decorative stack illustration, heavy section effects and old project dialogs. Composition, type, colours, navigation, spacing and media treatments are intentionally different. Screenshots of the old site are reference evidence, not zero-pixel-difference targets.

All relevant content remains on one complete page. Existing section hashes and the CV URL remain useful. Detail is shown inline or through purposeful media controls; no empty detail routes or fake contact submission.

## Interaction and accessibility

Use real links for destinations. Product image tabs must support arrow keys and visible focus. Any media dialog must have a title, an accessible close action, Escape support and focus return. Navigation must work without hover and long URLs must wrap. No scroll hijacking, custom cursor, autoplay decoration or animation that postpones reading. Motion only provides feedback and must respect reduced-motion preferences.

## Evidence and validation

The old site was captured at 1440, 768 and 390 CSS pixels before implementation. The new pilot is reviewed before completing other sections, then the complete page is checked at those widths. UI actions and screenshots use the host's supported browser tool. There are no backend mutations to exercise or block. Form error/write parity and codemod idempotence are not applicable to this one-page redesign with direct email links; the static source is being replaced deliberately, not mechanically restyled.

Component provenance and implementation choices are recorded in `component-sources.md`. Final checks and known limits belong in `validation.md`.
