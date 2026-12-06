import {useState, type CSSProperties, type ReactNode} from 'react';
import {Dialog} from '@base-ui/react/dialog';
import {Tabs} from '@base-ui/react/tabs';
import {deskObjects, verbaScreens, type ObjectKey} from './data';
import './inspector.css';

type Props = {
  object: ObjectKey;
  className: string;
  children: ReactNode;
  label?: string;
};

const housingViews = [
  {
    id: 'exterior',
    name: 'Exterior',
    image: '/assets/workshop/robot-exterior.webp',
    alt: 'Exterior CAD view showing the camera opening, mouth and desk stand.',
    width: 822,
    height: 840,
  },
  {
    id: 'inside',
    name: 'Inside',
    image: deskObjects.robot.image,
    alt: deskObjects.robot.imageAlt,
    width: 724,
    height: 740,
  },
] as const;

type Capture = typeof verbaScreens[keyof typeof verbaScreens] | typeof deskObjects.server.capture;

function ProductCapture({capture, showLinkText = false}: {capture: Capture; showLinkText?: boolean}) {
  return <a className="media-inspector__full-image" href={capture.src} target="_blank" rel="noreferrer"
    aria-label={`View full size – ${capture.label} screenshot (opens in a new tab)`} aria-description={capture.alt}>
    <picture className="media-inspector__capture">
      <source media="(max-width: 649px)" srcSet={capture.compact.src} width={capture.compact.width} height={capture.compact.height}/>
      <img src={capture.src} alt={capture.alt} width={capture.width} height={capture.height}/>
    </picture>
    {showLinkText && <span className="media-inspector__enlarge">View full size <span aria-hidden="true">↗</span></span>}
  </a>;
}

function VerbaViews() {
  const views = Object.entries(verbaScreens);
  return <Tabs.Root className="media-inspector__screens" defaultValue="dashboard">
    <Tabs.List className="media-inspector__tabs" aria-label="Verba product views" activateOnFocus>
      {views.map(([key, view]) => <Tabs.Tab key={key} value={key}>{view.label}</Tabs.Tab>)}
    </Tabs.List>
    {views.map(([key, view]) => <Tabs.Panel key={key} value={key} className="media-inspector__product-panel">
      <ProductCapture capture={view}/>
    </Tabs.Panel>)}
  </Tabs.Root>;
}

function RobotViews() {
  return (
    <Tabs.Root className="media-inspector__views" defaultValue="exterior">
      <Tabs.List className="media-inspector__tabs" aria-label="Housing CAD view" activateOnFocus>
        {housingViews.map(view => <Tabs.Tab key={view.id} value={view.id}>{view.name}</Tabs.Tab>)}
      </Tabs.List>
      {housingViews.map(view => (
        <Tabs.Panel key={view.id} value={view.id} className="media-inspector__cad">
          <img src={view.image} alt={view.alt} width={view.width} height={view.height}/>
        </Tabs.Panel>
      ))}
    </Tabs.Root>
  );
}

export function DeskInspector({object, className, children, label}: Props) {
  const item = deskObjects[object];
  const [offset, setOffset] = useState({x: 0, y: 0});

  function measureOrigin(button: HTMLElement) {
    const rect = button.getBoundingClientRect();
    const x = rect.left + rect.width / 2 - window.innerWidth / 2;
    const y = rect.top + rect.height / 2 - window.innerHeight / 2;
    const factor = Math.min(.09, 30 / Math.max(1, Math.hypot(x, y)));
    setOffset({x: x * factor, y: y * factor});
  }

  const motion = {'--inspector-x': offset.x + 'px', '--inspector-y': offset.y + 'px'} as CSSProperties;
  return (
    <Dialog.Root>
      <Dialog.Trigger className={className} aria-label={label} onClick={event => measureOrigin(event.currentTarget)}>
        {children}
      </Dialog.Trigger>
      <Dialog.Portal>
        <Dialog.Backdrop className="media-inspector-scrim"/>
        <Dialog.Popup className="media-inspector" data-object={object} style={motion}>
          <Dialog.Close className="media-inspector__close" aria-label="Close detail">
            <span aria-hidden="true"/>
          </Dialog.Close>
          <div className="media-inspector__content">
            <Dialog.Title className="media-inspector__title">{item.title}</Dialog.Title>
            {object === 'robot' ? (
              <RobotViews/>
            ) : object === 'screen' ? (
              <VerbaViews/>
            ) : (
              <figure className="media-inspector__product">
                <ProductCapture capture={deskObjects.server.capture} showLinkText/>
                <figcaption>{deskObjects.server.evidence}</figcaption>
              </figure>
            )}
            <div className="media-inspector__copy">
              <Dialog.Description>{item.description}</Dialog.Description>
              {'href' in item && (
                <a className="media-inspector__link" href={item.href} target="_blank" rel="noreferrer">
                  {item.linkText}<span aria-hidden="true">↗</span>
                </a>
              )}
            </div>
          </div>
        </Dialog.Popup>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
