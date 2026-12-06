# DeskInspector

## Description

A local React component opens the evidence behind a selected desk object. Its controls use Base UI Dialog and Tabs. The desktop housing view places the CAD beside the writing. On narrow screens the title, image and description share a centered column.

## Examples

The desk uses `DeskInspector` for Verba, the robot and production work. The project grid also opens the housing inspector from its CAD preview.

### Example files

The triggers are in [App.tsx](../../src/App.tsx). Text and asset paths are in [data.ts](../../src/data.ts). The inspector and its scoped presentation are in [DeskInspector.tsx](../../src/DeskInspector.tsx) and [inspector.css](../../src/inspector.css).

## Variants

### object

The screen object opens on Verba’s dashboard and also shows the landing page and Explore. The server object shows Verba’s public service monitor, and the robot object shows the exterior and interior CAD. [Verba image sources and crops](verba-inspector-media.md)

## States

Opening and closing use the trigger’s position for a short approach to the centered dialog. The active view is underlined. Phone and desktop use the same complete 16:9 screenshot at different resolutions. A full-size link opens the original in a new tab. [Verba image sources](verba-inspector-media.md) Reduced motion removes the approach and the backdrop transition.

## Props

| Prop | Purpose |
| --- | --- |
| `object` | Required project key from `deskObjects`. |
| `children` | Visible trigger content. |
| `className` | Styles the trigger in its actual scene or grid. |
| `label` | Optional accessible name for an image or marker. |

## Usage

### When to use

Use it for a local project detail that pairs a real image with a short account of Ouadie’s contribution.

### When not to use

Direct project and CV destinations use native links.

### Rules

A trigger with a visible caption includes that caption in its accessible name. The close button uses an unfilled X with a 44 px hit area and a visible keyboard outline.

### Content

Use factual project names and one short paragraph. Identify the CAD views explicitly. A product screenshot can carry a source caption and one relevant link.

### Anti-slop

Give the media one surface. The two view names sit below the CAD with a simple underline.

### Limits

The Verba dialog sizes its 16:9 screenshot to the available viewport. On short landscape screens the tabs and image sit beside the title and description. The image itself is a keyboard-accessible link to the original. Extra-large text can scroll inside the dialog.

## Accessibility

Enter or Space opens the named dialog. Base UI manages its focus boundary and restores focus on dismissal. Escape, a click outside or the X closes it. Horizontal arrow keys switch between the two CAD views or the three Verba product views. A screen reader receives the title, description and current image alternative.

## Tokens

The inspector inherits the page display and body fonts. Its scoped ink, detail, action and paper colors keep the light treatment consistent.

## Related

The shadcn Base dialog and tab examples informed the structure. The Radix Themes demo provided another reference for a quiet reading surface. The implementation uses the existing MIT-licensed Base UI dependency. Its dialog and tab APIs were checked against 1.9.0. [shadcn Dialog](https://ui.shadcn.com/docs/components/base/dialog) · [Radix Themes Dialog](https://www.radix-ui.com/themes/docs/components/dialog) · [Base UI Dialog](https://base-ui.com/react/components/dialog) · [Base UI Tabs](https://base-ui.com/react/components/tabs)
