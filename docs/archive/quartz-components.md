# Component selection

The [Design.how UI library directory](https://design.how/directory/ui-libraries) was used as the research pool. Quartz is the foundation, installed through actual shadcn registry items. Do not install multiple competing primitive or animation systems.

| Component | Source | Purpose |
| --- | --- | --- |
| Theme and portal provider | `https://design.how/r/quartz/theme.json` | Semantic tokens, typography, supported theme scope and correct overlay styling |
| Button | `https://design.how/r/quartz/button.json` | Primary work action and accessible controls |
| Tabs | `https://design.how/r/quartz/tabs.json` | Explore genuine Verba screens without a decorative carousel |
| Dialog | `https://design.how/r/quartz/dialog.json` | Inspect an actual screenshot at a useful size with keyboard focus management |
| Copy button | `https://design.how/r/quartz/copy-button.json` | Copy the exact contact address with feedback |
| Empty state | `https://design.how/r/quartz/empty-state.json` | A truthful, restrained temporary notice for the missing real robot photograph |

Quartz's source is MIT licensed; the notice is retained in `QUARTZ-LICENSE.txt`. Its selected primitives use Base UI. Actual registry dependencies and the Vite/Tailwind/Base UI integration were checked through the shadcn MCP, install dry-run and Context7. The existing project had no React framework or components.json, so Vite, React and TypeScript provide a suitable static React host; npm is retained. Tailwind v4 follows the registry requirements.

Base UI is MIT licensed. The consistent icon family is Font Awesome Free solid, by Fonticons, Inc.; its icons are CC BY 4.0, used with unchanged shapes and the portfolio's theme colour. Applicable notices ship in `/third-party-notices.txt`.

No supplemental control or motion library is selected. The full pool and specific rejected alternatives are recorded in `research.md`.

Field, Badge and Icon files are registry dependencies. They are retained as upstream support code, not added as decorative portfolio sections. The exact installed versions are pinned by `package-lock.json`; the installed Quartz skill is in `.agents/skills/quartz/SKILL.md`.

The custom `ActionLink` is a small semantic adapter: it uses the canonical exported `buttonVariants` on a native anchor. Base UI Button forces a button role even when rendered as an anchor, so this adapter preserves browser link semantics without inventing another button style.

The custom page shell, project media composition and content data are portfolio code. The `src/quartz.css` entry explicitly scans the application's real source folder; upstream registry files retain their original content.
