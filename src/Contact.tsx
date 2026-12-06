import {useEffect, useRef, useState} from 'react';
import {Checkmark, Copy, Globe, Icon} from '@/components/quartz/icon';
import {links} from './data';
import './contact.css';

const portrait = '(max-width: 680px)';
const panorama = '(min-width: 2200px)';
const reducedMotion = '(prefers-reduced-motion: reduce)';
const film = {
  desktop: '/assets/contact-media/studio-loop.mp4?v=kestrel-framed',
  phone: '/assets/contact-media/studio-portrait.mp4?v=kestrel-framed',
  panorama: '/assets/contact-media/studio-panorama.mp4?v=kestrel-framed',
};

function ContactFilm() {
  const video = useRef<HTMLVideoElement>(null);

  useEffect(() => {
    const player = video.current;
    if (!player || !window.IntersectionObserver) return;

    const motion = matchMedia(reducedMotion);
    const narrow = matchMedia(portrait);
    const wide = matchMedia(panorama);
    const connection = (navigator as Navigator & {connection?: EventTarget & {saveData?: boolean}}).connection;
    let inView = false;

    function sync() {
      if (!player) return;
      if (motion.matches || connection?.saveData) {
        if (player.hasAttribute('src')) {
          player.pause();
          player.removeAttribute('data-playing');
          player.removeAttribute('src');
          player.load();
        }
        return;
      }
      if (!inView || document.hidden) {
        player.pause();
        return;
      }
      const source = narrow.matches ? film.phone : wide.matches ? film.panorama : film.desktop;
      if (player.getAttribute('src') !== source) {
        player.removeAttribute('data-playing');
        player.src = source;
      }
      if (player.paused) player.play().catch(() => { /* The poster remains available. */ });
    }

    const observer = new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      sync();
    });
    observer.observe(player);
    motion.addEventListener('change', sync);
    narrow.addEventListener('change', sync);
    wide.addEventListener('change', sync);
    connection?.addEventListener('change', sync);
    document.addEventListener('visibilitychange', sync);
    return () => {
      observer.disconnect();
      motion.removeEventListener('change', sync);
      narrow.removeEventListener('change', sync);
      wide.removeEventListener('change', sync);
      connection?.removeEventListener('change', sync);
      document.removeEventListener('visibilitychange', sync);
      player.pause();
    };
  }, []);

  return <div className="contact-film" aria-hidden="true">
    <picture>
      <source media={portrait} srcSet="/assets/contact-media/studio-portrait.webp?v=kestrel-framed"/>
      <source media={panorama} srcSet="/assets/contact-media/studio-panorama.webp?v=kestrel-framed"/>
      <img src="/assets/contact-media/studio-poster.webp?v=kestrel-framed" alt="" width="1440" height="810" loading="lazy"/>
    </picture>
    <video ref={video} muted loop playsInline preload="none" disablePictureInPicture
      onPlaying={e => { e.currentTarget.dataset.playing = ''; }}
      onError={e => { e.currentTarget.removeAttribute('data-playing'); }}/>
  </div>;
}

// Brand glyphs by Fonticons, Inc., Font Awesome Free 7.3.0 (CC BY 4.0).
// https://fontawesome.com/license/free
const profiles = [
  {name:'GitHub', href:links.github, width:512, glyph:'M216.5 362.5c-66-8-112.5-55.5-112.5-117 0-25 9-52 24-70-6.5-16.5-5.5-51.5 2-66 20-2.5 47 8 63 22.5 19-6 39-9 63.5-9s44.5 3 62.5 8.5c15.5-14 43-24.5 63-22 7 13.5 8 48.5 1.5 65.5 16 19 24.5 44.5 24.5 70.5 0 61.5-46.5 108-113.5 116.5 17 11 28.5 35 28.5 62.5l0 52C323 491.5 335.5 500 350.5 494 441 459.5 512 369 512 257 512 115.5 397 0 255.5 0S0 115.5 0 257c0 111 70.5 203 165.5 237.5 13.5 5 26.5-4 26.5-17.5l0-40c-7 3-16 5-24 5-33 0-52.5-18-66.5-51.5-5.5-13.5-11.5-21.5-23-23-6-.5-8-3-8-6 0-6 10-10.5 20-10.5 14.5 0 27 9 40 27.5 10 14.5 20.5 21 33 21s20.5-4.5 32-16c8.5-8.5 15-16 21-21z'},
  {name:'LinkedIn', href:links.linkedin, width:448, glyph:'M100.3 448l-92.9 0 0-299.1 92.9 0 0 299.1zM53.8 108.1C24.1 108.1 0 83.5 0 53.8 0 39.5 5.7 25.9 15.8 15.8s23.8-15.8 38-15.8 27.9 5.7 38 15.8 15.8 23.8 15.8 38c0 29.7-24.1 54.3-53.8 54.3zM447.9 448l-92.7 0 0-145.6c0-34.7-.7-79.2-48.3-79.2-48.3 0-55.7 37.7-55.7 76.7l0 148.1-92.8 0 0-299.1 89.1 0 0 40.8 1.3 0c12.4-23.5 42.7-48.3 87.9-48.3 94 0 111.3 61.9 111.3 142.3l0 164.3-.1 0z'},
  {name:'Website', href:links.website},
] as const;

export function Contact() {
  const [feedback, setFeedback] = useState('');
  const email = useRef<HTMLAnchorElement>(null);
  const reset = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => () => { if (reset.current) clearTimeout(reset.current); }, []);

  async function copyEmail() {
    try {
      await navigator.clipboard.writeText(links.email);
      setFeedback('Email copied.');
    } catch {
      const selection = window.getSelection();
      if (email.current && selection) {
        const range = document.createRange();
        range.selectNodeContents(email.current);
        selection.removeAllRanges();
        selection.addRange(range);
      }
      setFeedback('Select and copy the email address.');
    }
    if (reset.current) clearTimeout(reset.current);
    reset.current = setTimeout(() => setFeedback(''), 3500);
  }

  return <footer id="contact" className="contact" aria-labelledby="contact-title" tabIndex={-1}>
    <svg className="contact-crown" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">
      <path d="M0 0H100V100Q50 -100 0 100Z"/>
    </svg>
    <div className="contact-scene">
      <ContactFilm/>
      <div className="contact-copy">
        <h2 id="contact-title">Let’s work<br/>together.</h2>
        <p>Open to paid, fully remote engineering work.<br/>8–12 hours a week.</p>
        <div className="email-row">
          <a ref={email} href={'mailto:' + links.email}>{links.email}</a>
          <button type="button" onClick={copyEmail} aria-label="Copy email address">
            <Icon icon={feedback === 'Email copied.' ? Checkmark : Copy}/>
          </button>
        </div>
        <span className="copy-result" role="status">{feedback}</span>
      </div>
    </div>
    <nav className="profiles" aria-label="Contact links">
      {profiles.map(profile =>
        <a key={profile.name} href={profile.href}
          target={profile.name === 'Website' ? undefined : '_blank'}
          rel={profile.name === 'Website' ? undefined : 'noreferrer'}>
          <span className="profile-symbol" aria-hidden="true">
            {'glyph' in profile ? <svg viewBox={`0 0 ${profile.width} 512`} focusable="false"><path fill="currentColor" d={profile.glyph}/></svg> : <Icon icon={Globe}/>}
          </span>
          {profile.name}
        </a>
      )}
    </nav>
    <div className="footer-line">
      <a href={links.cv} download>Download CV</a>
      <a href="#top">Back to top <span aria-hidden="true">↑</span></a>
    </div>
  </footer>;
}
