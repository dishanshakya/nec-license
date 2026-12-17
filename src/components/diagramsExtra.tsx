import type { JSX } from 'react';

type D = { caption: string; render: () => JSX.Element };
const MONO = 'JetBrains Mono, monospace';
const ink = 'var(--ink-primary)';
const mut = 'var(--ink-muted)';
const acc = 'var(--accent-primary)';
const warn = 'var(--accent-warn)';

const Axes = ({ x0, y0, x1, y1 }: { x0: number; y0: number; x1: number; y1: number }) => (
  <g stroke={mut} strokeWidth="1.3">
    <line x1={x0} y1={y0} x2={x1} y2={y0} />
    <line x1={x0} y1={y0} x2={x0} y2={y1} />
  </g>
);

const Res = ({ x, y, w = 40, label }: { x: number; y: number; w?: number; label?: string }) => {
  const s = w / 6;
  const pts = [
    [x, y], [x + s * 0.5, y], [x + s, y - 7], [x + s * 2, y + 7], [x + s * 3, y - 7],
    [x + s * 4, y + 7], [x + s * 5, y - 7], [x + s * 5.5, y], [x + w, y],
  ].map((p) => p.join(',')).join(' ');
  return (
    <g>
      <polyline points={pts} stroke={ink} strokeWidth="1.8" fill="none" />
      {label && <text x={x + w / 2} y={y - 12} textAnchor="middle" fontSize="11" fontFamily={MONO} fill={acc}>{label}</text>}
    </g>
  );
};

