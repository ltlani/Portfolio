# Ouadie Laachkar’s portfolio

Ouadie’s daylight workbench introduces his engineering practice in Amsterdam. Visitors can inspect the monitor, Kestrel robot housing and server, turn over three featured project images, explore three additional projects, read his CV and contact him about paid remote work for 8–12 hours per week.

## Local development

```powershell
npm ci
npm run dev -- --port 4186 --strictPort
```

Open [the local portfolio](http://127.0.0.1:4186/). Run `npm run check` for asset and link integrity, TypeScript and ESLint. Run `npm run build` to refresh `dist/`, the tracked directory used by static hosting. Run `npm run preview` to inspect that build locally.

## Source guide

- [App.tsx](src/App.tsx) composes the hero, navigation, illustrated biography and [client and community feedback](docs/components/testimonials.md). The original wording, source links and portraits live in [feedback.ts](src/feedback.ts).
- [ProjectGallery.tsx](src/ProjectGallery.tsx) cycles through three projects every three seconds. Visitors can choose a project, turn its image over or browse the archive. [DeskInspector.tsx](src/DeskInspector.tsx) opens project evidence and the two Kestrel housing views.
- [Contact.tsx](src/Contact.tsx) presents the invitation over a silent loop of Kestrel’s exterior and service-side housing. The centered social links sit above the footer rule, with Download CV on the left and Back to top on the right below it.
- [Workbench](art-source/workbench/README.md) and [contact film](art-source/contact-film/README.md) document how to rebuild the original media.
- [Design brief](docs/design.md), [component sources](docs/component-sources.md) and [supplied CV](public/Ouadie-Laachkar-CV.pdf).

The Git tag `checkpoint/daylight-before-project-prints` preserves the previous daylight gallery. The older personal-studio version remains at `checkpoint/personal-studio-before-reference-rebuild-20261206`.
