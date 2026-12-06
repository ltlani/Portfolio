# Personal studio research

Research date: 5 December 2026. This record supports the revised personal-portfolio brief. The earlier mandatory Quartz appearance is withdrawn; its working primitive base can still be reused.

## The creative idea

An engineer's personal studio: printed paper, dark ink, copper and cobalt, with one substantial instrument-like **O** artwork. Expressive identity typography makes Ouadie the subject; the artwork changes in response to four useful views of his experience: Build, Operate, Explore and People. It is an original graphic, not a photograph or representation of his actual robot. Projects occupy one compact supporting section.

The [Design.how Vault](https://design.how/vault) supplied material references: oversized type on warm paper, liquid-metal lettering, pressed lettering in coloured plaster, and cobalt type with a contrasting shadow. These suggest a shared vocabulary of printed, engraved and machined surfaces. The Vault's descriptions were inspected; its thumbnail endpoint failed in the research tool, so this is not a claim that those images were visually reviewed. No Vault artwork is copied into the site.

Keep the composition strong with animation paused. Use material layers to make the central instrument tangible; avoid wrapping every paragraph in another glass panel. One primary copper accent and a deliberate cobalt secondary material are exceptions to the old single-accent default, authorised by the expressive brief.

## Typography assets prepared

Both families came from the official [Google Fonts repository](https://github.com/google/fonts), using the `ofl/bricolagegrotesque` and `ofl/dmsans` API listings and their actual download URLs. FontTools generated local WOFF2 subsets retaining variation axes, layout features, names, Latin characters, punctuation and arrows. No remote font request is required at runtime.

| File in `public/assets/studio/` | Purpose | Verified properties |
| --- | --- | --- |
| `bricolage-grotesque-latin.woff2` | Personal name and expressive display typography | 178,488 bytes; weight 200–800, width 75–100, optical size 12–96 |
| `dm-sans-latin.woff2` | Readable body text, navigation and controls | 78,388 bytes; weight 100–1000, optical size 9–40 |
| `bricolagegrotesque-OFL.txt` | Original licence | SIL Open Font License 1.1; Bricolage Grotesque Project Authors |
| `dmsans-OFL.txt` | Original licence | SIL Open Font License 1.1; DM Sans Project Authors |

Use `font-display: swap`. Preload the display face only if it is critical to the first viewport. Do not introduce a third body/display font. Original TTF files and source-review downloads are scratch files under `.design-system/tmp/research/`, not public assets.

## Component decision

**Retain the installed Base UI primitives and apply a bespoke studio skin.** The useful library component is an accessible tab control for the four experience modes. Its job is to reveal substantive information and operate the artwork through pointer, touch or keyboard. Do not add a competing primitive stack for a decorative effect.

- [shadcn Base UI Tabs](https://ui.shadcn.com/docs/components/base/tabs), actual registry item `https://ui.shadcn.com/r/styles/base-nova/tabs.json`, was retrieved with the shadcn MCP. This matches the project's `base-nova` / `rsc: false` configuration. The generic `@shadcn/tabs` query returned a Radix implementation; that generic result must not be installed here.
- [coss Tabs](https://coss.com/ui/docs/components/tabs), actual `https://coss.com/ui/r/tabs.json`, was retrieved with the MCP and its full source inspected through `shadcn view`. It uses `@base-ui/react/tabs`, and its moving indicator uses the primitive's active-tab geometry variables. This is a useful implementation reference, not a second Tabs installation. Its segmented-control dependency is unnecessary when the existing control can be restyled.
- [Cult Texture Button](https://www.cult-ui.com/docs/components/texture-button), actual `https://www.cult-ui.com/r/texture-button.json`, was retrieved with the MCP and its full source inspected through `shadcn view`. The outer rim and inner face demonstrate restrained tactile depth. It imports Radix Slot and CVA; **do not install the whole component** just for its material treatment. A native anchor/button with the site's own tokens is sufficient. Cult's official `LICENSE.md` is MIT, copyright 2023 Jordan-Gilliam; no Cult source has been copied into production by this research task.

Installed Base UI 1.9.0 is MIT licensed; the actual package licence was read. The project already uses React 19.3.1, Vite 8.4.1, TypeScript 5.9.3 and Tailwind 4.3.5. The selected primitive does not require Next.js or a server/client boundary change.

### Interaction API checked through Context7

Resolved Base UI to `/mui/base-ui`. Its documented Tabs contract includes controlled `value` / `onValueChange`, a matching `Panel value`, horizontal/vertical orientation, looping arrow-key navigation, and `activateOnFocus` (default false). Use deliberate keyboard activation behaviour; preserve visible focus, the tab/panel relationship and full textual content. The indicator exposes `--active-tab-left`, `--active-tab-width`, `--active-tab-height` and related geometry variables. The inspected coss source disables indicator transitions with reduced motion.

Motion was resolved to `/websites/motion_dev` and its reduced-motion configuration was checked. `MotionConfig reducedMotion="user"` respects the user preference if Motion is introduced. It is **not selected**: the planned transform/opacity feedback can use CSS, React state and `prefers-reduced-motion` without another runtime.

## Research pool and rejected alternatives

The complete [Design.how UI-library directory](https://design.how/directory/ui-libraries) was inspected as a selection pool, including its 40 entries. Researching the directory does not mean installing or auditing every library. The following named examples were considered against this portfolio and its existing React/Base UI stack:

| Source | Relevant example inspected | Decision |
| --- | --- | --- |
| shadcn/ui | Base UI Tabs docs, registry metadata and tabs demo source through MCP | Use the existing compatible primitive family; bespoke visual composition |
| Cult UI | Texture Button source, installation guide; Halo Segmented overview | Tactile reference only; avoid Radix solely for surface styling |
| coss ui | Tabs source and segmented indicator conventions | Compatible API/style reference; no duplicate installation |
| [Motion Primitives](https://motion-primitives.com/docs/animated-background) | Animated Background's tabs, hover selection and segmented-control APIs | Base UI Indicator already solves selection feedback without Motion dependency |
| [React Bits](https://reactbits.dev/animations/pixel-transition) | Pixel Transition, Pixel Swap and Pixel Trail descriptions | Pixel wipes and cursor trails would distract from the physical-studio concept; not adopted |
| [Magic UI](https://magicui.design/docs/components/animated-theme-toggler) | Theme Toggler docs and View Transitions examples | A global theme spectacle is not needed for the ability instrument; not adopted |
| [Aceternity](https://ui.aceternity.com/components/tabs) | Animated card-stack Tabs example and usage | Large overlapping panels conflict with compact useful experience content; not adopted |
| [Tailark](https://tailark.com/) | Marketing-block catalogue and framework support | Prebuilt marketing heroes would weaken the personal composition; not adopted |
| [21st](https://21st.dev/community/components) | Community catalogue, including media expansion, glass and image accordions | No individual item offered enough value to justify its separate dependencies and per-item licence review |

Only selected/copied components require a production licence entry; no unreviewed snippet from these rejected candidates is included by this task. Font Awesome remains the one existing icon family.

## Authentic media

The existing asset register in `research/ASSETS.md` identifies genuine Verba product screenshots and the existing Austin Julio Broughton site composition. Those are suitable small supporting project previews. The public Portfolio tree and inspected local research folders did not supply a real photograph of Ouadie or his working robot head. Do not claim an exhaustive search of all personal files, and do not substitute a stock person or imaginary completed robot.

Use the custom O artwork for identity. Any schematic for the compact robot project must be visibly illustrative and keep its current head capabilities separate from the planned body. This missing photograph does not prevent the personal portfolio from being completed.

## Evidence and tools actually used

- shadcn MCP: component search, registry details and full demo retrieval; explicit registry URLs avoid the global registry context mismatch.
- shadcn CLI: read-only `view` for Cult Texture Button and coss Tabs; `docs tabs` resolved the configured Base UI documentation.
- Context7: resolved and queried Base UI and Motion.
- Web browsing: Design.how directory and Vault, the named catalogues, official docs and repositories.
- Installed Design.how boss/build, token-mapping and component-docs instructions, plus frontend and shadcn skill instructions, were read for the research and selection process. Implementation/review evidence belongs in the root build report, not this research note.
- FontTools: local variable-font subsetting and WOFF2 conversion; original OFL files retained.

This document records research and recommendations, not a claim that candidate libraries were installed or that the final page was browser-tested by the research agent.
