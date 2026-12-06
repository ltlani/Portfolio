import {links} from './data';

export type Review = {
  author: string;
  context: string;
  text: string;
  portrait: string;
  href: string;
  linkLabel: string;
};

export type ReviewRow = {
  id: string;
  label: string;
  entries: Review[];
};

export const verbaDiscordReviews = 'https://discord.com/channels/1387134759049629777/1387134760484339741';

export const reviewRows: ReviewRow[] = [
  {
    id: 'client', label: 'Client work',
    entries: [{
      author: 'Austin Julio Broughton',
      context: 'On seeing his website for the first time',
      text: 'This is absolutely beautiful',
      portrait: '/assets/testimonials/austin-julio-broughton.webp',
      href: links.austin,
      linkLabel: 'Visit Austin Julio Broughton’s website',
    }],
  },
  {
    id: 'tutorials', label: 'Verba tutorials',
    entries: [
      {
        author: '@pulograine',
        context: 'After their Discord bot came online',
        text: '@ltlani Yes it works perfectly tysm for the tutorial!! :)',
        portrait: '/assets/testimonials/youtube-pulograine.webp',
        href: 'https://www.youtube.com/watch?v=CnluG6HV6mQ&lc=UgxFjkjptTfoiQ4COgB4AaABAg.AL2B7hr_UGyAL2gXRcWoys',
        linkLabel: 'Read @pulograine’s reply on YouTube',
      },
      {
        author: '@Paragwn',
        context: 'On the Discord bot setup walkthrough',
        text: 'it works thanks',
        portrait: '/assets/testimonials/youtube-paragwn.webp',
        href: 'https://www.youtube.com/watch?v=CnluG6HV6mQ&lc=UgzPTFl6gytXYIDAC7t4AaABAg',
        linkLabel: 'Read @Paragwn’s comment on YouTube',
      },
      {
        author: '@fatinelhaji6570',
        context: 'On my chatbot setup speedrun',
        text: 'Amazung video thx',
        portrait: '/assets/testimonials/youtube-fatinelhaji6570.webp',
        href: 'https://www.youtube.com/watch?v=TtpirkapIdo&lc=UgzGE-W7Y1XIH80XlNt4AaABAg',
        linkLabel: 'Read @fatinelhaji6570’s comment on YouTube',
      },
    ],
  },
  {
    id: 'verba', label: 'Using Verba',
    entries: [
      {
        author: 'u/xXG0DLessXx',
        portrait: '/assets/testimonials/reddit-xxg0dlessxx.webp',
        context: 'On chatting with a character in Discord',
        text: 'It’s pretty good if you prompt it right. Like making a detailed character.',
        href: 'https://www.reddit.com/r/jailbreak_/comments/1pru0br/comment/o2k8t02/',
        linkLabel: 'Read u/xXG0DLessXx’s comment on Reddit',
      },
      {
        author: 'u/LionFireGreen',
        portrait: '/assets/testimonials/reddit-lionfiregreen.webp',
        context: 'On making Undertale characters for Discord',
        text: 'i use verba.ink (no code) i recommend checking out some yt tutorials about it before actually making one',
        href: 'https://www.reddit.com/r/Undertale/comments/1svhy7q/comment/oi8btbk/',
        linkLabel: 'Read u/LionFireGreen’s comment on Reddit',
      },
    ],
  },
];
