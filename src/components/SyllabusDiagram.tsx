import { Maximize2, X } from 'lucide-react';
import { useEffect, useState } from 'react';
import { EXTRA_DIAGRAMS } from './diagramsExtra';

interface SyllabusDiagramProps {
  subtopicId: string;
}

/**
 * Renders crisp, theme-aware engineering diagrams ONLY for subtopics
 * where a schematic, curve, or block diagram materially speeds up understanding.
 * Returns null for text-centric / regulatory / syntax subtopics.
 */
export function SyllabusDiagram({ subtopicId }: SyllabusDiagramProps) {
  const [zoomed, setZoomed] = useState(false);
  const diagram = DIAGRAMS[subtopicId] ?? EXTRA_DIAGRAMS[subtopicId];

  useEffect(() => {
    if (!zoomed) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setZoomed(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [zoomed]);

  if (!diagram) return null;

  return (
    <>
      <figure className="relative rounded-lg bg-[var(--bg-subtle)]/70 border border-[var(--border-hairline)] p-2.5 sm:p-4 flex flex-col items-center max-w-full overflow-hidden">
        <button
          type="button"
          onClick={() => setZoomed(true)}
          title="Expand diagram"
          aria-label="Expand diagram"
          className="absolute top-2 right-2 z-10 inline-flex items-center gap-1 px-2 py-1 rounded-md text-[10px] font-medium bg-[var(--bg-surface)]/90 border border-[var(--border-hairline)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] transition-colors cursor-pointer"
        >
          <Maximize2 className="w-3 h-3" />
          <span className="hidden sm:inline">Expand</span>
        </button>

        <div
          onClick={() => setZoomed(true)}
          className="w-full max-w-full flex justify-center cursor-zoom-in [&_svg]:w-full [&_svg]:h-auto [&_svg]:max-w-[460px]"
        >
          {diagram.render()}
        </div>

        <figcaption className="text-[11px] font-mono-tech text-[var(--ink-muted)] mt-2 text-center leading-relaxed px-1">
          {diagram.caption}
        </figcaption>
      </figure>

      {zoomed && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={diagram.caption}
          onClick={() => setZoomed(false)}
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-center justify-center p-3 sm:p-6"
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="w-full max-w-4xl max-h-[90vh] rounded-xl bg-[var(--bg-surface)] border border-[var(--border-hairline)] shadow-2xl flex flex-col overflow-hidden"
          >
            <div className="px-4 py-2.5 border-b border-[var(--border-hairline)] flex items-center justify-between gap-3 shrink-0">
              <span className="text-xs font-mono-tech text-[var(--ink-muted)] truncate">
                {diagram.caption}
              </span>
              <button
                type="button"
                onClick={() => setZoomed(false)}
                aria-label="Close expanded diagram"
                className="p-1.5 rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer shrink-0"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="p-4 sm:p-6 overflow-auto flex-1 flex items-center justify-center bg-[var(--bg-subtle)]/40">
              <div className="min-w-[440px] sm:min-w-0 w-full flex justify-center [&_svg]:w-full [&_svg]:max-w-[760px] [&_svg]:h-auto">
                {diagram.render()}
              </div>
            </div>
          </div>
        </div>
      )}
    </>
  );
}

const MONO = 'JetBrains Mono, monospace';

const DIAGRAMS: Record<string, { caption: string; render: () => React.JSX.Element }> = {
  drift: {
    caption: 'Fig — Carriers drifting at v_d: all charge inside length v_d·Δt crosses the section in Δt, so I = n·q·A·v_d',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="Drift velocity in a conductor">
        <rect x="40" y="35" width="340" height="70" rx="6" fill="none" stroke="var(--ink-primary)" strokeWidth="1.8" />
        <rect x="200" y="35" width="90" height="70" fill="var(--accent-primary)" opacity="0.15" />
        <line x1="290" y1="25" x2="290" y2="115" stroke="var(--accent-warn)" strokeWidth="1.8" strokeDasharray="4 3" />
        {[[70, 55], [110, 80], [150, 58], [230, 52], [255, 85], [215, 90], [330, 60], [350, 88], [300, 78]].map(([x, y], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r="5" fill="none" stroke="var(--accent-primary)" strokeWidth="1.5" />
            <text x={x} y={y + 3.5} textAnchor="middle" fontSize="9" fill="var(--accent-primary)" fontFamily={MONO}>−</text>
          </g>
        ))}
        <g stroke="var(--ink-muted)" strokeWidth="1.3" fill="none">
          <line x1="200" y1="122" x2="290" y2="122" />
          <polyline points="207,118 200,122 207,126" />
          <polyline points="283,118 290,122 283,126" />
          <line x1="60" y1="20" x2="130" y2="20" />
          <polyline points="123,16 130,20 123,24" />
        </g>
        <g fontSize="11" fontFamily={MONO} fill="var(--ink-primary)">
          <text x="245" y="138" textAnchor="middle">v_d·Δt</text>
          <text x="95" y="14" textAnchor="middle" fill="var(--ink-muted)">drift (e⁻)</text>
          <text x="296" y="26" fill="var(--accent-warn)">cross-section A</text>
          <text x="352" y="20" fill="var(--ink-muted)">I →</text>
        </g>
      </svg>
    ),
  },

  source: {
    caption: 'Fig — Practical source: terminal voltage V = E − I·r falls linearly with load current',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Practical source model and V-I line">
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <line x1="30" y1="40" x2="60" y2="40" />
          <polyline points="60,40 65,32 75,48 85,32 95,48 105,32 110,40" />
          <line x1="110" y1="40" x2="140" y2="40" />
          <line x1="140" y1="40" x2="140" y2="62" />
          <line x1="140" y1="118" x2="140" y2="130" />
          <line x1="30" y1="130" x2="140" y2="130" />
          <line x1="30" y1="40" x2="30" y2="72" />
          <line x1="30" y1="104" x2="30" y2="130" />
          <line x1="20" y1="72" x2="40" y2="72" />
          <line x1="25" y1="82" x2="35" y2="82" strokeWidth="3" />
          <rect x="130" y="62" width="20" height="56" />
        </g>
        <g fontSize="11" fontFamily={MONO} fill="var(--ink-primary)">
          <text x="85" y="28" textAnchor="middle" fill="var(--accent-primary)">r</text>
          <text x="6" y="80" fill="var(--accent-primary)">E</text>
          <text x="156" y="94" fill="var(--accent-primary)">R_L</text>
          <text x="78" y="120" fill="var(--ink-muted)">I →</text>
        </g>
        <g stroke="var(--ink-muted)" strokeWidth="1.3">
          <line x1="215" y1="140" x2="400" y2="140" />
          <line x1="215" y1="140" x2="215" y2="20" />
        </g>
        <line x1="215" y1="35" x2="385" y2="135" stroke="var(--accent-primary)" strokeWidth="2.4" />
        <g fontSize="10.5" fontFamily={MONO} fill="var(--ink-muted)">
          <text x="222" y="30">V = E (open circuit)</text>
          <text x="300" y="152">I = E/r (short)</text>
          <text x="305" y="80" fill="var(--accent-primary)">slope = −r</text>
          <text x="205" y="26" textAnchor="end">V</text>
          <text x="398" y="132">I</text>
        </g>
      </svg>
    ),
  },

  vi: {
    caption: 'Fig — V–I characteristics: ohmic resistor (straight line, slope 1/R), diode (non-linear, unilateral), thermistor (curved)',
    render: () => (
      <svg viewBox="0 0 420 180" className="w-full max-w-[420px] h-auto" role="img" aria-label="V-I curves">
        <g stroke="var(--ink-muted)" strokeWidth="1.3">
          <line x1="30" y1="95" x2="395" y2="95" />
          <line x1="210" y1="170" x2="210" y2="10" />
        </g>
        <line x1="90" y1="150" x2="330" y2="40" stroke="var(--accent-primary)" strokeWidth="2.4" />
        <path d="M 60 93 L 220 93 C 270 92, 300 80, 318 20" fill="none" stroke="var(--accent-warn)" strokeWidth="2.4" />
        <path d="M 150 120 C 190 112, 215 100, 245 78 C 270 62, 300 54, 340 52" fill="none" stroke="var(--ink-primary)" strokeWidth="1.6" strokeDasharray="5 3" />
        <g fontSize="11" fontFamily={MONO}>
          <text x="95" y="165" fill="var(--accent-primary)">resistor (ohmic)</text>
          <text x="262" y="22" fill="var(--accent-warn)">diode (≈0.7 V knee)</text>
          <text x="318" y="68" fill="var(--ink-primary)">non-ohmic</text>
          <text x="388" y="88" fill="var(--ink-muted)">V</text>
          <text x="216" y="16" fill="var(--ink-muted)">I</text>
        </g>
      </svg>
    ),
  },

  mpt: {
    caption: 'Fig — Load power vs R_L peaks at R_L = R_s (P_max = E²/4R_s) while efficiency keeps rising; at the peak η = 50%',
    render: () => (
      <svg viewBox="0 0 420 180" className="w-full max-w-[420px] h-auto" role="img" aria-label="Maximum power transfer curve">
        <g stroke="var(--ink-muted)" strokeWidth="1.3">
          <line x1="45" y1="150" x2="395" y2="150" />
          <line x1="45" y1="150" x2="45" y2="15" />
        </g>
        <path d="M 46 148 C 75 90, 105 36, 150 32 C 200 30, 260 70, 390 112" fill="none" stroke="var(--accent-primary)" strokeWidth="2.6" />
        <path d="M 46 148 C 120 120, 160 85, 230 60 C 290 40, 340 30, 392 26" fill="none" stroke="var(--accent-warn)" strokeWidth="1.8" strokeDasharray="5 3" />
        <line x1="150" y1="32" x2="150" y2="150" stroke="var(--ink-muted)" strokeDasharray="4 3" />
        <circle cx="150" cy="32" r="4" fill="var(--accent-primary)" />
        <g fontSize="11" fontFamily={MONO}>
          <text x="150" y="166" textAnchor="middle" fill="var(--ink-primary)">R_L = R_s</text>
          <text x="156" y="26" fill="var(--accent-primary)">P_max = E²/4R_s</text>
          <text x="270" y="86" fill="var(--accent-primary)">P_L</text>
          <text x="300" y="36" fill="var(--accent-warn)">efficiency η</text>
          <text x="388" y="164" fill="var(--ink-muted)">R_L</text>
          <text x="160" y="104" fill="var(--ink-muted)">η = 50%</text>
        </g>
      </svg>
    ),
  },

  bands: {
    caption: 'Fig — Energy bands: conductor (overlap), semiconductor (small gap ≈1.1 eV Si), insulator (wide gap, several eV)',
    render: () => (
      <svg viewBox="0 0 420 190" className="w-full max-w-[420px] h-auto" role="img" aria-label="Energy band diagrams">
        {[
          { x: 20, name: 'Conductor', gap: 0, cb: 30, vb: 82 },
          { x: 150, name: 'Semiconductor', gap: 28, cb: 24, vb: 80 },
          { x: 280, name: 'Insulator', gap: 64, cb: 16, vb: 98 },
        ].map((b) => (
          <g key={b.name}>
            <rect x={b.x} y={b.cb - (b.gap === 0 ? 8 : 0) + 8} width="110" height={b.gap === 0 ? 74 : 42} fill="var(--accent-primary)" opacity="0.28" stroke="var(--accent-primary)" />
            <rect x={b.x} y={b.gap === 0 ? 70 : b.cb + 50 + b.gap} width="110" height="42" fill="var(--ink-muted)" opacity="0.28" stroke="var(--ink-muted)" />
            <text x={b.x + 55} y="150" textAnchor="middle" fontSize="11" fontFamily={MONO} fill="var(--ink-primary)">{b.name}</text>
            {b.gap > 0 && (
              <text x={b.x + 55} y={b.cb + 50 + b.gap / 2 + 3} textAnchor="middle" fontSize="10" fontFamily={MONO} fill="var(--accent-warn)">
                gap
              </text>
            )}
          </g>
        ))}
        <g fontSize="10" fontFamily={MONO} fill="var(--ink-muted)">
          <text x="20" y="176">green = conduction band · grey = valence band</text>
        </g>
      </svg>
    ),
  },

  series_parallel: {
    caption: 'Fig — Series chain shares one current (voltage divides); parallel branches share one voltage (current divides)',
    render: () => (
      <svg viewBox="0 0 420 160" className="w-full max-w-[420px] h-auto" role="img" aria-label="Series and parallel resistors">
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <polyline points="15,50 30,50 34,42 42,58 50,42 58,58 66,42 70,50 90,50 94,42 102,58 110,42 118,58 126,42 130,50 150,50" />
          <line x1="150" y1="50" x2="150" y2="110" />
          <line x1="15" y1="50" x2="15" y2="110" />
          <line x1="15" y1="110" x2="150" y2="110" />
          <line x1="230" y1="30" x2="400" y2="30" />
          <line x1="230" y1="130" x2="400" y2="130" />
          <line x1="260" y1="30" x2="260" y2="52" /><polyline points="260,52 252,58 268,66 252,74 268,82 260,88" /><line x1="260" y1="88" x2="260" y2="130" />
          <line x1="330" y1="30" x2="330" y2="52" /><polyline points="330,52 322,58 338,66 322,74 338,82 330,88" /><line x1="330" y1="88" x2="330" y2="130" />
          <line x1="390" y1="30" x2="390" y2="130" />
          <line x1="230" y1="30" x2="230" y2="130" />
        </g>
        <g fontSize="11" fontFamily={MONO} fill="var(--accent-primary)">
          <text x="46" y="36">R₁</text><text x="106" y="36">R₂</text>
          <text x="272" y="74">R₁</text><text x="342" y="74">R₂</text>
        </g>
        <g fontSize="10.5" fontFamily={MONO} fill="var(--ink-muted)">
          <text x="82" y="136" textAnchor="middle">Series: R = R₁+R₂</text>
          <text x="82" y="150" textAnchor="middle">V_k = V·R_k/R</text>
          <text x="310" y="150" textAnchor="middle">Parallel: 1/R = 1/R₁+1/R₂ · I₁ = I·R₂/(R₁+R₂)</text>
        </g>
      </svg>
    ),
  },

  kirchhoff: {
    caption: 'Fig — KCL at a node (I₁ + I₂ = I₃ + I₄) and KVL round a loop (E = V₁ + V₂)',
    render: () => (
      <svg viewBox="0 0 420 160" className="w-full max-w-[420px] h-auto" role="img" aria-label="KCL and KVL">
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <line x1="30" y1="50" x2="100" y2="80" /><line x1="30" y1="110" x2="100" y2="80" />
          <line x1="100" y1="80" x2="170" y2="45" /><line x1="100" y1="80" x2="170" y2="115" />
        </g>
        <circle cx="100" cy="80" r="4.5" fill="var(--accent-primary)" />
        <g fontSize="11" fontFamily={MONO} fill="var(--accent-primary)">
          <text x="30" y="42">I₁ →</text><text x="30" y="128">I₂ →</text>
          <text x="140" y="40">→ I₃</text><text x="140" y="130">→ I₄</text>
          <text x="52" y="152" fill="var(--ink-muted)">ΣI_in = ΣI_out</text>
        </g>
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <rect x="250" y="35" width="140" height="85" rx="2" />
        </g>
        <rect x="236" y="62" width="28" height="30" fill="var(--bg-subtle)" stroke="none" />
        <g stroke="var(--ink-primary)" strokeWidth="1.8"><line x1="240" y1="68" x2="260" y2="68" /><line x1="245" y1="80" x2="255" y2="80" strokeWidth="3.5" /></g>
        <rect x="300" y="28" width="40" height="14" fill="var(--bg-subtle)" stroke="var(--ink-primary)" strokeWidth="1.8" />
        <rect x="383" y="62" width="14" height="40" fill="var(--bg-subtle)" stroke="var(--ink-primary)" strokeWidth="1.8" />
        <path d="M 275 100 A 24 24 0 1 1 300 105" fill="none" stroke="var(--accent-warn)" strokeWidth="1.6" />
        <g fontSize="11" fontFamily={MONO} fill="var(--accent-primary)">
          <text x="214" y="76">E</text><text x="312" y="24">V₁</text><text x="400" y="84">V₂</text>
          <text x="290" y="150" fill="var(--ink-muted)" textAnchor="middle">ΣV = 0 round loop</text>
        </g>
      </svg>
    ),
  },

  // Star (Y) <-> Delta transformation (used by 1.1 and by key 'star_delta')
  star_delta: {
    caption: 'Fig — Star (Y) and Delta (Δ) equivalent networks; balanced case R_Δ = 3·R_Y',
    render: () => DIAGRAMS['1.1'].render(),
  },

  // 1.1 Star (Y) <-> Delta transformation
  '1.1': {
    caption: 'Fig 1.1 — Star (Y) and Delta (Δ) Equivalent Resistor Networks',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="Star and Delta networks">
        {/* Star (Y) */}
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <line x1="95" y1="88" x2="95" y2="28" />
          <line x1="95" y1="88" x2="40" y2="132" />
          <line x1="95" y1="88" x2="150" y2="132" />
          <circle cx="95" cy="88" r="3" fill="var(--accent-primary)" stroke="none" />
          <circle cx="95" cy="28" r="3.5" fill="var(--bg-surface)" />
          <circle cx="40" cy="132" r="3.5" fill="var(--bg-surface)" />
          <circle cx="150" cy="132" r="3.5" fill="var(--bg-surface)" />
        </g>
        <g fill="var(--ink-primary)" fontSize="11" fontFamily="JetBrains Mono, monospace">
          <text x="95" y="18" textAnchor="middle">1</text>
          <text x="27" y="138" textAnchor="middle">2</text>
          <text x="163" y="138" textAnchor="middle">3</text>
          <text x="104" y="60" fill="var(--accent-primary)">R₁</text>
          <text x="53" y="106" fill="var(--accent-primary)">R₂</text>
          <text x="126" y="106" fill="var(--accent-primary)">R₃</text>
          <text x="95" y="156" textAnchor="middle" fill="var(--ink-muted)" fontSize="10.5">Star (Y)</text>
        </g>

        {/* Double arrow */}
        <g stroke="var(--ink-muted)" strokeWidth="1.5" fill="none">
          <line x1="184" y1="82" x2="236" y2="82" />
          <polyline points="191,77 184,82 191,87" />
          <polyline points="229,77 236,82 229,87" />
        </g>
        <text x="210" y="72" textAnchor="middle" fill="var(--ink-muted)" fontSize="10" fontFamily="JetBrains Mono, monospace">
          RΔ = 3·RY
        </text>

        {/* Delta */}
        <g stroke="var(--ink-primary)" strokeWidth="1.8" fill="none">
          <polygon points="325,28 265,132 385,132" />
          <circle cx="325" cy="28" r="3.5" fill="var(--bg-surface)" />
          <circle cx="265" cy="132" r="3.5" fill="var(--bg-surface)" />
          <circle cx="385" cy="132" r="3.5" fill="var(--bg-surface)" />
        </g>
        <g fill="var(--ink-primary)" fontSize="11" fontFamily="JetBrains Mono, monospace">
          <text x="325" y="18" textAnchor="middle">1</text>
          <text x="252" y="138" textAnchor="middle">2</text>
          <text x="398" y="138" textAnchor="middle">3</text>
          <text x="276" y="78" fill="var(--accent-primary)">R₁₂</text>
          <text x="360" y="78" fill="var(--accent-primary)">R₃₁</text>
          <text x="325" y="124" textAnchor="middle" fill="var(--accent-primary)">R₂₃</text>
          <text x="325" y="156" textAnchor="middle" fill="var(--ink-muted)" fontSize="10.5">Delta (Δ)</text>
        </g>
      </svg>
    ),
  },

  // 1.2 Series RLC Resonance Curve
  '1.2': {
    caption: 'Fig 1.2 — Series RLC Resonance Curve: Peak Current at f₀ and −3 dB Bandwidth (BW = f₂ − f₁)',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="Series RLC resonance curve">
        {/* Axes */}
        <g stroke="var(--ink-muted)" strokeWidth="1.3">
          <line x1="48" y1="142" x2="395" y2="142" />
          <line x1="48" y1="142" x2="48" y2="18" />
        </g>
        {/* Curve */}
        <path
          d="M 55 138 C 125 136, 158 118, 182 70 C 198 35, 208 26, 218 26 C 228 26, 238 35, 254 70 C 278 118, 312 136, 385 138"
          fill="none"
          stroke="var(--accent-primary)"
          strokeWidth="2.4"
        />
        {/* 0.707 Imax line & vertical guides */}
        <g stroke="var(--ink-muted)" strokeWidth="1" strokeDasharray="4 3">
          <line x1="48" y1="62" x2="275" y2="62" />
          <line x1="186" y1="62" x2="186" y2="142" />
          <line x1="250" y1="62" x2="250" y2="142" />
          <line x1="218" y1="26" x2="218" y2="142" />
        </g>
        {/* BW bracket */}
        <line x1="186" y1="88" x2="250" y2="88" stroke="var(--accent-warn)" strokeWidth="1.6" />
        <circle cx="186" cy="62" r="3.2" fill="var(--accent-warn)" />
        <circle cx="250" cy="62" r="3.2" fill="var(--accent-warn)" />
        <circle cx="218" cy="26" r="3.5" fill="var(--accent-primary)" />

        <g fill="var(--ink-primary)" fontSize="10.5" fontFamily="JetBrains Mono, monospace">
          <text x="16" y="28">I_max</text>
          <text x="8" y="65" fill="var(--ink-muted)">0.707I</text>
          <text x="186" y="158" textAnchor="middle">f₁</text>
          <text x="218" y="158" textAnchor="middle" fill="var(--accent-primary)" fontWeight="600">f₀</text>
          <text x="250" y="158" textAnchor="middle">f₂</text>
          <text x="385" y="158" textAnchor="end" fill="var(--ink-muted)">f →</text>
          <text x="218" y="83" textAnchor="middle" fill="var(--accent-warn)" fontSize="10">BW</text>
          <text x="115" y="114" textAnchor="middle" fill="var(--ink-muted)" fontSize="9.5">Xc &gt; XL (Cap)</text>
          <text x="325" y="114" textAnchor="middle" fill="var(--ink-muted)" fontSize="9.5">XL &gt; Xc (Ind)</text>
        </g>
      </svg>
    ),
  },

  // 1.4 PN Junction Diode I-V Characteristics
  '1.4': {
    caption: 'Fig 1.4 — Silicon PN Junction Diode I–V Characteristic (Knee ~0.7 V, Reverse Breakdown)',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="PN junction diode I-V curve">
        {/* Axes */}
        <g stroke="var(--ink-muted)" strokeWidth="1.3">
          <line x1="30" y1="95" x2="390" y2="95" />
          <line x1="210" y1="16" x2="210" y2="162" />
        </g>
        {/* Forward & Reverse curve */}
        <path
          d="M 210 95 L 268 94 C 288 93, 300 84, 308 60 L 320 22"
          fill="none"
          stroke="var(--accent-primary)"
          strokeWidth="2.4"
        />
        <path
          d="M 210 95 L 112 99 C 98 100, 92 108, 88 126 L 84 156"
          fill="none"
          stroke="var(--accent-warn)"
          strokeWidth="2.2"
        />
        <line x1="286" y1="95" x2="286" y2="88" stroke="var(--ink-muted)" strokeWidth="1.2" />
        <line x1="94" y1="95" x2="94" y2="103" stroke="var(--ink-muted)" strokeWidth="1.2" />

        <g fontSize="10.5" fontFamily="JetBrains Mono, monospace">
          <text x="220" y="26" fill="var(--ink-primary)">+I_F (mA)</text>
          <text x="220" y="158" fill="var(--ink-muted)">−I_R (µA)</text>
          <text x="378" y="88" textAnchor="end" fill="var(--ink-primary)">+V_F</text>
          <text x="36" y="88" fill="var(--ink-muted)">−V_R</text>
          <text x="286" y="112" textAnchor="middle" fill="var(--accent-primary)">0.7 V</text>
          <text x="94" y="84" textAnchor="middle" fill="var(--accent-warn)">V_BR</text>
          <text x="342" y="42" fill="var(--accent-primary)" fontSize="9.5">Forward</text>
          <text x="48" y="138" fill="var(--accent-warn)" fontSize="9.5">Breakdown</text>
        </g>
      </svg>
    ),
  },

  // 1.6 Inverting vs Non-Inverting Op-Amp
  '1.6': {
    caption: 'Fig 1.6 — Inverting (Av = −Rf/Rin) and Non-Inverting (Av = 1 + Rf/Rin) Op-Amp Topologies',
    render: () => (
      <svg viewBox="0 0 460 155" className="w-full max-w-[460px] h-auto" role="img" aria-label="Inverting and non-inverting op-amp">
        {/* Inverting Op-Amp (Left) */}
        <g stroke="var(--ink-primary)" strokeWidth="1.6" fill="none">
          {/* Triangle */}
          <polygon points="118,55 118,115 170,85" />
          {/* Rin */}
          <line x1="30" y1="70" x2="52" y2="70" />
          <rect x="52" y="63" width="34" height="14" rx="2" fill="var(--bg-surface)" />
          <line x1="86" y1="70" x2="118" y2="70" />
          {/* Feedback Rf */}
          <polyline points="100,70 100,30 120,30" />
          <rect x="120" y="23" width="34" height="14" rx="2" fill="var(--bg-surface)" />
          <polyline points="154,30 184,30 184,85 170,85" />
          <line x1="184" y1="85" x2="204" y2="85" />
          {/* + to Ground */}
          <polyline points="118,100 96,100 96,120" />
          <line x1="88" y1="120" x2="104" y2="120" />
          <line x1="91" y1="124" x2="101" y2="124" />
        </g>
        <g fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="124" y="74">−</text>
          <text x="124" y="104">+</text>
          <text x="20" y="74" textAnchor="end">Vin</text>
          <text x="69" y="58" textAnchor="middle" fill="var(--accent-primary)">Rin</text>
          <text x="137" y="18" textAnchor="middle" fill="var(--accent-primary)">Rf</text>
          <text x="208" y="89">Vo</text>
          <text x="115" y="145" textAnchor="middle" fill="var(--ink-muted)">Inverting</text>
        </g>

        {/* Non-Inverting Op-Amp (Right) */}
        <g stroke="var(--ink-primary)" strokeWidth="1.6" fill="none">
          <polygon points="340,55 340,115 392,85" />
          {/* + input */}
          <line x1="270" y1="100" x2="340" y2="100" />
          {/* - feedback */}
          <polyline points="340,70 318,70 318,30 342,30" />
          <rect x="342" y="23" width="34" height="14" rx="2" fill="var(--bg-surface)" />
          <polyline points="376,30 406,30 406,85 392,85" />
          <line x1="406" y1="85" x2="426" y2="85" />
          {/* Rin to ground */}
          <line x1="318" y1="70" x2="298" y2="70" />
          <rect x="272" y="63" width="26" height="14" rx="2" fill="var(--bg-surface)" />
          <polyline points="272,70 258,70 258,120" />
          <line x1="250" y1="120" x2="266" y2="120" />
          <line x1="253" y1="124" x2="263" y2="124" />
        </g>
        <g fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="346" y="74">−</text>
          <text x="346" y="104">+</text>
          <text x="266" y="104" textAnchor="end">Vin</text>
          <text x="285" y="58" textAnchor="middle" fill="var(--accent-primary)">Rin</text>
          <text x="359" y="18" textAnchor="middle" fill="var(--accent-primary)">Rf</text>
          <text x="430" y="89">Vo</text>
          <text x="348" y="145" textAnchor="middle" fill="var(--ink-muted)">Non-Inverting</text>
        </g>
      </svg>
    ),
  },

  // 2.2 Full Adder Block Diagram (2 Half Adders + OR Gate)
  '2.2': {
    caption: 'Fig 2.2 — Full Adder Constructed from Two Half Adders + One OR Gate',
    render: () => (
      <svg viewBox="0 0 440 140" className="w-full max-w-[440px] h-auto" role="img" aria-label="Full adder block diagram">
        <g stroke="var(--ink-primary)" strokeWidth="1.6" fill="none">
          {/* HA1 */}
          <rect x="75" y="25" width="84" height="58" rx="6" fill="var(--bg-surface)" />
          {/* HA2 */}
          <rect x="200" y="42" width="84" height="58" rx="6" fill="var(--bg-surface)" />
          {/* OR */}
          <rect x="325" y="74" width="54" height="40" rx="12" fill="var(--bg-surface)" />
          {/* Wires */}
          <line x1="32" y1="42" x2="75" y2="42" />
          <line x1="32" y1="68" x2="75" y2="68" />
          {/* HA1 Sum -> HA2 A */}
          <polyline points="159,44 180,44 180,58 200,58" />
          {/* Cin -> HA2 B */}
          <polyline points="32,102 180,102 180,84 200,84" />
          {/* HA2 Sum -> Out */}
          <line x1="284" y1="58" x2="405" y2="58" stroke="var(--accent-primary)" />
          {/* HA1 Carry -> OR */}
          <polyline points="159,72 172,72 172,118 308,118 308,104 325,104" />
          {/* HA2 Carry -> OR */}
          <line x1="284" y1="86" x2="325" y2="86" />
          {/* OR -> Cout */}
          <line x1="379" y1="94" x2="405" y2="94" stroke="var(--accent-primary)" />
        </g>
        <g fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="24" y="46" textAnchor="end">A</text>
          <text x="24" y="72" textAnchor="end">B</text>
          <text x="24" y="106" textAnchor="end">Cin</text>
          <text x="117" y="58" textAnchor="middle" fontWeight="600">HA 1</text>
          <text x="242" y="75" textAnchor="middle" fontWeight="600">HA 2</text>
          <text x="352" y="98" textAnchor="middle" fontWeight="600">OR</text>
          <text x="410" y="62" fill="var(--accent-primary)">Sum</text>
          <text x="410" y="98" fill="var(--accent-primary)">Cout</text>
        </g>
      </svg>
    ),
  },

  // 2.3 Synchronous vs Ripple Counter Clocking
  '2.3': {
    caption: 'Fig 2.3 — Asynchronous (Ripple) vs Synchronous Counter Clock Distribution',
    render: () => (
      <svg viewBox="0 0 440 135" className="w-full max-w-[440px] h-auto" role="img" aria-label="Ripple vs synchronous counter">
        {/* Ripple top row */}
        <g stroke="var(--ink-primary)" strokeWidth="1.5" fill="none">
          <rect x="90" y="18" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <rect x="192" y="18" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <rect x="294" y="18" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <line x1="48" y1="35" x2="90" y2="35" stroke="var(--accent-warn)" />
          <line x1="142" y1="35" x2="192" y2="35" stroke="var(--accent-warn)" />
          <line x1="244" y1="35" x2="294" y2="35" stroke="var(--accent-warn)" />
        </g>
        <g fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="42" y="38" textAnchor="end" fill="var(--accent-warn)">CLK</text>
          <text x="116" y="39" textAnchor="middle">FF0</text>
          <text x="218" y="39" textAnchor="middle">FF1</text>
          <text x="320" y="39" textAnchor="middle">FF2</text>
          <text x="358" y="39" fill="var(--ink-muted)">Ripple (n·tpd)</text>
        </g>

        {/* Synchronous bottom row */}
        <g stroke="var(--ink-primary)" strokeWidth="1.5" fill="none">
          <rect x="90" y="76" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <rect x="192" y="76" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <rect x="294" y="76" width="52" height="34" rx="4" fill="var(--bg-surface)" />
          <polyline points="48,122 320,122" stroke="var(--accent-primary)" />
          <line x1="116" y1="122" x2="116" y2="110" stroke="var(--accent-primary)" />
          <line x1="218" y1="122" x2="218" y2="110" stroke="var(--accent-primary)" />
          <line x1="320" y1="122" x2="320" y2="110" stroke="var(--accent-primary)" />
        </g>
        <g fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="42" y="125" textAnchor="end" fill="var(--accent-primary)">CLK</text>
          <text x="116" y="97" textAnchor="middle">FF0</text>
          <text x="218" y="97" textAnchor="middle">FF1</text>
          <text x="320" y="97" textAnchor="middle">FF2</text>
          <text x="358" y="97" fill="var(--ink-muted)">Sync (1·tpd)</text>
        </g>
      </svg>
    ),
  },

  // 4.1 5-Stage Instruction Pipeline
  '4.1': {
    caption: 'Fig 4.1 — 5-Stage Instruction Pipeline (IF → ID → EX → MEM → WB): 1 Instruction/Cycle in Steady State',
    render: () => (
      <svg viewBox="0 0 460 130" className="w-full max-w-[460px] h-auto" role="img" aria-label="5-stage CPU pipeline">
        {['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7'].map((c, idx) => (
          <text
            key={c}
            x={82 + idx * 52}
            y="18"
            textAnchor="middle"
            fontSize="10"
            fontFamily="JetBrains Mono, monospace"
            fill="var(--ink-muted)"
          >
            {c}
          </text>
        ))}
        {[
          { label: 'I1', offset: 0 },
          { label: 'I2', offset: 1 },
          { label: 'I3', offset: 2 },
        ].map((inst, row) => (
          <g key={inst.label}>
            <text
              x="28"
              y={46 + row * 32}
              fontSize="10.5"
              fontFamily="JetBrains Mono, monospace"
              fill="var(--ink-primary)"
              fontWeight="600"
            >
              {inst.label}
            </text>
            {['IF', 'ID', 'EX', 'MEM', 'WB'].map((stage, s) => {
              const x = 58 + (inst.offset + s) * 52;
              const y = 28 + row * 32;
              const highlight = inst.offset + s === 4;
              return (
                <g key={stage}>
                  <rect
                    x={x}
                    y={y}
                    width="46"
                    height="24"
                    rx="4"
                    fill={highlight ? 'var(--accent-primary)' : 'var(--bg-surface)'}
                    fillOpacity={highlight ? 0.2 : 1}
                    stroke={highlight ? 'var(--accent-primary)' : 'var(--border-hairline)'}
                    strokeWidth="1.4"
                  />
                  <text
                    x={x + 23}
                    y={y + 16}
                    textAnchor="middle"
                    fontSize="10"
                    fontFamily="JetBrains Mono, monospace"
                    fill={highlight ? 'var(--accent-primary)' : 'var(--ink-primary)'}
                  >
                    {stage}
                  </text>
                </g>
              );
            })}
          </g>
        ))}
      </svg>
    ),
  },

  // 4.5 Closed-Loop Feedback Control System
  '4.5': {
    caption: 'Fig 4.5 — Negative Feedback Closed-Loop Control System: T(s) = G(s) / [1 + G(s)H(s)]',
    render: () => (
      <svg viewBox="0 0 440 135" className="w-full max-w-[440px] h-auto" role="img" aria-label="Closed-loop control system">
        <g stroke="var(--ink-primary)" strokeWidth="1.6" fill="none">
          {/* Input -> Summing junction */}
          <line x1="38" y1="45" x2="94" y2="45" />
          <circle cx="106" cy="45" r="12" fill="var(--bg-surface)" />
          {/* Summing -> G(s) */}
          <line x1="118" y1="45" x2="180" y2="45" />
          <rect x="180" y="26" width="96" height="38" rx="6" fill="var(--bg-surface)" stroke="var(--accent-primary)" />
          {/* G(s) -> Output */}
          <line x1="276" y1="45" x2="392" y2="45" />
          {/* Feedback tap */}
          <circle cx="342" cy="45" r="3" fill="var(--ink-primary)" stroke="none" />
          <polyline points="342,45 342,102 276,102" />
          <rect x="180" y="84" width="96" height="36" rx="6" fill="var(--bg-surface)" />
          <polyline points="180,102 106,102 106,57" />
        </g>
        <g fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
          <text x="34" y="49" textAnchor="end">R(s)</text>
          <text x="106" y="49" textAnchor="middle">Σ</text>
          <text x="90" y="38" fontSize="10">+</text>
          <text x="96" y="72" fontSize="11" fill="var(--accent-warn)">−</text>
          <text x="148" y="38" textAnchor="middle" fill="var(--ink-muted)" fontSize="10">E(s)</text>
          <text x="228" y="49" textAnchor="middle" fill="var(--accent-primary)" fontWeight="600">G(s)</text>
          <text x="228" y="106" textAnchor="middle">H(s)</text>
          <text x="398" y="49">C(s)</text>
        </g>
      </svg>
    ),
  },

  // 5.1 OSI 7-Layer vs TCP/IP 4-Layer Stack
  '5.1': {
    caption: 'Fig 5.1 — OSI 7-Layer Reference Model Mapped to TCP/IP 4-Layer Architecture',
    render: () => {
      const osi = [
        '7. Application',
        '6. Presentation',
        '5. Session',
        '4. Transport',
        '3. Network',
        '2. Data Link',
        '1. Physical',
      ];
      return (
        <svg viewBox="0 0 430 198" className="w-full max-w-[430px] h-auto" role="img" aria-label="OSI vs TCP/IP layers">
          <text x="105" y="14" textAnchor="middle" fontSize="10.5" fontWeight="600" fontFamily="JetBrains Mono, monospace" fill="var(--ink-muted)">
            OSI (7 Layers)
          </text>
          <text x="320" y="14" textAnchor="middle" fontSize="10.5" fontWeight="600" fontFamily="JetBrains Mono, monospace" fill="var(--ink-muted)">
            TCP/IP (4 Layers)
          </text>
          {osi.map((label, i) => (
            <g key={label}>
              <rect
                x="26"
                y={22 + i * 24}
                width="160"
                height="20"
                rx="3"
                fill="var(--bg-surface)"
                stroke="var(--border-hairline)"
              />
              <text x="106" y={36 + i * 24} textAnchor="middle" fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
                {label}
              </text>
            </g>
          ))}
          {/* TCP/IP merged blocks */}
          <rect x="242" y="22" width="160" height="68" rx="4" fill="var(--accent-primary)" fillOpacity="0.14" stroke="var(--accent-primary)" />
          <text x="322" y="60" textAnchor="middle" fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--accent-primary)" fontWeight="600">Application</text>

          <rect x="242" y="94" width="160" height="20" rx="3" fill="var(--bg-surface)" stroke="var(--border-hairline)" />
          <text x="322" y="108" textAnchor="middle" fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">Transport (TCP/UDP)</text>

          <rect x="242" y="118" width="160" height="20" rx="3" fill="var(--bg-surface)" stroke="var(--border-hairline)" />
          <text x="322" y="132" textAnchor="middle" fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">Internet (IP)</text>

          <rect x="242" y="142" width="160" height="44" rx="4" fill="var(--bg-surface)" stroke="var(--border-hairline)" />
          <text x="322" y="168" textAnchor="middle" fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">Network Access</text>
        </svg>
      );
    },
  },

  // 6.3 Superheterodyne Receiver Block Diagram
  '6.3': {
    caption: 'Fig 6.3 — Superheterodyne Receiver: Incoming f_s Mixed with f_LO to Fixed Intermediate Frequency (IF = 455 kHz AM / 10.7 MHz FM)',
    render: () => {
      const blocks = [
        { x: 16, w: 66, label: 'RF Amp' },
        { x: 102, w: 64, label: 'Mixer' },
        { x: 186, w: 72, label: 'IF Amp' },
        { x: 278, w: 74, label: 'Detector' },
        { x: 372, w: 68, label: 'AF Amp' },
      ];
      return (
        <svg viewBox="0 0 456 125" className="w-full max-w-[456px] h-auto" role="img" aria-label="Superheterodyne receiver">
          {blocks.map((b, i) => (
            <g key={b.label}>
              <rect
                x={b.x}
                y="20"
                width={b.w}
                height="36"
                rx="5"
                fill="var(--bg-surface)"
                stroke={b.label === 'Mixer' || b.label === 'IF Amp' ? 'var(--accent-primary)' : 'var(--border-hairline)'}
                strokeWidth="1.5"
              />
              <text
                x={b.x + b.w / 2}
                y="42"
                textAnchor="middle"
                fontSize="10"
                fontFamily="JetBrains Mono, monospace"
                fill="var(--ink-primary)"
              >
                {b.label}
              </text>
              {i < blocks.length - 1 && (
                <line
                  x1={b.x + b.w}
                  y1="38"
                  x2={blocks[i + 1].x}
                  y2="38"
                  stroke="var(--ink-muted)"
                  strokeWidth="1.5"
                />
              )}
            </g>
          ))}
          {/* Local Oscillator feeding Mixer */}
          <rect x="94" y="80" width="80" height="30" rx="5" fill="var(--bg-surface)" stroke="var(--accent-primary)" strokeWidth="1.5" />
          <text x="134" y="99" textAnchor="middle" fontSize="10" fontFamily="JetBrains Mono, monospace" fill="var(--accent-primary)">
            Local Osc
          </text>
          <line x1="134" y1="80" x2="134" y2="56" stroke="var(--accent-primary)" strokeWidth="1.5" />
          <text x="222" y="72" textAnchor="middle" fontSize="9.5" fontFamily="JetBrains Mono, monospace" fill="var(--ink-muted)">
            f_IF = |f_LO − f_s|
          </text>
        </svg>
      );
    },
  },

  // 6.4 PCM Transmitter Chain
  '6.4': {
    caption: 'Fig 6.4 — Pulse Code Modulation (PCM): Band-Limiting → Sampling (fs ≥ 2fm) → Quantizing → Encoding',
    render: () => {
      const stages = [
        { x: 18, w: 84, t1: 'Anti-Alias', t2: 'LPF' },
        { x: 124, w: 84, t1: 'Sampler', t2: 'fs ≥ 2fm' },
        { x: 230, w: 88, t1: 'Quantizer', t2: 'L = 2^n' },
        { x: 340, w: 88, t1: 'Encoder', t2: 'n-bit PCM' },
      ];
      return (
        <svg viewBox="0 0 446 84" className="w-full max-w-[446px] h-auto" role="img" aria-label="PCM system stages">
          {stages.map((s, i) => (
            <g key={s.t1}>
              <rect
                x={s.x}
                y="16"
                width={s.w}
                height="48"
                rx="6"
                fill="var(--bg-surface)"
                stroke={i === 1 || i === 2 ? 'var(--accent-primary)' : 'var(--border-hairline)'}
                strokeWidth="1.5"
              />
              <text x={s.x + s.w / 2} y="36" textAnchor="middle" fontSize="10.5" fontWeight="600" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)">
                {s.t1}
              </text>
              <text x={s.x + s.w / 2} y="53" textAnchor="middle" fontSize="9.5" fontFamily="JetBrains Mono, monospace" fill="var(--accent-primary)">
                {s.t2}
              </text>
              {i < stages.length - 1 && (
                <line x1={s.x + s.w} y1="40" x2={stages[i + 1].x} y2="40" stroke="var(--ink-muted)" strokeWidth="1.6" />
              )}
            </g>
          ))}
        </svg>
      );
    },
  },

  // 6.6 Z-Plane Unit Circle Stability
  '6.6': {
    caption: 'Fig 6.6 — Z-Plane Stability: Causal Discrete LTI System is BIBO Stable iff All Poles Lie Strictly Inside |z| = 1',
    render: () => (
      <svg viewBox="0 0 360 165" className="w-full max-w-[360px] h-auto" role="img" aria-label="Z-plane unit circle">
        {/* Axes */}
        <line x1="70" y1="84" x2="290" y2="84" stroke="var(--ink-muted)" strokeWidth="1.2" />
        <line x1="180" y1="12" x2="180" y2="156" stroke="var(--ink-muted)" strokeWidth="1.2" />
        {/* Unit Circle */}
        <circle
          cx="180"
          cy="84"
          r="54"
          fill="var(--accent-primary)"
          fillOpacity="0.1"
          stroke="var(--accent-primary)"
          strokeWidth="1.8"
          strokeDasharray="4 3"
        />
        {/* Stable poles (x) inside */}
        <g stroke="var(--accent-signal)" strokeWidth="2">
          <line x1="152" y1="58" x2="160" y2="66" />
          <line x1="160" y1="58" x2="152" y2="66" />
          <line x1="152" y1="102" x2="160" y2="110" />
          <line x1="160" y1="102" x2="152" y2="110" />
        </g>
        {/* Unstable pole outside */}
        <g stroke="var(--accent-warn)" strokeWidth="2">
          <line x1="252" y1="48" x2="260" y2="56" />
          <line x1="260" y1="48" x2="252" y2="56" />
        </g>
        <g fontSize="10" fontFamily="JetBrains Mono, monospace">
          <text x="294" y="88" fill="var(--ink-muted)">Re(z)</text>
          <text x="186" y="20" fill="var(--ink-muted)">Im(z)</text>
          <text x="239" y="98" fill="var(--accent-primary)">1</text>
          <text x="96" y="64" fill="var(--accent-signal)">Stable (|p|&lt;1)</text>
          <text x="266" y="55" fill="var(--accent-warn)">Unstable</text>
        </g>
      </svg>
    ),
  },

  // 7.1 AVL Single Right Rotation (LL Case)
  '7.1': {
    caption: 'Fig 7.1 — AVL Tree LL Imbalance (BF = +2) Fixed by Single Right Rotation',
    render: () => (
      <svg viewBox="0 0 420 140" className="w-full max-w-[420px] h-auto" role="img" aria-label="AVL right rotation">
        {/* Before */}
        <g stroke="var(--ink-primary)" strokeWidth="1.5" fill="none">
          <line x1="130" y1="30" x2="90" y2="70" />
          <line x1="90" y1="70" x2="50" y2="110" />
          <circle cx="130" cy="30" r="14" fill="var(--bg-surface)" stroke="var(--accent-warn)" />
          <circle cx="90" cy="70" r="14" fill="var(--bg-surface)" />
          <circle cx="50" cy="110" r="14" fill="var(--bg-surface)" />
        </g>
        <g fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)" textAnchor="middle">
          <text x="130" y="34">30</text>
          <text x="90" y="74">20</text>
          <text x="50" y="114">10</text>
          <text x="158" y="28" fill="var(--accent-warn)" fontSize="9.5">BF=+2</text>
        </g>

        {/* Arrow */}
        <g stroke="var(--accent-primary)" strokeWidth="1.6" fill="none">
          <line x1="180" y1="70" x2="236" y2="70" />
          <polyline points="229,65 236,70 229,75" />
        </g>
        <text x="208" y="60" textAnchor="middle" fontSize="9.5" fontFamily="JetBrains Mono, monospace" fill="var(--accent-primary)">
          Right Rot.
        </text>

        {/* After */}
        <g stroke="var(--ink-primary)" strokeWidth="1.5" fill="none">
          <line x1="320" y1="42" x2="275" y2="96" />
          <line x1="320" y1="42" x2="365" y2="96" />
          <circle cx="320" cy="42" r="14" fill="var(--bg-surface)" stroke="var(--accent-primary)" />
          <circle cx="275" cy="96" r="14" fill="var(--bg-surface)" />
          <circle cx="365" cy="96" r="14" fill="var(--bg-surface)" />
        </g>
        <g fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--ink-primary)" textAnchor="middle">
          <text x="320" y="46">20</text>
          <text x="275" y="100">10</text>
          <text x="365" y="100">30</text>
          <text x="352" y="38" fill="var(--accent-signal)" fontSize="9.5">BF=0</text>
        </g>
      </svg>
    ),
  },

  // 9.1 Hexagonal Cellular Frequency Reuse (N = 7 Cluster)
  '9.1': {
    caption: 'Fig 9.1 — Cellular Frequency Reuse (N = 7 Cluster): Co-Channel Reuse Ratio D/R = √(3N)',
    render: () => {
      const hex = (cx: number, cy: number, r = 24) => {
        const pts = Array.from({ length: 6 }, (_, i) => {
          const a = (Math.PI / 3) * i;
          return `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`;
        });
        return pts.join(' ');
      };
      const cells = [
        { cx: 150, cy: 78, lbl: 'A', main: true },
        { cx: 150, cy: 36, lbl: 'B' },
        { cx: 186, cy: 57, lbl: 'C' },
        { cx: 186, cy: 99, lbl: 'D' },
        { cx: 150, cy: 120, lbl: 'E' },
        { cx: 114, cy: 99, lbl: 'F' },
        { cx: 114, cy: 57, lbl: 'G' },
        { cx: 294, cy: 78, lbl: 'A', main: true },
      ];
      return (
        <svg viewBox="0 0 420 156" className="w-full max-w-[420px] h-auto" role="img" aria-label="Cellular cluster N=7">
          {cells.map((c, idx) => (
            <g key={idx}>
              <polygon
                points={hex(c.cx, c.cy)}
                fill={c.main ? 'var(--accent-primary)' : 'var(--bg-surface)'}
                fillOpacity={c.main ? 0.18 : 1}
                stroke={c.main ? 'var(--accent-primary)' : 'var(--border-hairline)'}
                strokeWidth="1.5"
              />
              <text
                x={c.cx}
                y={c.cy + 4}
                textAnchor="middle"
                fontSize="11"
                fontWeight={c.main ? '700' : '500'}
                fontFamily="JetBrains Mono, monospace"
                fill={c.main ? 'var(--accent-primary)' : 'var(--ink-primary)'}
              >
                {c.lbl}
              </text>
            </g>
          ))}
          {/* Distance D line between two A cells */}
          <line x1="150" y1="78" x2="294" y2="78" stroke="var(--accent-warn)" strokeWidth="1.6" strokeDasharray="4 3" />
          <text x="236" y="70" textAnchor="middle" fontSize="10.5" fontFamily="JetBrains Mono, monospace" fill="var(--accent-warn)">
            D (Co-channel)
          </text>
        </svg>
      );
    },
  },
};
