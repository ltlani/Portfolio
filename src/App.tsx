import {useEffect, useRef, useState} from 'react';
import {Icon, Add} from '@/components/quartz/icon';
import {DeskInspector} from './DeskInspector';
import {ProjectGallery} from './ProjectGallery';
import {ProgrammerScene} from './ProgrammerScene';
import {Testimonials} from './Testimonials';
import {Contact} from './Contact';
import {deskObjects, links, type ObjectKey} from './data';

function Navigation() {
  return <header className="masthead">
    <nav aria-label="Main navigation">
      <a href="#about">About</a><a href="#work">Work</a>
      <a className="monogram" href="#top" aria-label="ol. — Ouadie Laachkar, home">ol<span>.</span></a>
      <a href="#contact">Contact</a><a href={links.cv} target="_blank" rel="noreferrer">CV <span aria-hidden="true">↗</span></a>
    </nav>
  </header>;
}

function Workbench() {
  const stage = useRef<HTMLDivElement>(null);
  const [unavailable, setUnavailable] = useState(false);
  const [noRoom, setNoRoom] = useState(false);
  useEffect(() => {
    const node = stage.current;
    if (!node || unavailable) return;
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const fine = matchMedia('(hover: hover) and (pointer: fine)');
    let frame = 0;
    let visible = false;
    let x = 0, y = 0;
    function paint() {
      frame = 0;
      if (!node) return;
      const progress = reduced.matches ? 0 : Math.min(1, Math.max(0, -node.getBoundingClientRect().top / node.offsetHeight));
      node.style.setProperty('--shift-x', x.toFixed(2) + 'px');
      node.style.setProperty('--shift-y', y.toFixed(2) + 'px');
      node.style.setProperty('--lift', (progress * 24).toFixed(2) + 'px');
    }
    function schedule() { if (visible && !frame && !reduced.matches) frame = requestAnimationFrame(paint); }
    function move(e: PointerEvent) {
      if (!node || !fine.matches || reduced.matches || e.pointerType === 'touch') return;
      const rect = node.getBoundingClientRect();
      x = ((e.clientX-rect.left)/rect.width-.5)*12;
      y = ((e.clientY-rect.top)/rect.height-.5)*8;
      schedule();
    }
    function reset() { x = 0; y = 0; paint(); }
    const observer = new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); });
    observer.observe(node);
    node.addEventListener('pointermove', move);
    node.addEventListener('pointerleave', reset);
    window.addEventListener('scroll', schedule, {passive:true});
    reduced.addEventListener('change', reset);
    return () => {
      cancelAnimationFrame(frame); observer.disconnect();
      node.removeEventListener('pointermove', move); node.removeEventListener('pointerleave', reset);
      window.removeEventListener('scroll', schedule); reduced.removeEventListener('change', reset);
    };
  }, [unavailable]);
  return <div ref={stage} className={'workbench' + (unavailable ? ' workbench-fallback' : '')} role="group" aria-label="Interactive engineering workbench">
    {unavailable && <p>Explore my workbench</p>}
    {!unavailable && !noRoom && <div className="room-motion" aria-hidden="true">
      <img className="room-art" src="/assets/workshop/desk-room.webp" srcSet="/assets/workshop/desk-room-small.webp 820w, /assets/workshop/desk-room.webp 1500w" sizes="(max-width: 720px) 112vw, 820px" alt="" width="1500" height="1200" fetchPriority="high" onError={() => setNoRoom(true)}/>
    </div>}
    <div className="table-motion"><div className="table-layer">
      {!unavailable && <img className="desk-art" src="/assets/workshop/desk.webp" srcSet="/assets/workshop/desk-small.webp 820w, /assets/workshop/desk.webp 1500w" sizes="(max-width: 720px) 112vw, 820px" alt="Ouadie’s illustrated Amsterdam workbench, with Verba open on the monitor and the Kestrel robot housing beside it." width="1500" height="1200" fetchPriority="high" onError={() => setUnavailable(true)}/>}
      {(Object.keys(deskObjects) as ObjectKey[]).map(key =>
        <DeskInspector key={key} object={key} className={'desk-pin pin-' + key} label={'Explore ' + deskObjects[key].name}>
          <span className="pin-center"><Icon icon={Add}/></span><span className="pin-name">{deskObjects[key].name}</span>
        </DeskInspector>
      )}
    </div></div>
  </div>;
}

function Hero() {
  return <section className="hero" aria-labelledby="name">
    <div className="hero-copy">
      <h1 id="name"><span>Ouadie</span>{' '}<span>Laachkar</span></h1>
      <p>Software engineer &amp; founder in Amsterdam.</p>
    </div>
    <Workbench/>
    <p className="availability">Available for paid remote work <span aria-hidden="true">·</span> <strong>8–12 hours a week</strong></p>
  </section>;
}

function About() {
  return <section className="about" id="about" tabIndex={-1} aria-labelledby="about-title">
    <div className="about-copy">
      <h2 className="section-title" id="about-title">About me</h2>
      <p className="personal-intro">I run <a href="#verba">Verba</a>, build software for clients and have a <a href="#robotics">talking robot</a> on my desk.</p>
      <div id="approach" className="personal-detail">
        <p>I founded Verba in August 2025 and work on it with Jaeden Fernandes. I build its AI features, keep the servers running and get them back online when something breaks. I also plan releases with the team, handle public relations and answer users’ questions.</p>
        <p>I’m 17 and study at Het Amsterdams Lyceum in Amsterdam.</p>
      </div>
      <a className="cv-key" href={links.cv} target="_blank" rel="noreferrer"><span className="cv-key-face">Read my CV <span aria-hidden="true">↗</span></span></a>
    </div>
    <ProgrammerScene/>
  </section>;
}

export default function App() {
  useEffect(() => {
    // On a direct link the browser can look for the fragment before React mounts.
    const fragment = window.location.hash;
    if (!fragment || performance.getEntriesByType('navigation').some(entry =>
      (entry as PerformanceNavigationTiming).type === 'back_forward')) return;
    const frame = requestAnimationFrame(() => {
      if (window.scrollY === 0 && window.location.hash === fragment) {
        document.getElementById(fragment.slice(1))?.scrollIntoView({block: 'start', behavior: 'instant'});
      }
    });
    return () => cancelAnimationFrame(frame);
  }, []);
  return <div id="top">
    <a className="skip-link" href="#main">Skip to content</a>
    <Navigation/>
    <main id="main" tabIndex={-1}>
      <Hero/><About/><Testimonials/><ProjectGallery/>
    </main>
    <Contact/>
  </div>;
}
