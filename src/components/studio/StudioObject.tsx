import {useId, useRef, type PointerEvent} from 'react';
export function StudioObject({mode}: {mode: string}) {
  const id = useId().replace(/:/g, '');
  const object = useRef<HTMLDivElement>(null);
  const paint = (event: PointerEvent<HTMLDivElement>) => {
    if (event.pointerType !== 'mouse' || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const box = event.currentTarget.getBoundingClientRect();
    object.current?.style.setProperty('--tilt-x', `${(event.clientY - box.top - box.height / 2) / box.height * -7}deg`);
    object.current?.style.setProperty('--tilt-y', `${(event.clientX - box.left - box.width / 2) / box.width * 9}deg`);
  };
  const reset = () => { object.current?.style.setProperty('--tilt-x', '0deg'); object.current?.style.setProperty('--tilt-y', '0deg'); };
  return <div className="studio-art" data-mode={mode} onPointerMove={paint} onPointerLeave={reset}>
    <div className="art-shadow" aria-hidden="true"/>
    <div ref={object} className="studio-object" aria-hidden="true"><svg viewBox="0 0 640 540" className="object-svg">
      <defs>
        <linearGradient id={`${id}-metal`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fbfaf4"/><stop offset=".17" stopColor="#9b9e9d"/><stop offset=".24" stopColor="#e5e5df"/><stop offset=".58" stopColor="#626969"/><stop offset=".79" stopColor="#c5c6bf"/><stop offset="1" stopColor="#626665"/></linearGradient>
        <linearGradient id={`${id}-body`} x1="0" y1="0" x2=".8" y2="1"><stop stopColor="#43474a"/><stop offset=".32" stopColor="#1c2327"/><stop offset="1" stopColor="#070d13"/></linearGradient>
        <linearGradient id={`${id}-glass`} x1="0" y1="0" x2="1" y2="1"><stop stopColor="#9cc3f6" stopOpacity=".72"/><stop offset=".25" stopColor="#3865c6" stopOpacity=".4"/><stop offset=".48" stopColor="#101d3c" stopOpacity=".85"/><stop offset="1" stopColor="#0c1830"/></linearGradient>
        <linearGradient id={`${id}-copper`} x1="0" y1="0" x2="1" y2="1"><stop stopColor="#ffd29f"/><stop offset=".2" stopColor="#ee713f"/><stop offset=".58" stopColor="#bd3b12"/><stop offset=".8" stopColor="#ffc498"/><stop offset="1" stopColor="#e4592b"/></linearGradient>
        <linearGradient id={`${id}-reflection`} x1="0" y1="0" x2="1" y2="1"><stop stopColor="#fff" stopOpacity=".55"/><stop offset=".48" stopColor="#fff" stopOpacity="0"/><stop offset="1" stopColor="#b6c8ff" stopOpacity=".2"/></linearGradient>
        <pattern id={`${id}-grid`} width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#91a9cd" strokeWidth=".5" opacity=".4"/></pattern>
        <filter id={`${id}-shadow`} x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="0" dy="18" stdDeviation="17" floodColor="#192025" floodOpacity=".28"/></filter>
        <filter id={`${id}-glow`}><feGaussianBlur stdDeviation="5"/></filter>
      </defs>
      <g transform="translate(32 34) rotate(-12 280 230)" filter={`url(#${id}-shadow)`}>
        <path d="M99 62 Q104 27 143 26 H446 Q487 26 493 68 L524 372 Q528 410 491 422 L171 482 Q133 487 124 446 L68 119 Q62 84 99 62Z" fill={`url(#${id}-metal)`}/>
        <path d="M110 57 Q115 39 143 39 H440 Q474 39 478 72 L509 368 Q513 398 482 406 L170 464 Q145 469 139 440 L84 116 Q79 91 110 57Z" fill={`url(#${id}-body)`} stroke="#778084" strokeWidth="1.5"/>
        <path d="M108 103 L451 67" stroke="#fff" opacity=".18"/>
        <g fill="#d5d9d4" fontFamily="Arial, sans-serif" fontSize="11" letterSpacing="3"><text x="127" y="82">OUADIE / STUDIO</text><text x="168" y="429" transform="rotate(-10 168 429)">SOFTWARE × CURIOSITY</text></g>
        <path d="M126 135 L447 99 L477 351 L159 405Z" fill="#070c12" stroke="#6b777e" strokeWidth="1.4"/>
        <path d="M134 142 L440 108 L468 343 L166 394Z" fill={`url(#${id}-glass)`}/>
        <path d="M134 142 L440 108 L468 343 L166 394Z" fill={`url(#${id}-grid)`}/>
        <g className="art-traces" stroke="#b6d2fb" strokeWidth="1.5" fill="none" opacity=".6"><path d="M147 190 H192 L220 170 H282 M382 154 L410 174 V216 H450 M182 338 H221 L246 361 H320 M393 335 V305 H447"/><circle cx="192" cy="190" r="4"/><circle cx="410" cy="174" r="4"/><circle cx="221" cy="338" r="4"/></g>
        <g className="object-ring" transform="translate(300 249) rotate(-8)">
          <ellipse cx="0" cy="9" rx="99" ry="108" fill="#05090d"/><ellipse rx="100" ry="108" fill={`url(#${id}-metal)`}/><ellipse rx="83" ry="91" fill="#080f1c"/><ellipse cy="-2" rx="76" ry="84" fill={`url(#${id}-copper)`}/><ellipse cy="-4" rx="61" ry="69" fill="#0e1929"/>
          <path d="M-61 -24 Q-28 -73 39 -48" stroke="#f9be90" strokeWidth="3" opacity=".8" fill="none"/>
          <g stroke="#e9f2ff" strokeWidth="7" strokeLinecap="round" strokeLinejoin="round" fill="none">
            {mode === 'build' && <><path d="M-27 -20 L-45 0 L-27 20 M27 -20 L45 0 L27 20 M10 -31 L-10 31"/></>}
            {mode === 'operate' && <><rect x="-38" y="-28" width="76" height="24" rx="6"/><rect x="-38" y="10" width="76" height="24" rx="6"/><path d="M22 -16 H25 M22 22 H25"/></>}
            {mode === 'explore' && <><path d="M-32 19 L-8 -24 L16 20 L36 -12"/><circle cx="-32" cy="19" r="6"/><circle cx="-8" cy="-24" r="6"/><circle cx="16" cy="20" r="6"/><circle cx="36" cy="-12" r="6"/></>}
            {mode === 'connect' && <><path d="M-37 -29 H29 Q38 -29 38 -20 V10 Q38 19 29 19 H-5 L-28 35 V19 H-37 Q-44 19 -44 10 V-20 Q-44 -29 -37 -29Z"/><path d="M-23 -5 H-21 M-4 -5 H-2 M15 -5 H17"/></>}
          </g>
        </g>
        <path d="M134 142 L440 108 L447 164 L169 302Z" fill={`url(#${id}-reflection)`} opacity=".48"/>
        <g fill={`url(#${id}-metal)`} stroke="#10181c" strokeWidth="1.3"><circle cx="112" cy="116" r="7"/><circle cx="461" cy="84" r="7"/><circle cx="152" cy="440" r="7"/><circle cx="488" cy="380" r="7"/></g>
        <g stroke="#111a21" strokeWidth="1.5"><path d="M108 116H116 M457 84H465 M148 440H156 M484 380H492"/></g>
        <circle cx="461" cy="389" r="5" fill="#f09266"/><circle cx="461" cy="389" r="7" fill="#ff9b59" opacity=".5" filter={`url(#${id}-glow)`}/>
      </g>
      <g transform="translate(440 417) rotate(12)"><rect width="140" height="60" rx="4" fill="#f26a3d"/><path d="M12 15H128 M12 44H60" stroke="#602918" opacity=".35"/><text x="12" y="35" fill="#231c17" fontFamily="Arial,sans-serif" fontSize="11" fontWeight="700" letterSpacing="1">CURIOUS, ALWAYS.</text></g>
    </svg></div>
  </div>;
}
