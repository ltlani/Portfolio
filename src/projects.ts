import {links, verbaScreens} from './data';

export type ProjectImage = {
  src: string;
  width: number;
  height: number;
  alt: string;
  compact?: {src: string; width: number; height: number};
};

type Project = {
  id: string;
  name: string;
  front: ProjectImage;
  back: ProjectImage;
  reveal: string;
  description: string;
  href: string | null;
};

export const projects = [
  {
    id: 'verba', name: 'Verba',
    front: verbaScreens.landing,
    back: verbaScreens.explore,
    reveal: 'See Explore',
    description: 'I founded Verba, an AI character platform with 30,000+ users. I build the product and its AI integrations, operate the servers and work directly with the people who use it.',
    href: links.verba,
  },
  {
    id: 'robotics', name: 'Kestrel',
    front: {src: '/assets/workshop/robot-exterior.webp', width: 822, height: 840, alt: 'Exterior CAD view of Kestrel’s desk stand, camera openings and articulated mouth.'},
    back: {src: '/assets/workshop/robot-interior.webp', width: 724, height: 740, alt: 'Kestrel’s housing opened from behind, exposing the boards, camera assembly and wiring.'},
    reveal: 'Look inside Kestrel',
    description: 'I built a talking robot head for my desk. A camera gives it vision, a language model lets it call tools, and its mouth moves as it speaks. Turn the housing over to see how the electronics fit inside.',
    href: null,
  },
  {
    id: 'austin', name: 'Austin Julio Broughton',
    front: {src: '/assets/austin-website.webp', width: 1280, height: 720, alt: 'Austin Julio Broughton’s website with his portrait and a gold cross set into the lettering of his name.'},
    back: {src: '/assets/gallery/austin-conversation.webp', width: 1280, height: 721, alt: 'The In Conversation section of his site, playing his CNN and Jubilee town hall panel appearance.'},
    reveal: 'See the debate reel',
    description: 'Political commentator Austin Julio Broughton co-hosts Jubilee’s The Split and appeared on the CNN and Jubilee town hall livecast. I worked with him to bring that on-camera presence to his website, from the lettering in his name to the edited debate reel.',
    href: links.austin,
  },
] as const satisfies readonly Project[];

export const moreProjects = [
  {
    name: 'Hand tracking', description: 'Turn the volume up or down by pinching two fingers in front of a webcam.',
    url: 'https://github.com/ltlani/hand-track',
  },
  {
    name: 'WebAssembly Pong', description: 'A Python and Pygame experiment that brings a paddle game into the browser.',
    url: 'https://github.com/ltlani/ping-pong-with-webassembly',
  },
  {
    name: 'Plain Language for VS Code', description: 'A candy-colored editor theme with syntax highlighting and file icons for Plain Language.',
    url: 'https://marketplace.visualstudio.com/items?itemName=OuadieLaachkar.plain-language-icons',
  },
];
