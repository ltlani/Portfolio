import {useRef, useState, type KeyboardEvent} from 'react';
import {ArrowLeft, ArrowRight, Icon} from '@/components/quartz/icon';
import {reviewRows, verbaDiscordReviews, type Review, type ReviewRow} from './feedback';
import './testimonials.css';

function ReviewBody({author, portrait, href, context, text, linkLabel}: Review) {
  return <>
    <blockquote>“{text}”</blockquote>
    <div className="feedback-byline">
      <img src={portrait} width="40" height="40" alt="" loading="lazy" decoding="async"/>
      <div>
        <a href={href} aria-label={linkLabel} target="_blank" rel="noreferrer">{author} <span aria-hidden="true">↗</span></a>
        <small>{context}</small>
      </div>
    </div>
  </>;
}

function FeedbackStrip({row}: {row: ReviewRow}) {
  const track = useRef<HTMLDivElement>(null);
  const requestedIndex = useRef<number | null>(null);
  const [active, setActive] = useState(0);
  const total = row.entries.length;
  const trackId = 'feedback-' + row.id;

  function scrollToEntry(index: number) {
    const node = track.current;
    if (!node) return;
    const target = (index + total) % total;
    requestedIndex.current = target;
    node.scrollTo({left: target * node.getBoundingClientRect().width});
  }

  function step(direction: number) {
    scrollToEntry((requestedIndex.current ?? active) + direction);
  }

  function beginManualScroll() {
    const node = track.current;
    if (node && requestedIndex.current !== null) {
      node.scrollTo({left: node.scrollLeft, behavior: 'instant'});
    }
    requestedIndex.current = null;
  }

  function browseWithKeys(event: KeyboardEvent<HTMLDivElement>) {
    if (event.target !== event.currentTarget) return;
    switch (event.key) {
      case 'ArrowRight': step(1); break;
      case 'ArrowLeft': step(-1); break;
      case 'Home': scrollToEntry(0); break;
      case 'End': scrollToEntry(total - 1); break;
      default: return;
    }
    event.preventDefault();
  }

  return <section className="feedback-strip" aria-label={row.label} aria-roledescription="carousel">
    <div className="feedback-toolbar">
      <h3>{row.label}</h3>
      <div className="feedback-navigation">
        <span aria-hidden="true">{active + 1} / {total}</span>
        <button type="button" aria-label={'Previous in ' + row.label} aria-controls={trackId} onClick={() => step(-1)}><Icon icon={ArrowLeft}/></button>
        <button type="button" aria-label={'Next in ' + row.label} aria-controls={trackId} onClick={() => step(1)}><Icon icon={ArrowRight}/></button>
      </div>
    </div>
    <div ref={track} id={trackId} className="feedback-track" tabIndex={0} role="group" aria-label={row.label + ' slides'}
      onKeyDown={browseWithKeys} onPointerDown={beginManualScroll}
      onWheel={event => {if (event.deltaX || event.shiftKey) beginManualScroll();}}
      onScroll={event => {
        const node = event.currentTarget;
        const {scrollLeft, clientWidth} = node;
        if (!clientWidth) return;
        const visible = Math.min(total - 1, Math.max(0, Math.round(scrollLeft / clientWidth)));
        if (visible === requestedIndex.current && Math.abs(scrollLeft - visible * node.getBoundingClientRect().width) <= 1) {
          requestedIndex.current = null;
        }
        setActive(visible);
      }}>
      {row.entries.map((entry, index) => <div className="feedback-slide" key={entry.author} inert={index !== active}
        role="group" aria-roledescription="slide" aria-label={(index + 1) + ' of ' + total}>
        <ReviewBody {...entry}/>
      </div>)}
    </div>
    <span className="visually-hidden" role="status">{row.label}, slide {active + 1} of {total}.</span>
  </section>;
}

export function Testimonials() {
  return <section id="testimonials" className="reviews" aria-labelledby="reviews-title" aria-describedby="reviews-description">
    <div className="reviews-layout">
      <header className="reviews-heading">
        <h2 className="section-title" id="reviews-title">In their <br/>words.</h2>
        <p id="reviews-description">A client’s first impression, replies to my tutorials, and notes from people using Verba.</p>
        <a className="community-reviews-link" href={verbaDiscordReviews} target="_blank" rel="noreferrer">More reviews in the Verba Discord <span aria-hidden="true">↗</span></a>
      </header>
      <div className="feedback-strips">
        {reviewRows.map(row => row.entries.length === 1
          ? <section className="feedback-strip" key={row.id} aria-label={row.label}>
              <div className="feedback-toolbar"><h3>{row.label}</h3></div>
              <div className="feedback-slide"><ReviewBody {...row.entries[0]}/></div>
            </section>
          : <FeedbackStrip row={row} key={row.id}/>)}
      </div>
    </div>
  </section>;
}
