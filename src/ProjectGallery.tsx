import {useEffect, useRef, useState, type CSSProperties, type PointerEvent, type TouchEvent} from 'react';
import {Tabs} from '@base-ui/react/tabs';
import {Icon, ArrowLeft, ArrowRight, Repeat} from '@/components/quartz/icon';
import {DeskInspector} from './DeskInspector';
import {moreProjects, projects, type ProjectImage} from './projects';
import './gallery.css';

type Project = typeof projects[number];
type Selection = Project['id'] | 'more-projects';
type Direction = -1 | 1;
type Slide = {
  active: Selection;
  turned: boolean;
  from: {id: Selection; turned: boolean} | null;
  direction: Direction;
};
const slideDuration = 3000;

function selectSlide(slide: Slide, id: Selection, direction?: Direction): Slide {
  if (slide.active === id) return slide;
  const from = projects.findIndex(project => project.id === slide.active);
  const to = projects.findIndex(project => project.id === id);
  return {
    active: id,
    turned: false,
    from: {id: slide.active, turned: slide.turned},
    direction: direction ?? (to < from ? -1 : 1),
  };
}
const reducedMotionQuery = '(prefers-reduced-motion: reduce)';

function selectionFromHash(): Selection | undefined {
  const hash = window.location.hash.slice(1);
  if (hash === 'more-projects') return hash;
  return projects.find(project => project.id === hash)?.id;
}

function Art({image}: {image: ProjectImage}) {
  const photo = <img src={image.src} width={image.width} height={image.height}
    alt={image.alt} draggable={false} loading="lazy" decoding="async"/>;
  if (!image.compact) return photo;
  return <picture>
    <source media="(max-width: 540px)" srcSet={image.compact.src} width={image.compact.width} height={image.compact.height}/>
    {photo}
  </picture>;
}

function peek(event: PointerEvent<HTMLButtonElement>) {
  if (event.pointerType !== 'mouse' || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const control = event.currentTarget;
  const rect = control.getBoundingClientRect();
  const x = (event.clientX - rect.left) / rect.width - .5;
  const y = (event.clientY - rect.top) / rect.height - .5;
  control.style.setProperty('--tilt-x', (-5 * y).toFixed(2) + 'deg');
  control.style.setProperty('--tilt-y', (8 * x).toFixed(2) + 'deg');
}

type ProofProps = {
  project: Project;
  turned: boolean;
  onTurn: () => void;
  step: (direction: Direction) => void;
};

function ProjectProof({project, turned, onTurn, step}: ProofProps) {
  const touch = useRef<{x: number; y: number} | null>(null);
  const swiped = useRef(false);
  function finishSwipe(event: TouchEvent) {
    const origin = touch.current;
    touch.current = null;
    if (!origin || !event.changedTouches.length) return;
    const dx = event.changedTouches[0].clientX - origin.x;
    const dy = event.changedTouches[0].clientY - origin.y;
    if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.6) {
      swiped.current = true;
      step(dx < 0 ? 1 : -1);
    }
  }
  const {width, height, compact}: ProjectImage = project.front;
  const proportions = {
    '--large-print-ratio': width / height,
    '--small-print-ratio': compact && compact.width / compact.height,
  } as CSSProperties;
  return <figure className="proof" data-turned={turned || undefined} style={proportions}>
    <button className="proof-toggle" type="button" aria-describedby={'view-' + project.id}
      onPointerMove={peek} onPointerLeave={e => {
        e.currentTarget.style.removeProperty('--tilt-x');
        e.currentTarget.style.removeProperty('--tilt-y');
      }}
      onTouchStart={e => {
        swiped.current = false;
        touch.current = e.touches.length === 1 ? {x:e.touches[0].clientX, y:e.touches[0].clientY} : null;
      }} onTouchCancel={() => { touch.current = null; }} onTouchEnd={finishSwipe}
      onClick={e => { if (!swiped.current || !e.detail) onTurn(); swiped.current = false; }}>
      <span className="proof-visual" aria-hidden="true">
        <span className="proof-tilt"><span className="proof-turn">
          <span className="proof-face"><Art image={project.front}/></span>
          <span className="proof-face proof-reverse"><Art image={project.back}/></span>
        </span></span>
      </span>
      <span className="turn-command"><Icon icon={Repeat} size={16}/>{turned ? 'Return to the first view' : project.reveal}</span>
    </button>
    <figcaption className="visually-hidden" id={'view-' + project.id} aria-live="polite">
      {turned ? project.back.alt : project.front.alt}
    </figcaption>
  </figure>;
}

function AdditionalProjects() {
  return <div className="project-archive">
    {moreProjects.map(p => <article key={p.url}>
      <h3>{p.name}</h3>
      <p>{p.description}</p>
      <a href={p.url} target="_blank" rel="noreferrer">{p.url} <span aria-hidden="true">↗</span></a>
    </article>)}
  </div>;
}

