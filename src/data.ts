export const links = {
  email: 'me@ouadielaachkar.com',
  website: 'https://ouadielaachkar.com/',
  github: 'https://github.com/ltlani',
  linkedin: 'https://linkedin.com/in/ouadielaachkar/',
  cv: '/Ouadie-Laachkar-CV.pdf',
  verba: 'https://verba.ink/',
  austin: 'https://austinjbroughton.com/',
};

export const verbaScreens = {
  landing: {
    label: 'Landing',
    src: '/assets/verba-screens/landing.webp', alt: 'Verba’s welcome screen, with a figure looking across a sunset city beneath “Talk to characters that feel real.”',
    width: 1920, height: 1080,
    compact: {src: '/assets/verba-screens/landing-small.webp', width: 960, height: 540},
  },
  dashboard: {
    label: 'Dashboard',
    src: '/assets/verba-screens/dashboard.webp', alt: 'Verba’s dashboard for a demo account, with the Verb of the Day, its lunar character carousel and a row of public characters.',
    width: 1920, height: 1080,
    compact: {src: '/assets/verba-screens/dashboard-small.webp', width: 960, height: 540},
  },
  explore: {
    label: 'Explore',
    src: '/assets/verba-screens/explore.webp', alt: 'Verba’s Explore screen, with searchable character recommendations, featured profiles and an illustrated row of starter scenes.',
    width: 1920, height: 1080,
    compact: {src: '/assets/verba-screens/explore-small.webp', width: 960, height: 540},
  },
} as const;

export const deskObjects = {
  screen: {
    name: 'Verba',
    title: 'Verba',
    description: 'I founded Verba in August 2025. It’s an AI character platform with 30,000+ users. I build features, integrate AI services and plan releases with the team.',
    linkText: 'Visit Verba',
    href: links.verba,
  },
  robot: {
    name: 'Robot head',
    title: 'Kestrel robot head',
    description: 'I built a portable head that speaks, moves its mouth and uses a camera. Its language model can call tools and play soundboard clips. These CAD views show the housing. A body and eyebrow movement are planned.',
    evidence: 'Kestrel housing design · interior CAD view',
    image: '/assets/workshop/robot-interior.webp',
    imageAlt: 'Engineering render with the rear housing removed to show the internal camera board and mouth servo.',
  },
  server: {
    name: 'Infrastructure',
    title: 'Operating Verba',
    description: 'I run Verba’s production servers with Linux, Docker and Nginx. I investigate bugs and restore service during outages. Reports from users help me decide what to fix next.',
    evidence: 'Verba’s public status page, captured in December 2026.',
    capture: {
      label: 'Verba Status',
      src: '/assets/verba-screens/status.webp', alt: 'Verba’s public status page with its core services expanded to show the website, API and database.',
      width: 1920, height: 1080,
      compact: {src: '/assets/verba-screens/status-small.webp', width: 960, height: 540},
    },
    linkText: 'View live status',
    href: 'https://status.verba.ink/',
  },
} as const;

export type ObjectKey = keyof typeof deskObjects;
