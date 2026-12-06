<!-- Component entry based on installed Quartz source and real portfolio call sites. -->
# Button

## Description

Starts an action. Its exported `buttonVariants` also supplies the presentation for the portfolio's native ActionLink.

`import { Button } from '@/components/quartz/ui/button'`. Client component; canonical source: `src/components/quartz/ui/button.tsx`, installed from the Quartz registry.

## Examples

The real work/CV links in `src/App.tsx` use ActionLink, which applies Quartz's exported styles to a native anchor. Screenshot enlargement in the same file uses Button inside DialogTrigger.

```tsx
<ActionLink variant="primary" href="#work">Explore my work</ActionLink>
<ActionLink href={links.cv} target="_blank" rel="noreferrer">View my CV</ActionLink>
```

Source: `Introduction` in `src/App.tsx`; copied from its real call sites. The action variant is separately shown in `ProjectMedia` in that file.

### Example files

| Source | Covers | Status |
| --- | --- | --- |
| `src/components/quartz/ui/button.tsx` | Canonical variants and state behavior | Installed source |
| `src/App.tsx`, `Introduction` | Destination links and large touch targets | Real calls through `src/components/ActionLink.tsx` |
| `src/App.tsx`, `ProjectMedia` | Open an accessible image dialog | Real Button/DialogTrigger composition |

## Variants

### variant

- `primary` (default): main action with ink fill.
- `secondary`: paper control with an edge.
- `ghost`: low-emphasis action.
- `destructive`: fail-coloured text/edge; unused by this portfolio.
- `link`: an action presented with link typography.

### size

`xs`, `sm`, `default`, `lg`, `icon`, `icon-xs`, `icon-sm`, `icon-lg`. The portfolio uses the larger accessible touch sizes for its primary controls. Exact dimensions remain the source token's responsibility.

## States

Idle, hover, keyboard focus, active press and disabled are provided by Quartz/Base UI. `pending` prevents repeat activation, keeps the idle accessible name and sets busy state. Pressed mode uses Base UI Toggle and `aria-pressed`; pending does not apply to pressed mode. Pending, destructive and toggle behavior are not portfolio workflows and are not claimed as runtime-tested here.

## Props

The source type extends Base UI Button props and the variant/size axes. Additional props are `pending`, `pendingLabel`, `arrow`, `pressed`, `defaultPressed`, `onPressedChange`, `kind` and `ref`. `arrow` defaults off. `pressed`/`defaultPressed` select toggle mode. `kind` applies only in toggle mode. Prefer the actual installed type as the complete API reference; this page does not duplicate Base UI's prop catalogue.

## Usage

### When to use

Use Button for changing an interface state or opening a dialog. Use ActionLink for a prominent destination.

### When not to use

Use a regular anchor for readable full URLs instead. Use Tabs for switching between product views instead of independent pressed buttons.

### Rules

- `rule/button-name`: When a button has no visible text, give it an accessible name, because the action must be understandable with a screen reader. Evidence: Quartz `quartz-keyboard` and the source's `useNameCheck`. Check: browser accessibility tree and development console.
  - Don't: `<Button size="icon-lg"><Icon icon={Close} /></Button>`
  - Do: `<Button size="icon-lg" aria-label="Close"><Icon icon={Close} /></Button>`
- `rule/button-destination`: When an action navigates, render a real anchor with its href, because opening in a new tab and copying the destination should remain native. Evidence: user requirement for working project and CV links. Check: DOM link destination review.
  - Don't: `<Button onClick={() => location.href = '/Ouadie-Laachkar-CV.pdf'}>View CV</Button>`
  - Do: `<ActionLink href="/Ouadie-Laachkar-CV.pdf">View my CV</ActionLink>`

### Content

Sentence case and a clear destination or verb plus object. No decorative arrows, vague “Learn more” or generic “Submit”.

### Anti-slop

Use the installed component, not a second hand-built button style. Keep `arrow` off for this portfolio.

### Limits

Real work/CV labels fit at 390px in the pilot capture. No arbitrary maximum label length is imposed. Final keyboard checks are recorded in `../validation.md`.

## Accessibility

Base UI supplies button semantics, including when its Button renders a non-button element. Therefore ActionLink uses a native anchor plus exported styles instead. Browser inspection confirmed the work/CV actions expose link roles after that correction. Quartz supplies visible focus styles, forced-colour treatment and reduced-motion behavior. Source facts are distinct from the final measured keyboard/dialog checks in `../validation.md`.

## Tokens

Source roles include `--control`, `--control-xs`, `--control-sm`, `--control-lg`, `rounded-soft`, `type-label`, `type-button`, `text-text-1`, `text-text-inverse`, `text-text-disabled`, `--dur-fast`, `--dur-press`, `--ease-step`, `--line-control-hover`, `--fail-line` and `--fail-text`. Do not replace these with local raw colours or sizes.

## Related

CopyButton owns clipboard feedback. Tabs owns product-view selection. DialogTrigger owns dialog opening and focus return.

Sources: installed `src/components/quartz/ui/button.tsx`; `src/components/ActionLink.tsx`; `src/App.tsx`; canonical Quartz `SKILL.md`; Base UI 1.9 documentation queried through Context7; current user brief. Conflicts: Base UI Button's forced button role conflicts with a destination link's semantics; native ActionLink resolves it without a second style system. Guessed at: none; unexercised states are explicitly identified above.