export function ProjectGallery() {
  const section = useRef<HTMLElement>(null);
  const keyboardInput = useRef(false);
  const [slide, setSlide] = useState<Slide>(() => ({
    active: selectionFromHash() || 'verba', from: null, direction: 1, turned: false,
  }));
  const [deepLink, setDeepLink] = useState(() => Boolean(selectionFromHash()));
  const [reducedMotion, setReducedMotion] = useState(() => matchMedia(reducedMotionQuery).matches);
  const [inView, setInView] = useState(false);
  const [visible, setVisible] = useState(() => !document.hidden);
  const [hovering, setHovering] = useState(false);
  const [focused, setFocused] = useState(false);
  const [touching, setTouching] = useState(false);
  const {active, turned} = slide;
  const current = projects.find(p => p.id === active);
  const index = current ? projects.indexOf(current) : 0;
  const previous = projects[(index + projects.length - 1) % projects.length];
  const next = projects[(index + 1) % projects.length];

  useEffect(() => {
    function sync() {
      const target = selectionFromHash();
      setDeepLink(Boolean(target));
      if (target) setSlide(previous => selectSlide(previous, target));
    }
    const observer = new IntersectionObserver(([entry]) => setInView(entry.intersectionRatio >= .25), {threshold: .25});
    if (section.current) observer.observe(section.current);
    const preference = matchMedia(reducedMotionQuery);
    function onPreferenceChange() { setReducedMotion(preference.matches); }
    function onVisibilityChange() { setVisible(!document.hidden); }
    preference.addEventListener('change', onPreferenceChange);
    document.addEventListener('visibilitychange', onVisibilityChange);
    window.addEventListener('hashchange', sync);
    return () => {
      observer.disconnect();
      preference.removeEventListener('change', onPreferenceChange);
      document.removeEventListener('visibilitychange', onVisibilityChange);
      window.removeEventListener('hashchange', sync);
    };
  }, []);

  useEffect(() => {
    if (!current || !inView || !visible || reducedMotion || deepLink || hovering || focused || touching || turned) return;
    const timer = window.setTimeout(() => setSlide(previous => selectSlide(previous, next.id, 1)), slideDuration);
    return () => clearTimeout(timer);
  }, [current, next, inView, visible, reducedMotion, deepLink, hovering, focused, touching, turned]);

  function choose(id: Selection, direction?: Direction) {
    setSlide(previous => selectSlide(previous, id, direction));
    if (selectionFromHash()) history.replaceState(history.state, '', '#' + id);
  }

  return <section className="work" id="work" ref={section} tabIndex={-1} aria-labelledby="work-title"
    onFocusCapture={e => {
      const field = e.target;
      setFocused(field !== e.currentTarget && (keyboardInput.current || field.matches(':focus-visible') || Boolean(field.closest('[role=dialog]'))));
    }}
    onKeyDownCapture={e => {
      if (e.target !== e.currentTarget) {
        keyboardInput.current = true;
        setFocused(true);
      }
    }}
    onPointerDownCapture={e => {
      keyboardInput.current = false;
      setFocused(Boolean((e.target as Element).closest('[role=dialog]')));
    }}
    onBlurCapture={e => { if (!e.currentTarget.contains(e.relatedTarget)) setFocused(false); }}
    onPointerOver={e => {
      if (e.pointerType === 'mouse') setHovering(Boolean((e.target as Element).closest('button, a, .work-caption')));
    }}
    onPointerLeave={() => setHovering(false)}
    onTouchStart={() => setTouching(true)}
    onTouchEnd={() => setTouching(false)}
    onTouchCancel={() => setTouching(false)}>
    <span id="verba" className="project-anchor"/><span id="robotics" className="project-anchor"/>
    <span id="austin" className="project-anchor"/>
    <span id="more-projects" className="project-anchor"/>
    <h2 className="section-title" id="work-title">Selected work</h2>
    <Tabs.Root value={active} onValueChange={(value: Selection) => choose(value)}>
      <div className="gallery-tools">
        <Tabs.List className="project-index" aria-label="Select a project" activateOnFocus>
          {projects.map(p => <Tabs.Tab value={p.id} key={p.id}>{p.name}</Tabs.Tab>)}
          <Tabs.Tab value="more-projects">More projects</Tabs.Tab>
        </Tabs.List>
      </div>
      <div className="gallery-reel" hidden={!current} data-direction={slide.direction > 0 ? 'next' : 'previous'}>
        <button type="button" className="neighbor neighbor-prev" aria-label={'Preview ' + previous.name} onClick={() => choose(previous.id, -1)}>
          <span className="neighbor-image" aria-hidden="true"><Art image={previous.front}/></span>
          <span className="neighbor-label" aria-hidden="true"><Icon icon={ArrowLeft} size={12}/>{previous.name}</span>
        </button>
        <div className="gallery-stage">
          {projects.map(p => <Tabs.Panel value={p.id} key={p.id} className="gallery-panel" keepMounted
            data-arriving={slide.from && p.id === active ? '' : undefined}
            data-departing={p.id === slide.from?.id ? '' : undefined}>
            <ProjectProof project={p} turned={p.id === active ? turned : Boolean(p.id === slide.from?.id && slide.from.turned)}
              onTurn={() => setSlide(previous => ({...previous, turned: !previous.turned}))}
              step={direction => choose(direction > 0 ? next.id : previous.id, direction)}/>
            <div className="work-caption">
              <p>{p.description}</p>
              {p.href ? <a className="text-link project-url" href={p.href} target="_blank" rel="noreferrer">{p.href} <span aria-hidden="true">↗</span></a>
                : <DeskInspector object="robot" className="text-link" label="Inspect the robot housing">Inspect the robot housing <span aria-hidden="true">↗</span></DeskInspector>}
            </div>
          </Tabs.Panel>)}
        </div>
        <button type="button" className="neighbor neighbor-next" aria-label={'Preview ' + next.name} onClick={() => choose(next.id, 1)}>
          <span className="neighbor-image" aria-hidden="true"><Art image={next.front}/></span>
          <span className="neighbor-label" aria-hidden="true">{next.name}<Icon icon={ArrowRight} size={12}/></span>
        </button>
      </div>
      <Tabs.Panel value="more-projects" className="archive-panel"><AdditionalProjects/></Tabs.Panel>
    </Tabs.Root>
  </section>;
}
