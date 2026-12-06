# Portfolio content and component research

Verified 5 December 2026. Public sources establish project features and authentic assets. The user's current brief establishes personal responsibilities, availability and the 30,000+ user figure. These are different kinds of evidence.

## Content boundaries

- Ouadie Laachkar is a software engineer and founder in Amsterdam, seeking paid, fully remote work for 8–12 hours/week. Age 17 and Het Amsterdams Lyceum come from the current brief.
- Verba was founded in August 2025 and has **30,000+ users**, as supplied by the user. Do not substitute active users, paying customers, revenue, or measured business outcomes.
- **PR means public relations**, not pull-request reviews. Infrastructure, debugging, outages, planning, team coordination and support are user/CV-supplied responsibilities.
- Use **Austin Julio Broughton** in full. His media appearances do not establish that Ouadie worked for CNN, Jubilee or other organisations.
- Robot speech, mouth movement, camera vision, LLM connection and tool actions are reported working capabilities. A full body and eyebrows are planned.

## Verba

Sources: [live product](https://verba.ink/), [official documentation](https://docs.verba.ink/), [public docs source](https://github.com/ltlani/docs), [public portfolio source](https://github.com/ltlani/Portfolio).

Official documentation confirms character personality, knowledge, memory, voice, web chat and messaging integrations, image generation, command/event building and public API features. The docs repo is Mintlify/MDX with validation and link-check guidance. Product features do not independently establish a particular backend architecture.

Use the user-supplied stack: Next.js, Node.js, MongoDB, Redis, Docker, Nginx, Linux/Ubuntu. Explain responsibilities and concrete visible features; do not invent queue topology, deployment scale, cache strategy, latency or uptime statistics.

### Authentic imagery

All archived UI media was visually inspected. Preserve a clear archive caption rather than implying it is the current interface. Source prefix: `https://raw.githubusercontent.com/ltlani/Portfolio/main/app/`.

| View | Original source | Purpose |
| --- | --- | --- |
| Dashboard | [verba-dashboard.png](https://raw.githubusercontent.com/ltlani/Portfolio/main/app/verba-dashboard.png) | Broad introduction visual, used once. |
| Explore | [verba-gallery4.png](https://raw.githubusercontent.com/ltlani/Portfolio/main/app/verba-gallery4.png) | Product discovery view. |
| Character configuration | [verba-gallery7.png](https://raw.githubusercontent.com/ltlani/Portfolio/main/app/verba-gallery7.png) | Profile with personality, knowledge, memory, AI and voice navigation. |
| AI configuration | [verba-gallery8.png](https://raw.githubusercontent.com/ltlani/Portfolio/main/app/verba-gallery8.png) | Real model, language and behavior controls. |
| Chat | [verba-gallery6.png](https://raw.githubusercontent.com/ltlani/Portfolio/main/app/verba-gallery6.png) | Authentic, but large empty areas make it a weaker hero. |

The existing Austin Julio Broughton preview is an authorized asset from the actual client project, not a newly generated portrait.

**Missing asset:** authentic photo/video of the assembled robot head. The public Portfolio tree has none. A narrowly scoped search of the local Kestrel project found CAD/Blender renders and technical images; `render_desk.py` explicitly writes the desk image. Those images cannot be presented as photographs of a completed working build. Keep the temporary placeholder labelled and list the missing photo/video at handoff.

## Additional engineering projects

### Snapchat Automator

https://github.com/ltlani/snapchat-automator

Read [README](https://github.com/ltlani/snapchat-automator/blob/main/README.md), [main.py](https://github.com/ltlani/snapchat-automator/blob/main/main.py), [snapchat_web.py](https://github.com/ltlani/snapchat-automator/blob/main/snapchat_web.py), [requirements](https://github.com/ltlani/snapchat-automator/blob/main/requirements.txt) and [Dockerfile](https://github.com/ltlani/snapchat-automator/blob/main/Dockerfile).

Verified: Python, Playwright and Pillow; chat-list discovery of active Streak markers; ten-minute checks and configurable 22-hour default send interval; persistent Chrome sign-in; message RPC and media-upload acceptance checks; pending-send state with controlled retries after uncertain results. Docker packages Chrome/Playwright under a non-root user.

Code pointers: `main.py` functions `pending_expired`, `verify_deliveries`, `send_all`, `run_forever`; `snapchat_web.py` functions `scan_chats`, `run_browser`; `settings.example.py` sets `HOURS = 22`. Do not claim guaranteed delivery, official Snapchat API integration, measured reliability or commercial scale. External integration tests were not run during content research.

### Hand tracking

https://github.com/ltlani/hand-track

Read [main.py](https://github.com/ltlani/hand-track/blob/main/main.py). Python, OpenCV and MediaPipe webcam landmarks; up to two hands; thumb/index pinch distance controls volume; P toggles control mode, Q exits. The source has Windows/macOS/Linux branches, but those platforms were not execution-tested in this research.

### Plain Language extension

https://marketplace.visualstudio.com/items?itemName=OuadieLaachkar.plain-language-icons

The working Marketplace listing and its [official extension manifest](https://OuadieLaachkar.gallery.vsassets.io/_apis/public/gallery/publisher/OuadieLaachkar/extension/plain-language-icons/latest/assetbyname/Microsoft.VisualStudio.Code.Manifest) were retrieved. Manifest version 0.1.2 names publisher `OuadieLaachkar`, a `.pln` language configuration, TextMate syntax grammar, Candy color theme and two file-icon themes. No repository or license field was present in that manifest.

Safe copy: “A VS Code extension with syntax highlighting, a Candy color theme and file icons for Plain Language (.pln).” Preserve the full clickable Marketplace URL. Do not claim authorship of Plain Language itself, invent install counts, or imply this extension is part of the portfolio runtime.

## Component decisions

The complete [Design.how UI library directory](https://design.how/directory/ui-libraries) was considered, including all 40 listed libraries. This is a fit assessment, not a claim that every catalogue item was installed or executed.

**Selected foundation: actual Quartz components through shadcn, with Base UI primitives. No supplemental control library is needed.** Quartz source for Button, Tabs and Dialog and the actual Quartz skill/install instructions were inspected. These supply action, product-view selection and media/focus behavior without mixing control systems. The Design.how repository is MIT licensed; retain its notice.

| Directory pool | Decision |
| --- | --- |
| shadcn/ui, Base UI | Selected underneath Quartz. |
| Ariakit, Ark UI, Headless UI, Radix Primitives, React Aria Components | Unneeded alternative primitive foundations. |
| Chakra UI, coss ui, daisyUI, Flowbite, HeroUI, Intent UI, Kumo, Mantine, Material UI, Park UI, PrimeReact, Radix Themes, ReUI, Untitled UI React | Competing broad component/theme systems; Quartz covers current needs. |
| AI Elements, assistant-ui | A live assistant interface would be unnecessary for a portfolio. |
| Cult UI, Dice UI, Kibo UI, Kokonut UI, Magic UI, Motion Primitives | Potential source additions; no missing interaction warrants another dependency/control system. |
| Bits UI, Inspira UI, Kobalte, Nuxt UI, PrimeVue, Reka UI, shadcn-svelte, shadcn-vue, Skeleton, Solid UI, Tamagui | Framework/native ecosystem alternatives not needed here. |

The named catalogues were also checked: [Cult UI](https://www.cult-ui.com/), [coss ui](https://coss.com/ui), [Tailark](https://tailark.com/), [React Bits](https://reactbits.dev/), [Magic UI](https://magicui.design/), [Aceternity](https://ui.aceternity.com/), [21st](https://21st.dev/) and [Motion](https://motion.dev/). Marketing blocks, shaders, card effects, device mockups and animated slogans did not improve this evidence-first composition. Tailark's product called Quartz is separate from Design.how Quartz.

Motion Primitives' site could not be fetched, so its [actual morphing-dialog source](https://github.com/ibelick/motion-primitives/blob/main/components/core/morphing-dialog.tsx) and [image example](https://github.com/ibelick/motion-primitives/blob/main/app/docs/morphing-dialog/morphing-dialog-image.tsx) were inspected on GitHub. It adds Motion, custom focus trapping, body locking and portal logic already supplied by Base UI/Quartz; not selected. Its license was not confirmed, and none of its code enters the product.

Keep one icon family, Quartz tokens and supported typography. Original portfolio layout and readable real screenshots provide the distinctive element. Do not substitute an animated component catalogue for project evidence.