export const EXTRA_DIAGRAMS: Record<string, D> = {
  kmap: {
    caption: 'Fig — 4-variable Karnaugh map: Gray-code row/column order means neighbours differ by one bit; group 1s in powers of two (1, 2, 4, 8, 16) — wrap-around allowed',
    render: () => (
      <svg viewBox="0 0 420 210" className="w-full max-w-[420px] h-auto" role="img" aria-label="Karnaugh map">
        <g fontSize="11" fontFamily={MONO} fill={mut} textAnchor="middle">
          {['00', '01', '11', '10'].map((c, i) => (<text key={c} x={150 + i * 50} y="30">{c}</text>))}
          {['00', '01', '11', '10'].map((r, i) => (<text key={r} x="95" y={63 + i * 40}>{r}</text>))}
          <text x="95" y="30" fill={acc}>AB \ CD</text>
        </g>
        {Array.from({ length: 16 }).map((_, k) => {
          const r = Math.floor(k / 4), c = k % 4;
          const ones = [[0,0],[0,1],[1,0],[1,1],[2,2],[2,3],[3,2],[3,3]].some(([rr, cc]) => rr === r && cc === c);
          return (
            <g key={k}>
              <rect x={125 + c * 50} y={42 + r * 40} width="50" height="40" fill={ones ? acc : 'none'} fillOpacity="0.15" stroke={mut} />
              <text x={150 + c * 50} y={67 + r * 40} textAnchor="middle" fontSize="13" fontFamily={MONO} fill={ones ? ink : mut}>{ones ? 1 : 0}</text>
            </g>
          );
        })}
        <rect x="127" y="44" width="96" height="76" rx="8" fill="none" stroke={warn} strokeWidth="2" />
        <rect x="227" y="124" width="96" height="76" rx="8" fill="none" stroke="var(--accent-signal)" strokeWidth="2" strokeDasharray="5 3" />
        <text x="345" y="90" fontSize="11" fontFamily={MONO} fill={warn}>quad: A'C'</text>
        <text x="345" y="170" fontSize="11" fontFamily={MONO} fill="var(--accent-signal)">quad: AC</text>
      </svg>
    ),
  },

  bus8085: {
    caption: 'Fig — 8085 bus structure: AD₇–AD₀ is multiplexed; ALE latches the low address byte so A₇–A₀ and D₇–D₀ can be separated',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="8085 multiplexed bus and latch">
        <rect x="20" y="30" width="110" height="100" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <text x="75" y="85" textAnchor="middle" fontSize="13" fontFamily={MONO} fill={ink}>8085</text>
        <rect x="200" y="30" width="70" height="55" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <text x="235" y="52" textAnchor="middle" fontSize="11" fontFamily={MONO} fill={acc}>74LS373</text>
        <text x="235" y="68" textAnchor="middle" fontSize="10" fontFamily={MONO} fill={mut}>latch</text>
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <line x1="130" y1="55" x2="200" y2="55" /><line x1="270" y1="55" x2="395" y2="55" />
          <line x1="130" y1="110" x2="395" y2="110" /><line x1="130" y1="40" x2="395" y2="40" />
          <line x1="165" y1="55" x2="165" y2="110" />
        </g>
        <g fontSize="10.5" fontFamily={MONO} fill={mut}>
          <text x="134" y="50">AD₇–AD₀</text>
          <text x="275" y="50" fill={acc}>A₇–A₀</text>
          <text x="200" y="125" fill={acc}>D₇–D₀ (data)</text>
          <text x="134" y="36">A₁₅–A₈ (high address)</text>
          <text x="230" y="100" fill={warn}>ALE → latch enable</text>
        </g>
      </svg>
    ),
  },

  mux: {
    caption: 'Fig — 4:1 multiplexer: select lines S₁S₀ choose which data input appears at Y; Y = S̄₁S̄₀I₀ + S̄₁S₀I₁ + S₁S̄₀I₂ + S₁S₀I₃',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="4 to 1 multiplexer">
        <polygon points="150,15 270,40 270,110 150,135" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        {[0, 1, 2, 3].map((i) => (
          <g key={i}>
            <line x1="90" y1={32 + i * 28} x2="150" y2={32 + i * 28} stroke={ink} strokeWidth="1.6" />
            <text x="84" y={36 + i * 28} textAnchor="end" fontSize="11" fontFamily={MONO} fill={acc}>I{i}</text>
          </g>
        ))}
        <line x1="270" y1="75" x2="340" y2="75" stroke={ink} strokeWidth="1.8" />
        <text x="348" y="79" fontSize="12" fontFamily={MONO} fill={acc}>Y</text>
        <g stroke={warn} strokeWidth="1.6"><line x1="195" y1="128" x2="195" y2="146" /><line x1="225" y1="124" x2="225" y2="146" /></g>
        <text x="195" y="12" fontSize="0" />
        <text x="190" y="146" textAnchor="end" fontSize="10.5" fontFamily={MONO} fill={warn}>S₁</text>
        <text x="232" y="146" fontSize="10.5" fontFamily={MONO} fill={warn}>S₀</text>
        <text x="210" y="80" textAnchor="middle" fontSize="12" fontFamily={MONO} fill={ink}>MUX</text>
      </svg>
    ),
  },

  superposition: {
    caption: 'Fig — Superposition: (all sources) = (source 1 alone, others zeroed) + (source 2 alone, others zeroed)',
    render: () => (
      <svg viewBox="0 0 420 110" className="w-full max-w-[420px] h-auto" role="img" aria-label="Superposition">
        {[{ x: 10, a: 'E₁', b: 'I₂', t: 'Both sources' }, { x: 150, a: 'E₁', b: '(open)', t: 'E₁ alone' }, { x: 290, a: '(short)', b: 'I₂', t: 'I₂ alone' }].map((c, i) => (
          <g key={i}>
            <rect x={c.x} y="15" width="110" height="60" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.6" />
            <text x={c.x + 55} y="40" textAnchor="middle" fontSize="11" fontFamily={MONO} fill={acc}>{c.a}</text>
            <text x={c.x + 55} y="58" textAnchor="middle" fontSize="11" fontFamily={MONO} fill={warn}>{c.b}</text>
            <text x={c.x + 55} y="98" textAnchor="middle" fontSize="10.5" fontFamily={MONO} fill={mut}>{c.t}</text>
          </g>
        ))}
        <text x="132" y="50" textAnchor="middle" fontSize="20" fill={mut}>=</text>
        <text x="272" y="50" textAnchor="middle" fontSize="20" fill={mut}>+</text>
      </svg>
    ),
  },

  thevenin: {
    caption: 'Fig — Any linear network seen from two terminals is equivalent to V_th in series with R_th (Norton: I_N = V_th/R_th in parallel with R_N = R_th)',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="Thevenin equivalent">
        <rect x="20" y="30" width="100" height="90" rx="6" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <text x="70" y="70" textAnchor="middle" fontSize="11" fontFamily={MONO} fill={ink}>Linear</text>
        <text x="70" y="86" textAnchor="middle" fontSize="11" fontFamily={MONO} fill={ink}>network</text>
        <g stroke={ink} strokeWidth="1.8" fill={ink}>
          <line x1="120" y1="50" x2="150" y2="50" /><line x1="120" y1="100" x2="150" y2="100" />
          <circle cx="150" cy="50" r="3.5" /><circle cx="150" cy="100" r="3.5" />
        </g>
        <text x="162" y="54" fontSize="11" fontFamily={MONO} fill={mut}>a</text>
        <text x="162" y="104" fontSize="11" fontFamily={MONO} fill={mut}>b</text>
        <text x="205" y="80" textAnchor="middle" fontSize="20" fill={mut}>≡</text>
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <circle cx="250" cy="75" r="16" /><line x1="250" y1="65" x2="250" y2="70" /><line x1="247" y1="68" x2="253" y2="68" />
          <line x1="250" y1="59" x2="250" y2="50" /><line x1="250" y1="50" x2="285" y2="50" />
          <line x1="250" y1="91" x2="250" y2="100" /><line x1="250" y1="100" x2="385" y2="100" />
          <line x1="360" y1="50" x2="385" y2="50" />
        </g>
        <Res x={285} y={50} w={75} label="R_th" />
        <g fill={ink}><circle cx="385" cy="50" r="3.5" /><circle cx="385" cy="100" r="3.5" /></g>
        <text x="228" y="78" fontSize="11" fontFamily={MONO} fill={acc} textAnchor="end">V_th</text>
        <text x="210" y="140" textAnchor="middle" fontSize="10.5" fontFamily={MONO} fill={mut}>R_th = R_ab with sources zeroed · V_th = open-circuit V_ab</text>
      </svg>
    ),
  },

  power_triangle: {
    caption: 'Fig — AC power triangle: S² = P² + Q², power factor cos φ = P/S',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Power triangle">
        <polygon points="80,140 300,140 300,40" fill={acc} opacity="0.12" stroke={ink} strokeWidth="1.8" />
        <path d="M 120 140 A 40 40 0 0 0 112 118" fill="none" stroke={warn} strokeWidth="1.6" />
        <rect x="292" y="132" width="8" height="8" fill="none" stroke={mut} />
        <g fontSize="12" fontFamily={MONO}>
          <text x="190" y="158" textAnchor="middle" fill={acc}>P = VI cos φ  (W)</text>
          <text x="308" y="95" fill={acc}>Q = VI sin φ (VAR)</text>
          <text x="150" y="82" fill={ink} transform="rotate(-20 150 82)">S = VI (VA)</text>
          <text x="128" y="132" fill={warn}>φ</text>
        </g>
      </svg>
    ),
  },

  sine: {
    caption: 'Fig — One cycle of a sine wave: peak V_m, RMS = 0.707 V_m, half-cycle average = 0.637 V_m, period T = 1/f (20 ms at 50 Hz)',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Sine wave RMS and average">
        <Axes x0={30} y0={85} x1={400} y1={10} />
        <path d="M 30 85 C 65 85, 70 25, 120 25 C 170 25, 175 85, 215 85 C 255 85, 260 145, 310 145 C 360 145, 365 85, 395 85" fill="none" stroke={acc} strokeWidth="2.4" />
        <g stroke={warn} strokeWidth="1.2" strokeDasharray="4 3">
          <line x1="30" y1="25" x2="395" y2="25" />
          <line x1="30" y1="45" x2="395" y2="45" />
          <line x1="30" y1="31" x2="215" y2="31" stroke={mut} />
        </g>
        <g fontSize="10.5" fontFamily={MONO}>
          <text x="398" y="30" fill={warn} textAnchor="end" dy="-6">V_m</text>
          <text x="398" y="52" fill={warn} textAnchor="end">V_rms = 0.707 V_m</text>
          <text x="40" y="22" fill={mut}>V_avg(½ cycle) = 0.637 V_m</text>
          <text x="215" y="100" fill={mut} textAnchor="middle">T/2</text>
          <text x="395" y="100" fill={mut} textAnchor="end">T</text>
        </g>
      </svg>
    ),
  },

  phasor: {
    caption: 'Fig — Phasors: in R, I is in phase with V; in L, I lags V by 90°; in C, I leads V by 90° (ELI the ICE man)',
    render: () => (
      <svg viewBox="0 0 420 160" className="w-full max-w-[420px] h-auto" role="img" aria-label="Phasor diagrams for R, L, C">
        {[{ x: 70, n: 'R', iy: 0, t: 'I ∥ V' }, { x: 210, n: 'L', iy: 1, t: 'I lags 90°' }, { x: 350, n: 'C', iy: -1, t: 'I leads 90°' }].map((p) => (
          <g key={p.n}>
            <line x1={p.x - 10} y1="80" x2={p.x + 55} y2="80" stroke={ink} strokeWidth="2.2" />
            <polyline points={`${p.x + 49},75 ${p.x + 55},80 ${p.x + 49},85`} fill="none" stroke={ink} strokeWidth="2" />
            {p.iy !== 0 && (
              <>
                <line x1={p.x - 10} y1="80" x2={p.x - 10} y2={80 + p.iy * 55} stroke={acc} strokeWidth="2.2" />
                <polyline points={`${p.x - 15},${80 + p.iy * 49} ${p.x - 10},${80 + p.iy * 55} ${p.x - 5},${80 + p.iy * 49}`} fill="none" stroke={acc} strokeWidth="2" />
              </>
            )}
            {p.iy === 0 && <line x1={p.x - 10} y1="86" x2={p.x + 40} y2="86" stroke={acc} strokeWidth="2.2" />}
            <text x={p.x + 56} y="76" fontSize="11" fontFamily={MONO} fill={ink}>V</text>
            <text x={p.x - 6} y={p.iy >= 0 ? 148 : 18} fontSize="11" fontFamily={MONO} fill={acc}>I</text>
            <text x={p.x + 20} y="150" textAnchor="middle" fontSize="10.5" fontFamily={MONO} fill={mut}>{p.n}: {p.t}</text>
          </g>
        ))}
      </svg>
    ),
  },

  three_phase: {
    caption: 'Fig — Balanced 3-phase: Star gives V_L = √3·V_ph (I_L = I_ph); Delta gives I_L = √3·I_ph (V_L = V_ph). Nepal: 230 V phase / 400 V line, 50 Hz',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Star and delta three phase">
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <line x1="100" y1="90" x2="100" y2="30" /><line x1="100" y1="90" x2="48" y2="120" /><line x1="100" y1="90" x2="152" y2="120" />
          <polygon points="320,30 268,120 372,120" />
        </g>
        <circle cx="100" cy="90" r="3.5" fill={acc} />
        <g fontSize="11" fontFamily={MONO}>
          <text x="108" y="62" fill={acc}>V_ph=230</text>
          <text x="40" y="24" fill={ink}>R</text>
          <text x="34" y="134" fill={ink}>Y</text><text x="156" y="134" fill={ink}>B</text>
          <text x="100" y="156" textAnchor="middle" fill={mut}>Star: V_L = √3 V_ph = 400 V</text>
          <text x="320" y="156" textAnchor="middle" fill={mut}>Delta: I_L = √3 I_ph</text>
          <text x="320" y="22" textAnchor="middle" fill={ink}>R</text>
          <text x="254" y="134" fill={ink}>Y</text><text x="376" y="134" fill={ink}>B</text>
          <text x="320" y="112" textAnchor="middle" fill={acc}>V_L = V_ph</text>
        </g>
      </svg>
    ),
  },

  rectifier: {
    caption: 'Fig — Bridge rectifier: two diodes conduct per half-cycle, so both halves reach the load (η = 81.2%, ripple 2f, PIV = V_m)',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Bridge rectifier and waveforms">
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <polygon points="95,30 135,70 95,110 55,70" />
          <line x1="20" y1="70" x2="55" y2="70" /><line x1="135" y1="70" x2="170" y2="70" />
          <line x1="95" y1="30" x2="95" y2="14" /><line x1="95" y1="110" x2="95" y2="126" />
          <line x1="95" y1="14" x2="170" y2="14" /><line x1="95" y1="126" x2="170" y2="126" />
          <line x1="170" y1="14" x2="170" y2="42" /><line x1="170" y1="98" x2="170" y2="126" />
          <rect x="162" y="42" width="16" height="56" />
        </g>
        <g fontSize="11" fontFamily={MONO} fill={acc}>
          <text x="5" y="64">AC</text><text x="186" y="74">R_L</text>
          <text x="75" y="72">D1–D4</text>
        </g>
        <Axes x0={235} y0={140} x1={405} y1={20} />
        <path d="M 236 140 C 250 60, 270 60, 285 140 C 300 60, 320 60, 335 140 C 350 60, 370 60, 385 140" fill="none" stroke={acc} strokeWidth="2.4" />
        <line x1="236" y1="82" x2="400" y2="82" stroke={warn} strokeDasharray="4 3" />
        <text x="320" y="156" textAnchor="middle" fontSize="10.5" fontFamily={MONO} fill={mut}>|v| pulsating DC, V_dc = 2V_m/π</text>
      </svg>
    ),
  },

  bjt_curves: {
    caption: 'Fig — BJT output characteristics with load line: Q-point in the active region keeps the swing undistorted; cutoff (top clip) and saturation (bottom clip) bound it',
    render: () => (
      <svg viewBox="0 0 420 180" className="w-full max-w-[420px] h-auto" role="img" aria-label="BJT load line">
        <Axes x0={50} y0={150} x1={400} y1={15} />
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M 50 150 C 75 ${120 - i * 28}, 100 ${100 - i * 26}, 395 ${98 - i * 26}`} fill="none" stroke={mut} strokeWidth="1.4" />
        ))}
        <line x1="50" y1="25" x2="360" y2="150" stroke={warn} strokeWidth="2" />
        <circle cx="205" cy="87" r="5" fill={acc} />
        <g fontSize="11" fontFamily={MONO}>
          <text x="213" y="84" fill={acc}>Q</text>
          <text x="58" y="20" fill={warn}>V_CC/R_C</text>
          <text x="338" y="146" fill={warn}>V_CC</text>
          <text x="388" y="166" fill={mut}>V_CE</text>
          <text x="40" y="22" fill={mut} textAnchor="end">I_C</text>
          <text x="300" y="60" fill={mut}>I_B steps</text>
          <text x="80" y="140" fill={mut}>saturation</text>
          <text x="300" y="140" fill={mut}>cutoff →</text>
        </g>
      </svg>
    ),
  },

  mosfet: {
    caption: 'Fig — MOSFET output curves: triode (V_DS < V_GS − V_T, voltage-controlled resistor) and saturation (V_DS ≥ V_GS − V_T, amplifier, I_D = ½k(V_GS−V_T)²)',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="MOSFET characteristics">
        <Axes x0={50} y0={140} x1={400} y1={12} />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M 50 140 C ${80 + i * 20} ${90 - i * 25}, ${110 + i * 25} ${70 - i * 24}, 395 ${62 - i * 22}`} fill="none" stroke={acc} strokeWidth="2" />
        ))}
        <path d="M 50 140 C 120 100, 180 45, 230 16" fill="none" stroke={warn} strokeWidth="1.5" strokeDasharray="5 3" />
        <g fontSize="11" fontFamily={MONO}>
          <text x="100" y="125" fill={ink}>triode</text>
          <text x="290" y="125" fill={ink}>saturation</text>
          <text x="190" y="30" fill={warn}>V_DS = V_GS − V_T</text>
          <text x="388" y="158" fill={mut}>V_DS</text>
          <text x="40" y="18" fill={mut} textAnchor="end">I_D</text>
        </g>
      </svg>
    ),
  },

  barkhausen: {
    caption: 'Fig — Oscillator as amplifier A with feedback β: sustained oscillation needs |Aβ| = 1 and total loop phase 0° or 360° (Barkhausen)',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="Feedback oscillator loop">
        <rect x="150" y="30" width="80" height="44" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <rect x="150" y="96" width="80" height="34" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <line x1="60" y1="52" x2="150" y2="52" /><line x1="230" y1="52" x2="340" y2="52" />
          <polyline points="300,52 300,113 230,113" /><polyline points="150,113 100,113 100,52" />
        </g>
        <g fontSize="12" fontFamily={MONO} fill={acc} textAnchor="middle">
          <text x="190" y="57">A</text><text x="190" y="118">β</text>
        </g>
        <g fontSize="10.5" fontFamily={MONO} fill={mut}>
          <text x="345" y="56">v_out</text>
          <text x="190" y="22" textAnchor="middle">forward gain</text>
          <text x="190" y="146" textAnchor="middle">feedback network (sets frequency)</text>
        </g>
      </svg>
    ),
  },

  schmitt: {
    caption: 'Fig — Schmitt trigger hysteresis: output flips high at V_UT and low at V_LT; the gap rejects noise on slow signals',
    render: () => (
      <svg viewBox="0 0 420 160" className="w-full max-w-[420px] h-auto" role="img" aria-label="Schmitt trigger hysteresis loop">
        <Axes x0={50} y0={80} x1={380} y1={12} />
        <line x1="210" y1="145" x2="210" y2="12" stroke={mut} strokeWidth="1.3" />
        <g stroke={acc} strokeWidth="2.4" fill="none">
          <polyline points="60,125 270,125 270,35 360,35" />
          <polyline points="360,35 150,35 150,125 60,125" strokeDasharray="0" stroke={warn} />
        </g>
        <g fontSize="11" fontFamily={MONO}>
          <text x="270" y="140" fill={acc} textAnchor="middle">V_UT</text>
          <text x="150" y="26" fill={warn} textAnchor="middle">V_LT</text>
          <text x="372" y="76" fill={mut}>v_in</text>
          <text x="56" y="30" fill={mut}>V_out</text>
          <text x="95" y="118" fill={ink}>+V_sat (high)↑ / −V_sat</text>
        </g>
      </svg>
    ),
  },

  opamp_inv: {
    caption: 'Fig — Inverting amplifier: virtual ground at the − input gives i = V_in/R_in = −V_out/R_f, so A_v = −R_f/R_in',
    render: () => (
      <svg viewBox="0 0 420 170" className="w-full max-w-[420px] h-auto" role="img" aria-label="Inverting op-amp">
        <polygon points="190,40 190,120 280,80" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
        <g fontSize="13" fontFamily={MONO} fill={ink}>
          <text x="197" y="64">−</text><text x="197" y="106">+</text>
        </g>
        <g stroke={ink} strokeWidth="1.8" fill="none">
          <line x1="20" y1="60" x2="60" y2="60" />
          <line x1="100" y1="60" x2="190" y2="60" />
          <line x1="160" y1="60" x2="160" y2="22" /><line x1="160" y1="22" x2="240" y2="22" />
          <line x1="280" y1="22" x2="320" y2="22" /><line x1="320" y1="22" x2="320" y2="80" />
          <line x1="280" y1="80" x2="380" y2="80" />
          <line x1="190" y1="100" x2="170" y2="100" /><line x1="170" y1="100" x2="170" y2="130" />
          <line x1="158" y1="130" x2="182" y2="130" /><line x1="162" y1="136" x2="178" y2="136" />
        </g>
        <Res x={60} y={60} w={40} label="R_in" />
        <Res x={240} y={22} w={40} label="R_f" />
        <g fill={acc}><circle cx="160" cy="60" r="3.5" /></g>
        <g fontSize="11" fontFamily={MONO}>
          <text x="10" y="54" fill={mut}>V_in</text>
          <text x="384" y="84" fill={mut}>V_out</text>
          <text x="124" y="84" fill={acc}>virtual ground (≈0 V)</text>
        </g>
      </svg>
    ),
  },

  amp_classes: {
    caption: 'Fig — Power-amplifier classes by conduction angle: A 360° (η ≤ 25–50%), B 180° (≤ 78.5%), AB 180°–360° (removes crossover distortion), C < 180° (tuned RF, > 78.5%)',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="Amplifier classes">
        {[
          { x: 15, n: 'A', clip: 0 }, { x: 115, n: 'B', clip: 1 }, { x: 215, n: 'AB', clip: 2 }, { x: 315, n: 'C', clip: 3 },
        ].map((c) => (
          <g key={c.n}>
            <line x1={c.x} y1="70" x2={c.x + 90} y2="70" stroke={mut} strokeWidth="1.2" />
            {c.clip === 0 && <path d={`M ${c.x} 70 C ${c.x + 15} 20, ${c.x + 30} 20, ${c.x + 45} 70 C ${c.x + 60} 120, ${c.x + 75} 120, ${c.x + 90} 70`} fill="none" stroke={acc} strokeWidth="2.2" />}
            {c.clip === 1 && <path d={`M ${c.x} 70 C ${c.x + 15} 20, ${c.x + 30} 20, ${c.x + 45} 70 L ${c.x + 90} 70`} fill="none" stroke={acc} strokeWidth="2.2" />}
            {c.clip === 2 && <path d={`M ${c.x} 70 C ${c.x + 15} 20, ${c.x + 30} 20, ${c.x + 45} 70 C ${c.x + 60} 92, ${c.x + 75} 92, ${c.x + 90} 70`} fill="none" stroke={acc} strokeWidth="2.2" />}
            {c.clip === 3 && <path d={`M ${c.x} 70 L ${c.x + 12} 70 C ${c.x + 18} 40, ${c.x + 28} 40, ${c.x + 34} 70 L ${c.x + 90} 70`} fill="none" stroke={acc} strokeWidth="2.2" />}
            <text x={c.x + 45} y="140" textAnchor="middle" fontSize="12" fontFamily={MONO} fill={ink}>Class {c.n}</text>
          </g>
        ))}
        <text x="210" y="14" textAnchor="middle" fontSize="10.5" fontFamily={MONO} fill={mut}>output current conduction over one input cycle</text>
      </svg>
    ),
  },

  integrator: {
    caption: 'Fig — Op-amp integrator: a constant input produces a linear ramp, V_out = −(1/RC)∫V_in dt; a differentiator does the reverse',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="Integrator waveforms">
        <Axes x0={30} y0={75} x1={195} y1={10} />
        <polyline points="30,75 60,75 60,30 140,30 140,75 190,75" fill="none" stroke={acc} strokeWidth="2.4" />
        <Axes x0={230} y0={75} x1={400} y1={10} />
        <polyline points="230,75 260,75 340,125 340,75 395,75" fill="none" stroke={warn} strokeWidth="2.4" strokeLinejoin="round" />
        <g fontSize="11" fontFamily={MONO}>
          <text x="110" y="145" textAnchor="middle" fill={acc}>V_in (step pulse)</text>
          <text x="310" y="145" textAnchor="middle" fill={warn}>V_out (ramp, inverted)</text>
          <text x="205" y="80" fill={mut}>→</text>
        </g>
      </svg>
    ),
  },
};
