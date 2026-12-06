import {useEffect, useRef} from 'react';

export function ProgrammerScene() {
  const scene = useRef<HTMLElement>(null);
  const video = useRef<HTMLVideoElement>(null);

  useEffect(() => {
    const figure = scene.current;
    const player = video.current;
    if (!figure || !player || !window.IntersectionObserver || !CSS.supports('mask-image', 'url("")')) return;

    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const connection = (navigator as Navigator & {connection?: EventTarget & {saveData?: boolean}}).connection;
    let visible = false;

    function sync() {
      if (!player) return;
      if (motion.matches || connection?.saveData) {
        if (player.hasAttribute('src')) {
          player.pause();
          player.removeAttribute('src');
          player.load();
        }
        return;
      }
      if (!visible || document.hidden) {
        player.pause();
        return;
      }
      if (!player.hasAttribute('src')) player.src = '/assets/about-programmer/programmer.mp4?v=transparent-desk';
      if (player.ended) player.currentTime = 0;
      void player.play().catch(() => { /* Keep the rendered still if motion is unavailable. */ });
    }

    const observer = new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting && entry.intersectionRatio >= .2;
      sync();
    }, {threshold: .2});
    observer.observe(figure);
    motion.addEventListener('change', sync);
    connection?.addEventListener('change', sync);
    document.addEventListener('visibilitychange', sync);
    return () => {
      observer.disconnect();
      motion.removeEventListener('change', sync);
      connection?.removeEventListener('change', sync);
      document.removeEventListener('visibilitychange', sync);
      player.pause();
    };
  }, []);

  return <figure className="programmer-scene" ref={scene}>
    <img src="/assets/about-programmer/programmer.webp?v=transparent-desk" width="960" height="760" loading="lazy"
      alt="3D illustration of a programmer sitting at a desk and typing at a computer."/>
    <video ref={video} muted playsInline preload="none" disablePictureInPicture aria-hidden="true"
      onPlaying={e => { e.currentTarget.dataset.ready = ''; }}
      onEmptied={e => { e.currentTarget.removeAttribute('data-ready'); }}
      onError={e => { e.currentTarget.removeAttribute('data-ready'); }}/>
  </figure>;
}
