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

  c_memory: {
    caption: 'Fig — Process memory layout in C/C++: stack grows downward for call frames, heap grows upward for malloc/new; static & global data live in Data/BSS',
    render: () => (
      <svg viewBox="0 0 420 205" className="w-full max-w-[420px] h-auto" role="img" aria-label="C/C++ process memory layout">
        <g fontFamily={MONO} fontSize="10.5">
          {[
            { y: 12, h: 36, name: 'Stack', desc: 'auto locals, return addr, frames ↓', fill: acc, op: 0.16 },
            { y: 48, h: 28, name: '↓  free space  ↑', desc: 'stack grows down, heap up', fill: 'none', op: 0 },
            { y: 76, h: 34, name: 'Heap', desc: 'malloc / calloc / new ↑', fill: warn, op: 0.15 },
            { y: 110, h: 28, name: 'BSS', desc: 'uninit globals & static (zeroed)', fill: acc, op: 0.08 },
            { y: 138, h: 28, name: 'Data', desc: 'initialized globals & static', fill: acc, op: 0.12 },
            { y: 166, h: 28, name: 'Text (Code)', desc: 'machine instructions (read-only)', fill: mut, op: 0.14 },
          ].map((s) => (
            <g key={s.name}>
              <rect x="75" y={s.y} width="135" height={s.h} fill={s.fill === 'none' ? 'none' : s.fill} fillOpacity={s.op} stroke={ink} strokeWidth="1.4" />
              <text x="142" y={s.y + s.h / 2 + 4} textAnchor="middle" fill={ink} fontWeight="600">{s.name}</text>
              <text x="222" y={s.y + s.h / 2 + 4} fill={mut}>{s.desc}</text>
            </g>
          ))}
          <text x="68" y="24" textAnchor="end" fill={mut} fontSize="9.5">High addr</text>
          <text x="68" y="186" textAnchor="end" fill={mut} fontSize="9.5">Low addr</text>
        </g>
      </svg>
    ),
  },

  pointer_struct: {
    caption: 'Fig — Struct padding vs union overlap: struct { char c; int x; } pads 3 bytes for 4-byte alignment (8 B total); union shares the same 4 bytes',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="Struct padding vs union overlap">
        <g fontFamily={MONO} fontSize="10.5">
          <text x="18" y="24" fill={acc} fontWeight="600">struct S {'{ char c; int x; }'} → sizeof = 8 B</text>
          {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
            <g key={i}>
              <rect x={18 + i * 48} y="34" width="48" height="32" fill={i === 0 ? acc : i < 4 ? warn : acc} fillOpacity={i === 0 ? 0.22 : i < 4 ? 0.14 : 0.12} stroke={ink} strokeWidth="1.3" />
              <text x={42 + i * 48} y="54" textAnchor="middle" fill={i >= 1 && i <= 3 ? warn : ink}>{i === 0 ? 'c' : i < 4 ? 'pad' : `x[${i - 4}]`}</text>
              <text x={42 + i * 48} y="78" textAnchor="middle" fill={mut} fontSize="9">+{i}</text>
            </g>
          ))}
          <text x="18" y="106" fill={acc} fontWeight="600">union U {'{ char c; int x; }'} → sizeof = 4 B</text>
          <rect x="18" y="114" width="192" height="30" fill={acc} fillOpacity="0.14" stroke={ink} strokeWidth="1.4" />
          <rect x="18" y="114" width="48" height="30" fill={warn} fillOpacity="0.24" stroke={warn} strokeWidth="1.6" />
          <text x="42" y="133" textAnchor="middle" fill={ink}>c</text>
          <text x="138" y="133" textAnchor="middle" fill={ink}>int x (all 4 bytes)</text>
          <text x="226" y="133" fill={mut}>same base address</text>
        </g>
      </svg>
    ),
  },

  diamond: {
    caption: 'Fig — Diamond inheritance: non-virtual leaves two A subobjects inside D (ambiguous); virtual base classes B and C share a single A',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="Diamond inheritance with and without virtual">
        <g fontFamily={MONO} fontSize="11" textAnchor="middle">
          <text x="100" y="16" fill={warn} fontSize="10.5">Without virtual (2 A's)</text>
          <g stroke={ink} strokeWidth="1.5" fill="var(--bg-surface)">
            <rect x="35" y="26" width="42" height="24" rx="4" /><rect x="123" y="26" width="42" height="24" rx="4" />
            <rect x="35" y="76" width="42" height="24" rx="4" /><rect x="123" y="76" width="42" height="24" rx="4" />
            <rect x="79" y="128" width="42" height="24" rx="4" />
          </g>
          <g stroke={mut} strokeWidth="1.4">
            <line x1="56" y1="50" x2="56" y2="76" /><line x1="144" y1="50" x2="144" y2="76" />
            <line x1="56" y1="100" x2="95" y2="128" /><line x1="144" y1="100" x2="105" y2="128" />
          </g>
          <text x="56" y="42" fill={warn}>A</text><text x="144" y="42" fill={warn}>A</text>
          <text x="56" y="92" fill={ink}>B</text><text x="144" y="92" fill={ink}>C</text>
          <text x="100" y="144" fill={ink}>D</text>

          <text x="315" y="16" fill={acc} fontSize="10.5">With virtual (1 shared A)</text>
          <g stroke={ink} strokeWidth="1.5" fill="var(--bg-surface)">
            <rect x="294" y="26" width="42" height="24" rx="4" stroke={acc} strokeWidth="2" />
            <rect x="248" y="76" width="42" height="24" rx="4" /><rect x="340" y="76" width="42" height="24" rx="4" />
            <rect x="294" y="128" width="42" height="24" rx="4" />
          </g>
          <g stroke={acc} strokeWidth="1.5">
            <line x1="308" y1="50" x2="269" y2="76" /><line x1="322" y1="50" x2="361" y2="76" />
          </g>
          <g stroke={mut} strokeWidth="1.4">
            <line x1="269" y1="100" x2="308" y2="128" /><line x1="361" y1="100" x2="322" y2="128" />
          </g>
          <text x="315" y="42" fill={acc}>A</text>
          <text x="269" y="92" fill={ink}>B</text><text x="361" y="92" fill={ink}>C</text>
          <text x="315" y="144" fill={ink}>D</text>
          <text x="265" y="64" fill={acc} fontSize="9">virtual</text>
          <text x="365" y="64" fill={acc} fontSize="9">virtual</text>
        </g>
      </svg>
    ),
  },

  vtable: {
    caption: 'Fig — Dynamic dispatch via vptr and vtable: Base* p points to a Derived object; p->draw() follows vptr into Derived’s vtable at runtime',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="C++ vptr and vtable dynamic dispatch">
        <g fontFamily={MONO} fontSize="10.5">
          <rect x="12" y="34" width="76" height="34" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <text x="50" y="55" textAnchor="middle" fill={acc}>Base* p</text>
          <line x1="88" y1="51" x2="122" y2="51" stroke={acc} strokeWidth="1.8" />
          <polyline points="116,46 122,51 116,56" fill="none" stroke={acc} strokeWidth="1.8" />

          <rect x="124" y="24" width="110" height="92" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.6" />
          <text x="179" y="17" textAnchor="middle" fill={mut} fontSize="9.5">Derived object</text>
          <rect x="132" y="34" width="94" height="24" fill={warn} fillOpacity="0.16" stroke={warn} />
          <text x="179" y="50" textAnchor="middle" fill={warn}>vptr</text>
          <rect x="132" y="64" width="94" height="20" fill="none" stroke={mut} />
          <text x="179" y="78" textAnchor="middle" fill={ink}>Base data</text>
          <rect x="132" y="88" width="94" height="20" fill="none" stroke={mut} />
          <text x="179" y="102" textAnchor="middle" fill={ink}>Derived data</text>

          <line x1="226" y1="46" x2="268" y2="46" stroke={warn} strokeWidth="1.8" />
          <polyline points="262,41 268,46 262,51" fill="none" stroke={warn} strokeWidth="1.8" />

          <rect x="270" y="24" width="138" height="74" rx="5" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.6" />
          <text x="339" y="17" textAnchor="middle" fill={acc} fontSize="9.5">Derived vtable</text>
          <text x="278" y="47" fill={ink}>[0] &amp;Derived::draw</text>
          <line x1="270" y1="58" x2="408" y2="58" stroke={mut} strokeWidth="1" />
          <text x="278" y="78" fill={ink}>[1] &amp;Derived::~D</text>

          <text x="210" y="142" textAnchor="middle" fill={mut} fontSize="10">p-&gt;draw() calls (*p-&gt;vptr[0])(p) — resolved at runtime</text>
        </g>
      </svg>
    ),
  },

  cache_addr: {
    caption: 'Fig — Cache address partition (Tag | Index | Block Offset): Index selects the set, Tag checks for a hit, and Offset selects the byte inside the block',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Cache address split and lookup">
        <g fontFamily={MONO} fontSize="10.5">
          <text x="210" y="18" textAnchor="middle" fill={mut} fontSize="10">32-bit Physical Address</text>
          <rect x="20" y="26" width="175" height="32" fill={acc} fillOpacity="0.14" stroke={ink} strokeWidth="1.5" />
          <rect x="195" y="26" width="115" height="32" fill={warn} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <rect x="310" y="26" width="90" height="32" fill={mut} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <text x="107" y="46" textAnchor="middle" fill={acc} fontWeight="600">Tag (t bits)</text>
          <text x="252" y="46" textAnchor="middle" fill={warn} fontWeight="600">Index (s bits)</text>
          <text x="355" y="46" textAnchor="middle" fill={ink}>Offset (b)</text>

          <line x1="252" y1="58" x2="252" y2="90" stroke={warn} strokeWidth="1.6" />
          <polyline points="247,84 252,90 257,84" fill="none" stroke={warn} strokeWidth="1.6" />

          <rect x="135" y="92" width="190" height="32" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <line x1="165" y1="92" x2="165" y2="124" stroke={mut} />
          <line x1="230" y1="92" x2="230" y2="124" stroke={mut} />
          <text x="150" y="112" textAnchor="middle" fill={acc}>V</text>
          <text x="197" y="112" textAnchor="middle" fill={acc}>Stored Tag</text>
          <text x="277" y="112" textAnchor="middle" fill={ink}>Data Block</text>

          <line x1="107" y1="58" x2="107" y2="108" stroke={acc} strokeWidth="1.5" />
          <line x1="107" y1="108" x2="133" y2="108" stroke={acc} strokeWidth="1.5" />
          <text x="210" y="146" textAnchor="middle" fill={mut} fontSize="10">Hit iff (V == 1) AND (Address Tag == Stored Tag)</text>
        </g>
      </svg>
    ),
  },

  dma_io: {
    caption: 'Fig — DMA transfer: CPU programs start address and word count once; DMA controller moves the entire block over the system bus and interrupts CPU on completion',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="DMA controller architecture">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          <rect x="18" y="20" width="95" height="52" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.6" />
          <text x="65" y="44" fill={ink} fontWeight="600">CPU</text>
          <text x="65" y="60" fill={mut} fontSize="9.5">1. Setup / 3. IRQ</text>

          <rect x="155" y="20" width="110" height="52" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.8" />
          <text x="210" y="44" fill={acc} fontWeight="600">DMA Ctrl</text>
          <text x="210" y="60" fill={mut} fontSize="9.5">HOLD / HLDA</text>

          <rect x="307" y="20" width="95" height="52" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.6" />
          <text x="354" y="44" fill={ink} fontWeight="600">Main RAM</text>
          <text x="354" y="60" fill={mut} fontSize="9.5">Bulk buffer</text>

          <line x1="18" y1="112" x2="402" y2="112" stroke={ink} strokeWidth="3" />
          <text x="210" y="130" fill={ink} fontSize="10">System Bus (Address · Data · Control)</text>
          <line x1="65" y1="72" x2="65" y2="112" stroke={mut} strokeWidth="1.6" strokeDasharray="4 3" />
          <line x1="210" y1="72" x2="210" y2="112" stroke={acc} strokeWidth="2.2" />
          <line x1="354" y1="72" x2="354" y2="112" stroke={acc} strokeWidth="2.2" />

          <path d="M 210 100 L 354 100" stroke={warn} strokeWidth="1.8" />
          <text x="282" y="94" fill={warn} fontSize="9.5">2. Direct block transfer</text>
        </g>
      </svg>
    ),
  },

  nre_cost: {
    caption: 'Fig — Production economics: FPGA/GPP wins at low volume (low NRE); ASIC wins above break-even volume V* (low unit cost)',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="NRE and unit cost break-even">
        <Axes x0={52} y0={135} x1={395} y1={18} />
        <line x1="52" y1="120" x2="380" y2="28" stroke={warn} strokeWidth="2.2" />
        <line x1="52" y1="82" x2="380" y2="56" stroke={acc} strokeWidth="2.2" />
        <line x1="242" y1="67" x2="242" y2="135" stroke={mut} strokeWidth="1.3" strokeDasharray="4 3" />
        <circle cx="242" cy="67" r="4" fill={ink} />
        <g fontFamily={MONO} fontSize="10.5">
          <text x="225" y="154" textAnchor="middle" fill={mut}>Production Volume V →</text>
          <text x="242" y="148" textAnchor="middle" fill={ink} fontWeight="600">V*</text>
          <text x="16" y="75" fill={mut} transform="rotate(-90 16 75)">Total Cost</text>
          <text x="308" y="34" fill={warn}>FPGA / GPP</text>
          <text x="315" y="54" fill={acc}>ASIC</text>
          <text x="60" y="78" fill={acc} fontSize="9.5">High NRE</text>
          <text x="60" y="116" fill={warn} fontSize="9.5">Low NRE</text>
        </g>
      </svg>
    ),
  },

  cidr_subnet: {
    caption: 'Fig — CIDR subnetting: prefix /p fixes the network bits; the remaining h = 32 − p host bits yield 2^h − 2 usable host addresses (excluding all-0 network ID and all-1 broadcast)',
    render: () => (
      <svg viewBox="0 0 420 135" className="w-full max-w-[420px] h-auto" role="img" aria-label="IPv4 CIDR subnet structure">
        <g fontFamily={MONO} fontSize="10.5">
          <rect x="20" y="24" width="250" height="36" fill={acc} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <rect x="270" y="24" width="130" height="36" fill={warn} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <text x="145" y="46" textAnchor="middle" fill={acc} fontWeight="600">Network Prefix (p bits)</text>
          <text x="335" y="46" textAnchor="middle" fill={warn} fontWeight="600">Host ID (h = 32−p)</text>
          <text x="20" y="16" fill={mut} fontSize="9.5">bit 31</text>
          <text x="400" y="16" textAnchor="end" fill={mut} fontSize="9.5">bit 0</text>
          <text x="210" y="84" textAnchor="middle" fill={ink}>Example: 192.168.10.0 / 26 → h = 6 bits → 64 addrs</text>
          <text x="210" y="104" textAnchor="middle" fill={mut} fontSize="10">Network: .0  |  Usable: .1 – .62 (62 hosts)  |  Broadcast: .63</text>
          <text x="210" y="124" textAnchor="middle" fill={acc} fontSize="10">Subnet mask: 255.255.255.192</text>
        </g>
      </svg>
    ),
  },

  tcp_handshake: {
    caption: 'Fig — TCP 3-way handshake establishes synchronized sequence numbers (ISN x, y) before full-duplex data transfer begins',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="TCP 3-way handshake">
        <g fontFamily={MONO} fontSize="10.5">
          <rect x="35" y="10" width="80" height="26" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <text x="75" y="27" textAnchor="middle" fill={ink} fontWeight="600">Client</text>
          <rect x="305" y="10" width="80" height="26" rx="4" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <text x="345" y="27" textAnchor="middle" fill={ink} fontWeight="600">Server</text>

          <line x1="75" y1="36" x2="75" y2="152" stroke={mut} strokeWidth="1.6" />
          <line x1="345" y1="36" x2="345" y2="152" stroke={mut} strokeWidth="1.6" />

          <line x1="75" y1="54" x2="342" y2="74" stroke={acc} strokeWidth="2" />
          <polyline points="334,69 342,74 334,79" fill="none" stroke={acc} strokeWidth="2" />
          <text x="210" y="57" textAnchor="middle" fill={acc}>1. SYN, seq = x</text>

          <line x1="345" y1="86" x2="78" y2="108" stroke={warn} strokeWidth="2" />
          <polyline points="86,102 78,108 86,113" fill="none" stroke={warn} strokeWidth="2" />
          <text x="210" y="90" textAnchor="middle" fill={warn}>2. SYN-ACK, seq = y, ack = x+1</text>

          <line x1="75" y1="120" x2="342" y2="140" stroke={acc} strokeWidth="2" />
          <polyline points="334,135 342,140 334,145" fill="none" stroke={acc} strokeWidth="2" />
          <text x="210" y="123" textAnchor="middle" fill={acc}>3. ACK, seq = x+1, ack = y+1</text>

          <text x="70" y="148" textAnchor="end" fill={mut} fontSize="9.5">ESTABLISHED</text>
          <text x="350" y="148" fill={mut} fontSize="9.5">ESTABLISHED</text>
        </g>
      </svg>
    ),
  },

  rsa_sig: {
    caption: 'Fig — Public-key duality: Confidentiality uses the Receiver’s Public/Private pair; Digital Signature uses the Sender’s Private/Public pair',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Public-key encryption vs digital signature">
        <g fontFamily={MONO} fontSize="10">
          <text x="210" y="18" textAnchor="middle" fill={acc} fontWeight="600">Confidentiality (Encryption)</text>
          <rect x="16" y="26" width="84" height="32" rx="4" fill="var(--bg-surface)" stroke={ink} />
          <text x="58" y="46" textAnchor="middle" fill={ink}>Plaintext M</text>
          <line x1="100" y1="42" x2="145" y2="42" stroke={acc} strokeWidth="1.6" />
          <rect x="146" y="26" width="128" height="32" rx="4" fill={acc} fillOpacity="0.14" stroke={acc} />
          <text x="210" y="46" textAnchor="middle" fill={acc}>Encrypt: Bob's PUB</text>
          <line x1="274" y1="42" x2="318" y2="42" stroke={acc} strokeWidth="1.6" />
          <rect x="319" y="26" width="88" height="32" rx="4" fill="var(--bg-surface)" stroke={ink} />
          <text x="363" y="46" textAnchor="middle" fill={ink}>Bob's PRIV</text>

          <text x="210" y="88" textAnchor="middle" fill={warn} fontWeight="600">Authentication &amp; Non-Repudiation (Digital Signature)</text>
          <rect x="16" y="96" width="84" height="32" rx="4" fill="var(--bg-surface)" stroke={ink} />
          <text x="58" y="116" textAnchor="middle" fill={ink}>Hash H(M)</text>
          <line x1="100" y1="112" x2="145" y2="112" stroke={warn} strokeWidth="1.6" />
          <rect x="146" y="96" width="128" height="32" rx="4" fill={warn} fillOpacity="0.14" stroke={warn} />
          <text x="210" y="116" textAnchor="middle" fill={warn}>Sign: Alice's PRIV</text>
          <line x1="274" y1="112" x2="318" y2="112" stroke={warn} strokeWidth="1.6" />
          <rect x="319" y="96" width="88" height="32" rx="4" fill="var(--bg-surface)" stroke={ink} />
          <text x="363" y="116" textAnchor="middle" fill={ink}>Alice's PUB</text>
        </g>
      </svg>
    ),
  },

  em_wave: {
    caption: 'Fig — Uniform TEM plane wave: E ⊥ H ⊥ propagation k; Poynting vector S = E × H points along +z with free-space impedance η₀ = |E|/|H| = 377 Ω',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="TEM electromagnetic wave">
        <g fontFamily={MONO} fontSize="10.5">
          <line x1="40" y1="88" x2="385" y2="88" stroke={ink} strokeWidth="1.5" />
          <polyline points="378,83 385,88 378,93" fill="none" stroke={ink} strokeWidth="1.5" />
          <line x1="40" y1="88" x2="40" y2="20" stroke={acc} strokeWidth="1.5" />
          <line x1="40" y1="88" x2="15" y2="122" stroke={warn} strokeWidth="1.5" />
          <text x="388" y="92" fill={ink}>z (k, S)</text>
          <text x="46" y="24" fill={acc}>E (x)</text>
          <text x="12" y="138" fill={warn}>H (y)</text>

          <path d="M 40 88 Q 85 18, 130 88 T 220 88 T 310 88 T 370 88" fill="none" stroke={acc} strokeWidth="2.3" />
          <path d="M 40 88 Q 85 128, 130 88 T 220 88 T 310 88 T 370 88" fill="none" stroke={warn} strokeWidth="2" strokeDasharray="5 3" />
          {[65, 85, 105, 245, 265, 285].map((x) => (
            <line key={x} x1={x} y1="88" x2={x} y2={x < 130 ? 55 : 55} stroke={acc} strokeWidth="1" opacity="0.55" />
          ))}
          <text x="210" y="154" textAnchor="middle" fill={mut} fontSize="10">c = 1/√(μ₀ε₀) = 3×10⁸ m/s  ·  λ = c / f  ·  E ⊥ H ⊥ k</text>
        </g>
      </svg>
    ),
  },

  s_to_z: {
    caption: 'Fig — Stability mapping from Laplace s-plane to Z-plane: Left Half-Plane Re(s) < 0 maps inside the unit circle |z| < 1; jΩ axis maps onto |z| = 1',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="s-plane to z-plane mapping">
        <g fontFamily={MONO} fontSize="10.5">
          <rect x="24" y="22" width="76" height="116" fill={acc} fillOpacity="0.14" />
          <line x1="24" y1="80" x2="176" y2="80" stroke={mut} strokeWidth="1.2" />
          <line x1="100" y1="22" x2="100" y2="138" stroke={warn} strokeWidth="2" />
          <text x="62" y="68" textAnchor="middle" fill={acc} fontSize="9.5">Stable</text>
          <text x="62" y="80" textAnchor="middle" fill={acc} fontSize="9.5">Re(s)&lt;0</text>
          <text x="106" y="32" fill={warn} fontSize="9.5">jΩ</text>
          <text x="165" y="74" fill={mut} fontSize="9.5">σ</text>
          <text x="100" y="154" textAnchor="middle" fill={ink}>s-plane (Continuous)</text>

          <text x="210" y="76" textAnchor="middle" fill={ink} fontSize="11">z = e^(sT)</text>
          <line x1="184" y1="84" x2="236" y2="84" stroke={ink} strokeWidth="1.6" />
          <polyline points="230,79 236,84 230,89" fill="none" stroke={ink} strokeWidth="1.6" />

          <circle cx="320" cy="80" r="46" fill={acc} fillOpacity="0.14" stroke={warn} strokeWidth="2" />
          <line x1="252" y1="80" x2="388" y2="80" stroke={mut} strokeWidth="1.2" />
          <line x1="320" y1="22" x2="320" y2="138" stroke={mut} strokeWidth="1.2" />
          <text x="320" y="76" textAnchor="middle" fill={acc} fontSize="9.5">Stable</text>
          <text x="320" y="90" textAnchor="middle" fill={acc} fontSize="9.5">|z| &lt; 1</text>
          <text x="372" y="74" fill={warn} fontSize="9.5">|z|=1</text>
          <text x="320" y="154" textAnchor="middle" fill={ink}>z-plane (Discrete)</text>
        </g>
      </svg>
    ),
  },

  acid_2pl: {
    caption: 'Fig — Two-Phase Locking (2PL): locks may only be acquired in the Growing phase and only released in the Shrinking phase (Strict 2PL holds all X-locks until commit)',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Two-Phase Locking phases">
        <Axes x0={42} y0={128} x1={395} y1={18} />
        <polyline points="42,128 210,36 370,128" fill="none" stroke={acc} strokeWidth="2.4" />
        <line x1="210" y1="36" x2="210" y2="128" stroke={warn} strokeWidth="1.5" strokeDasharray="4 3" />
        <circle cx="210" cy="36" r="4.5" fill={warn} />
        <g fontFamily={MONO} fontSize="10.5">
          <text x="210" y="25" textAnchor="middle" fill={warn} fontWeight="600">Lock Point</text>
          <text x="125" y="74" textAnchor="middle" fill={acc}>Growing Phase</text>
          <text x="125" y="88" textAnchor="middle" fill={mut} fontSize="9.5">(acquire only)</text>
          <text x="295" y="74" textAnchor="middle" fill={acc}>Shrinking Phase</text>
          <text x="295" y="88" textAnchor="middle" fill={mut} fontSize="9.5">(release only)</text>
          <text x="220" y="146" textAnchor="middle" fill={mut}>Time →</text>
          <text x="16" y="76" fill={mut} transform="rotate(-90 16 76)">Locks Held</text>
        </g>
      </svg>
    ),
  },

  os_states: {
    caption: 'Fig — Five-state OS process lifecycle: scheduler dispatches Ready → Running; I/O blocks Running → Waiting; timer quantum preempts Running → Ready',
    render: () => (
      <svg viewBox="0 0 420 160" className="w-full max-w-[420px] h-auto" role="img" aria-label="OS 5-state process diagram">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          {[
            { x: 14, y: 52, w: 58, t: 'New', c: mut },
            { x: 106, y: 52, w: 68, t: 'Ready', c: acc },
            { x: 214, y: 52, w: 74, t: 'Running', c: warn },
            { x: 326, y: 52, w: 80, t: 'Terminated', c: mut },
            { x: 162, y: 118, w: 76, t: 'Waiting', c: ink },
          ].map((b) => (
            <g key={b.t}>
              <rect x={b.x} y={b.y} width={b.w} height="28" rx="6" fill="var(--bg-surface)" stroke={b.c} strokeWidth="1.7" />
              <text x={b.x + b.w / 2} y={b.y + 18} fill={b.c} fontWeight="600">{b.t}</text>
            </g>
          ))}
          <g stroke={ink} strokeWidth="1.4" fill="none">
            <line x1="72" y1="66" x2="106" y2="66" />
            <line x1="174" y1="60" x2="214" y2="60" />
            <line x1="214" y1="73" x2="174" y2="73" stroke={warn} />
            <line x1="288" y1="66" x2="326" y2="66" />
            <path d="M 250 80 L 250 132 L 238 132" />
            <path d="M 162 132 L 140 132 L 140 80" />
          </g>
          <text x="89" y="58" fill={mut} fontSize="8.5">admit</text>
          <text x="194" y="48" fill={acc} fontSize="8.5">dispatch</text>
          <text x="194" y="88" fill={warn} fontSize="8.5">preempt</text>
          <text x="307" y="58" fill={mut} fontSize="8.5">exit</text>
          <text x="295" y="124" fill={mut} fontSize="8.5">I/O wait</text>
          <text x="106" y="124" fill={mut} fontSize="8.5">I/O done</text>
        </g>
      </svg>
    ),
  },

  paging_tlb: {
    caption: 'Fig — Paging with TLB: virtual page number p is looked up in parallel in the TLB; on a hit, frame f combines with offset d immediately (1 RAM access vs 2 on miss)',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Paging and TLB address translation">
        <g fontFamily={MONO} fontSize="10">
          <rect x="14" y="24" width="44" height="28" fill={acc} fillOpacity="0.16" stroke={ink} />
          <rect x="58" y="24" width="44" height="28" fill={mut} fillOpacity="0.14" stroke={ink} />
          <text x="36" y="42" textAnchor="middle" fill={acc} fontWeight="600">p</text>
          <text x="80" y="42" textAnchor="middle" fill={ink}>d</text>
          <text x="58" y="16" textAnchor="middle" fill={mut} fontSize="9">Virtual Addr</text>

          <rect x="136" y="16" width="94" height="44" rx="4" fill={acc} fillOpacity="0.12" stroke={acc} strokeWidth="1.6" />
          <text x="183" y="34" textAnchor="middle" fill={acc} fontWeight="600">TLB (fast)</text>
          <text x="183" y="50" textAnchor="middle" fill={mut} fontSize="9">p → f (hit h)</text>

          <rect x="136" y="84" width="94" height="44" rx="4" fill="var(--bg-surface)" stroke={warn} strokeWidth="1.5" />
          <text x="183" y="102" textAnchor="middle" fill={warn}>Page Table</text>
          <text x="183" y="118" textAnchor="middle" fill={mut} fontSize="9">in RAM (miss)</text>

          <rect x="296" y="50" width="48" height="28" fill={warn} fillOpacity="0.16" stroke={ink} />
          <rect x="344" y="50" width="48" height="28" fill={mut} fillOpacity="0.14" stroke={ink} />
          <text x="320" y="68" textAnchor="middle" fill={warn} fontWeight="600">f</text>
          <text x="368" y="68" textAnchor="middle" fill={ink}>d</text>
          <text x="344" y="42" textAnchor="middle" fill={mut} fontSize="9">Physical Addr</text>

          <g stroke={ink} strokeWidth="1.4" fill="none">
            <line x1="102" y1="38" x2="136" y2="38" />
            <line x1="183" y1="60" x2="183" y2="84" stroke={warn} strokeDasharray="3 2" />
            <line x1="230" y1="38" x2="296" y2="60" stroke={acc} />
            <line x1="230" y1="106" x2="296" y2="68" stroke={warn} />
            <path d="M 80 52 L 80 142 L 368 142 L 368 78" stroke={mut} strokeDasharray="4 3" />
          </g>
        </g>
      </svg>
    ),
  },

  chomsky: {
    caption: 'Fig — Chomsky Hierarchy: each language family strictly contains the inner one, matched to increasingly powerful automata (FA ⊂ PDA ⊂ LBA ⊂ TM)',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="Chomsky hierarchy nested sets">
        <g fontFamily={MONO} fontSize="10" textAnchor="middle">
          <rect x="20" y="10" width="380" height="154" rx="14" fill={mut} fillOpacity="0.08" stroke={mut} strokeWidth="1.4" />
          <text x="210" y="26" fill={mut}>Type 0: Recursively Enumerable — Turing Machine</text>
          <rect x="46" y="34" width="328" height="122" rx="12" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.4" />
          <text x="210" y="50" fill={ink}>Type 1: Context-Sensitive — Linear Bounded Automaton</text>
          <rect x="76" y="58" width="268" height="90" rx="10" fill={warn} fillOpacity="0.10" stroke={warn} strokeWidth="1.5" />
          <text x="210" y="75" fill={warn}>Type 2: Context-Free (CFL) — Pushdown Automaton</text>
          <rect x="114" y="86" width="192" height="52" rx="8" fill={acc} fillOpacity="0.18" stroke={acc} strokeWidth="1.8" />
          <text x="210" y="108" fill={acc} fontWeight="600">Type 3: Regular</text>
          <text x="210" y="124" fill={acc} fontSize="9.5">DFA / NFA / Regex</text>
        </g>
      </svg>
    ),
  },

  cohen_suth: {
    caption: 'Fig — Cohen-Sutherland 4-bit TBRL outcodes: trivial accept if (C₁ | C₂) = 0; trivial reject if (C₁ & C₂) ≠ 0; otherwise clip against window edge',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="Cohen-Sutherland outcode grid">
        <g fontFamily={MONO} fontSize="11" textAnchor="middle">
          {[
            ['1001', '1000', '1010'],
            ['0001', '0000', '0010'],
            ['0101', '0100', '0110'],
          ].map((row, r) =>
            row.map((code, c) => (
              <g key={code}>
                <rect
                  x={75 + c * 90}
                  y={16 + r * 42}
                  width="90"
                  height="42"
                  fill={r === 1 && c === 1 ? acc : 'none'}
                  fillOpacity={r === 1 && c === 1 ? 0.16 : 0}
                  stroke={r === 1 && c === 1 ? acc : mut}
                  strokeWidth={r === 1 && c === 1 ? 2.2 : 1.2}
                />
                <text x={120 + c * 90} y={41 + r * 42} fill={r === 1 && c === 1 ? acc : ink} fontWeight={r === 1 && c === 1 ? '600' : '400'}>
                  {code}
                </text>
              </g>
            )),
          )}
          <text x="210" y="156" fill={mut} fontSize="10">Bit order: T (Top) · B (Bottom) · R (Right) · L (Left) — Window = 0000</text>
        </g>
      </svg>
    ),
  },

  proj_3d: {
    caption: 'Fig — Parallel vs Perspective projection: parallel projectors preserve parallelism; perspective projectors converge at COP giving foreshortening x_p = x·d/z',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Parallel vs Perspective 3D projection">
        <g fontFamily={MONO} fontSize="10">
          <text x="105" y="16" textAnchor="middle" fill={acc} fontWeight="600">Parallel Projection</text>
          <line x1="65" y1="30" x2="65" y2="128" stroke={ink} strokeWidth="2.2" />
          <rect x="135" y="52" width="38" height="48" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.6" />
          <g stroke={mut} strokeWidth="1.3" strokeDasharray="4 3">
            <line x1="65" y1="52" x2="135" y2="52" />
            <line x1="65" y1="100" x2="135" y2="100" />
          </g>
          <text x="105" y="146" textAnchor="middle" fill={mut}>COP at ∞ · Parallel stays parallel</text>

          <text x="315" y="16" textAnchor="middle" fill={warn} fontWeight="600">Perspective Projection</text>
          <circle cx="235" cy="76" r="4" fill={warn} />
          <text x="235" y="94" textAnchor="middle" fill={warn} fontSize="9">COP</text>
          <line x1="285" y1="30" x2="285" y2="128" stroke={ink} strokeWidth="2.2" />
          <rect x="350" y="42" width="38" height="68" fill={warn} fillOpacity="0.16" stroke={warn} strokeWidth="1.6" />
          <g stroke={warn} strokeWidth="1.3" strokeDasharray="4 3">
            <line x1="235" y1="76" x2="350" y2="42" />
            <line x1="235" y1="76" x2="350" y2="110" />
          </g>
          <text x="315" y="146" textAnchor="middle" fill={mut}>Finite COP · x_p = x·d/z</text>
        </g>
      </svg>
    ),
  },

  telecom_timeline: {
    caption: 'Fig — Evolution of telecommunication from copper telegraphy and electromechanical exchanges to optical fiber, digital SPC switching, and 5G all-IP wireless networks',
    render: () => (
      <svg viewBox="0 0 420 190" className="w-full max-w-[420px] h-auto" role="img" aria-label="Telecommunication historical timeline">
        <g fontFamily={MONO} fontSize="8.8">
          {/* Top row timeline (1830s -> 1960s) */}
          <line x1="26" y1="54" x2="394" y2="54" stroke={acc} strokeWidth="2" />
          <polygon points="394,50 402,54 394,58" fill={acc} />
          {[
            { x: 46, yr: '1830s–40s', lbl: 'Telegraph', sub: 'Morse' },
            { x: 126, yr: '1876', lbl: 'Telephone', sub: 'Bell' },
            { x: 206, yr: '1891', lbl: 'Strowger', sub: 'Auto Exch.' },
            { x: 286, yr: '1895–1901', lbl: 'Radio', sub: 'Marconi' },
            { x: 366, yr: '1960s', lbl: 'PCM & SPC', sub: 'T1 / Digital' },
          ].map((m) => (
            <g key={m.yr} textAnchor="middle">
              <circle cx={m.x} cy="54" r="4.5" fill={acc} />
              <line x1={m.x} y1="54" x2={m.x} y2="36" stroke={mut} strokeWidth="1" strokeDasharray="2 2" />
              <text x={m.x} y="24" fill={acc} fontWeight="600" fontSize="8.5">{m.yr}</text>
              <text x={m.x} y="70" fill={ink} fontWeight="600">{m.lbl}</text>
              <text x={m.x} y="82" fill={mut} fontSize="8">{m.sub}</text>
            </g>
          ))}

          {/* Connector from top row to bottom row */}
          <path d="M 398 54 L 408 54 L 408 134 L 22 134" fill="none" stroke={mut} strokeWidth="1.2" strokeDasharray="3 3" />

          {/* Bottom row timeline (1970s -> 2030) */}
          <line x1="26" y1="134" x2="394" y2="134" stroke={warn} strokeWidth="2" />
          <polygon points="394,130 402,134 394,138" fill={warn} />
          {[
            { x: 56, yr: '1970s–80s', lbl: 'Optical Fiber', sub: 'Low-loss' },
            { x: 148, yr: '1980s', lbl: '1G Cellular', sub: 'AMPS / FM' },
            { x: 242, yr: '1990s', lbl: '2G & Internet', sub: 'GSM / Packet' },
            { x: 344, yr: '2010s–30', lbl: '4G / 5G → 6G', sub: 'All-IP / AI' },
          ].map((m) => (
            <g key={m.yr} textAnchor="middle">
              <circle cx={m.x} cy="134" r="4.5" fill={warn} />
              <line x1={m.x} y1="134" x2={m.x} y2="116" stroke={mut} strokeWidth="1" strokeDasharray="2 2" />
              <text x={m.x} y="108" fill={warn} fontWeight="600" fontSize="8.5">{m.yr}</text>
              <text x={m.x} y="150" fill={ink} fontWeight="600">{m.lbl}</text>
              <text x={m.x} y="162" fill={mut} fontSize="8">{m.sub}</text>
            </g>
          ))}

          <text x="210" y="182" textAnchor="middle" fill={mut} fontSize="8.3">Analog Copper → Digital TDM/SPC → Optical Backbone → All-IP Wireless</text>
        </g>
      </svg>
    ),
  },

  mobile_gens: {
    caption: 'Fig — Evolution of mobile wireless generations (1G → 5G): progression from analog circuit-switched FDMA voice to digital TDMA/CDMA, mobile broadband, all-IP LTE, and 5G NR network slicing',
    render: () => (
      <svg viewBox="0 0 420 198" className="w-full max-w-[420px] h-auto" role="img" aria-label="Mobile wireless generations 1G to 5G comparison">
        <g fontFamily={MONO} fontSize="8.6">
          {[
            { x: 10, gen: '1G', yr: '1980s', core: 'Circuit', access: 'FDMA/FM', rate: 'Voice', h: 28, c: mut },
            { x: 92, gen: '2G/2.75G', yr: '1990s', core: 'CS + PS', access: 'TDMA/CDMA', rate: '384 kbps', h: 48, c: mut },
            { x: 174, gen: '3G/HSPA', yr: '2000s', core: 'CS + PS', access: 'W-CDMA', rate: '42 Mbps', h: 72, c: acc },
            { x: 256, gen: '4G LTE', yr: '2010s', core: 'All-IP', access: 'OFDMA', rate: '1 Gbps', h: 100, c: acc },
            { x: 338, gen: '5G NR', yr: '2020s', core: 'SBA/Slice', access: 'mmW+MIMO', rate: '20 Gbps', h: 128, c: warn },
          ].map((g) => (
            <g key={g.gen} textAnchor="middle">
              <rect
                x={g.x}
                y={144 - g.h}
                width="72"
                height={g.h}
                rx="4"
                fill={g.c}
                fillOpacity="0.18"
                stroke={g.c}
                strokeWidth="1.5"
              />
              <text x={g.x + 36} y={136 - g.h} fill={g.c} fontWeight="600" fontSize="9">{g.rate}</text>
              <text x={g.x + 36} y={158} fill={ink} fontWeight="600" fontSize="9.2">{g.gen}</text>
              <text x={g.x + 36} y={170} fill={mut} fontSize="8">{g.yr}</text>
              <text x={g.x + 36} y={181} fill={acc} fontSize="7.8">{g.access}</text>
              <text x={g.x + 36} y={192} fill={mut} fontSize="7.6">{g.core}</text>
            </g>
          ))}
          <line x1="8" y1="144" x2="412" y2="144" stroke={mut} strokeWidth="1.2" />
          <text x="210" y="13" textAnchor="middle" fill={mut} fontSize="8.4">Log-scale Peak Throughput · Access Tech · Core Domain</text>
        </g>
      </svg>
    ),
  },

  fading_map: {
    caption: 'Fig — Small-scale fading: 2×2 classification by delay spread (B_s vs B_c) and Doppler (T_s vs T_c), plus Rayleigh (NLOS, K=0) vs Rician (LOS, K>0) envelope PDFs',
    render: () => (
      <svg viewBox="0 0 420 185" className="w-full max-w-[420px] h-auto" role="img" aria-label="Small-scale fading matrix and Rayleigh vs Rician PDF">
        <g fontFamily={MONO} fontSize="9.5">
          {/* Left: 2x2 Fading Matrix */}
          <text x="112" y="16" textAnchor="middle" fill={acc} fontWeight="600" fontSize="10">2×2 Fading Matrix</text>
          <text x="86" y="32" textAnchor="middle" fill={mut} fontSize="8.5">B_s &lt; B_c (Flat)</text>
          <text x="166" y="32" textAnchor="middle" fill={mut} fontSize="8.5">B_s &gt; B_c (Sel.)</text>
          <text x="20" y="66" textAnchor="middle" fill={mut} fontSize="8.5" transform="rotate(-90 20 66)">T_s ≪ T_c</text>
          <text x="20" y="120" textAnchor="middle" fill={mut} fontSize="8.5" transform="rotate(-90 20 120)">T_s &gt; T_c</text>

          <rect x="46" y="38" width="80" height="50" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.3" />
          <text x="86" y="60" textAnchor="middle" fill={ink} fontWeight="600">Flat + Slow</text>
          <text x="86" y="74" textAnchor="middle" fill={mut} fontSize="8.5">Easiest case</text>

          <rect x="126" y="38" width="80" height="50" fill={warn} fillOpacity="0.12" stroke={mut} strokeWidth="1.2" />
          <text x="166" y="60" textAnchor="middle" fill={ink} fontWeight="600">Freq-Sel + Slow</text>
          <text x="166" y="74" textAnchor="middle" fill={warn} fontSize="8.5">ISI → EQ/OFDM</text>

          <rect x="46" y="88" width="80" height="50" fill={warn} fillOpacity="0.12" stroke={mut} strokeWidth="1.2" />
          <text x="86" y="110" textAnchor="middle" fill={ink} fontWeight="600">Flat + Fast</text>
          <text x="86" y="124" textAnchor="middle" fill={mut} fontSize="8.5">Doppler shift</text>

          <rect x="126" y="88" width="80" height="50" fill={warn} fillOpacity="0.22" stroke={warn} strokeWidth="1.4" />
          <text x="166" y="110" textAnchor="middle" fill={warn} fontWeight="600">Freq-Sel + Fast</text>
          <text x="166" y="124" textAnchor="middle" fill={warn} fontSize="8.5">Hardest channel</text>

          <text x="126" y="156" textAnchor="middle" fill={mut} fontSize="8.5">B_c ≈ 1/(5σ_τ)  ·  T_c ≈ 0.423/f_d</text>

          {/* Right: Rayleigh vs Rician PDF */}
          <text x="318" y="16" textAnchor="middle" fill={acc} fontWeight="600" fontSize="10">Envelope PDF p(r)</text>
          <Axes x0={238} y0={138} x1={404} y1={32} />
          {/* Rayleigh curve */}
          <path d="M 238 138 Q 262 52 288 86 T 348 134 L 394 138" fill="none" stroke={warn} strokeWidth="2.1" />
          {/* Rician curve */}
          <path d="M 238 138 Q 278 136 306 72 T 346 68 Q 368 128 398 138" fill="none" stroke={acc} strokeWidth="2.1" />
          <text x="278" y="54" fill={warn} fontWeight="600" fontSize="9">Rayleigh</text>
          <text x="278" y="65" fill={mut} fontSize="8">NLOS (K=0)</text>
          <text x="356" y="52" fill={acc} fontWeight="600" fontSize="9">Rician</text>
          <text x="356" y="63" fill={mut} fontSize="8">LOS (K&gt;0)</text>
          <text x="322" y="156" textAnchor="middle" fill={mut} fontSize="8.5">Envelope amplitude r →</text>
          <text x="210" y="176" textAnchor="middle" fill={mut} fontSize="8.5">Time dispersion (delay spread) &amp; time variation (Doppler) are independent</text>
        </g>
      </svg>
    ),
  },

  diversity_comb: {
    caption: 'Fig — Diversity combining schemes for M branches: SC picks the strongest branch; EGC co-phases equally; MRC co-phases and weights by amplitude/noise for optimal SNR',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="Diversity combining SC vs EGC vs MRC">
        <g fontFamily={MONO} fontSize="9.5">
          {/* 3 branch antennas on left */}
          {[36, 78, 120].map((y, idx) => (
            <g key={y}>
              <line x1="22" y1={y} x2="72" y2={y} stroke={ink} strokeWidth="1.5" />
              <polyline points={`14,${y - 8} 22,${y} 30,${y - 8}`} fill="none" stroke={acc} strokeWidth="1.4" />
              <text x="48" y={y - 6} textAnchor="middle" fill={mut} fontSize="8.5">{`h${idx + 1}, γ${idx + 1}`}</text>
              {/* Weight block */}
              <rect x="72" y={y - 13} width="56" height="26" rx="4" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.3" />
              <text x="100" y={y + 3} textAnchor="middle" fill={acc} fontWeight="600">{`w${idx + 1}`}</text>
              <line x1="128" y1={y} x2="174" y2="78" stroke={ink} strokeWidth="1.4" />
            </g>
          ))}
          {/* Summer */}
          <circle cx="188" cy="78" r="15" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.7" />
          <text x="188" y="83" textAnchor="middle" fill={acc} fontSize="14" fontWeight="600">Σ</text>
          <line x1="203" y1="78" x2="232" y2="78" stroke={ink} strokeWidth="1.6" />
          <polygon points="232,74 240,78 232,82" fill={ink} />

          {/* Right: 3 scheme comparison cards */}
          <rect x="246" y="14" width="162" height="36" rx="5" fill="var(--bg-surface)" stroke={mut} strokeWidth="1.2" />
          <text x="255" y="29" fill={ink} fontWeight="600">SC (Selection)</text>
          <text x="255" y="42" fill={mut} fontSize="8.5">Pick max γ_i · 1 RF chain</text>

          <rect x="246" y="58" width="162" height="36" rx="5" fill="var(--bg-surface)" stroke={warn} strokeWidth="1.3" />
          <text x="255" y="73" fill={warn} fontWeight="600">EGC (Equal Gain)</text>
          <text x="255" y="86" fill={mut} fontSize="8.5">w_i = e^(-jθ_i) · co-phase</text>

          <rect x="246" y="102" width="162" height="40" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.6" />
          <text x="255" y="118" fill={acc} fontWeight="600">MRC (Optimal)</text>
          <text x="255" y="132" fill={ink} fontSize="8.5">w_i ∝ a_i·e^(-jθ_i) · Σγ_i</text>

          <text x="210" y="158" textAnchor="middle" fill={acc} fontSize="9.5" fontWeight="600">Performance Ranking: MRC &gt; EGC &gt; SC</text>
        </g>
      </svg>
    ),
  },

  gsm_call_flow: {
    caption: 'Fig — GSM Mobile-Terminated Call Delivery: GMSC queries HLR, HLR fetches a temporary MSRN from the serving VLR/MSC, then GMSC routes the call and MSC pages the MS',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="GSM mobile-terminated call delivery flow">
        <g fontFamily={MONO} fontSize="9.5" textAnchor="middle">
          {/* Top nodes */}
          <rect x="14" y="18" width="66" height="34" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.4" />
          <text x="47" y="34" fill={ink} fontWeight="600">PSTN</text>
          <text x="47" y="46" fill={mut} fontSize="8">MSISDN</text>

          <rect x="104" y="18" width="70" height="34" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.6" />
          <text x="139" y="34" fill={acc} fontWeight="600">GMSC</text>
          <text x="139" y="46" fill={mut} fontSize="8">Gateway</text>

          <rect x="206" y="18" width="74" height="34" rx="5" fill={warn} fillOpacity="0.14" stroke={warn} strokeWidth="1.6" />
          <text x="243" y="34" fill={warn} fontWeight="600">HLR</text>
          <text x="243" y="46" fill={mut} fontSize="8">Home DB</text>

          <rect x="314" y="18" width="90" height="34" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.6" />
          <text x="359" y="34" fill={acc} fontWeight="600">MSC / VLR</text>
          <text x="359" y="46" fill={mut} fontSize="8">Serving</text>

          {/* Bottom radio nodes */}
          <rect x="206" y="112" width="74" height="34" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.4" />
          <text x="243" y="128" fill={ink} fontWeight="600">BSS</text>
          <text x="243" y="140" fill={mut} fontSize="8">BSC + BTS</text>

          <rect x="104" y="112" width="70" height="34" rx="5" fill={warn} fillOpacity="0.12" stroke={warn} strokeWidth="1.5" />
          <text x="139" y="128" fill={warn} fontWeight="600">MS</text>
          <text x="139" y="140" fill={mut} fontSize="8">ME + SIM</text>

          {/* Arrows */}
          <g strokeWidth="1.5" fill="none">
            {/* 1. PSTN -> GMSC */}
            <line x1="80" y1="35" x2="104" y2="35" stroke={ink} />
            {/* 2. GMSC <-> HLR */}
            <line x1="174" y1="28" x2="206" y2="28" stroke={warn} />
            <line x1="206" y1="42" x2="174" y2="42" stroke={acc} strokeDasharray="3 2" />
            {/* 3. HLR <-> VLR */}
            <line x1="280" y1="28" x2="314" y2="28" stroke={warn} />
            <line x1="314" y1="42" x2="280" y2="42" stroke={acc} strokeDasharray="3 2" />
            {/* 4. GMSC -> MSC voice route */}
            <path d="M 139 52 L 139 80 L 348 80 L 348 52" stroke={acc} strokeWidth="1.8" />
            {/* 5. MSC -> BSS -> MS */}
            <path d="M 359 52 L 359 129 L 280 129" stroke={ink} />
            <line x1="206" y1="129" x2="174" y2="129" stroke={warn} strokeDasharray="4 2" />
          </g>

          {/* Step labels */}
          <text x="92" y="28" fill={ink} fontSize="8">1</text>
          <text x="190" y="23" fill={warn} fontSize="8">2.SRI</text>
          <text x="297" y="23" fill={warn} fontSize="8">3.PRN</text>
          <text x="297" y="54" fill={acc} fontSize="8">4.MSRN</text>
          <text x="244" y="75" fill={acc} fontSize="8.5" fontWeight="600">5. Route call using MSRN</text>
          <text x="320" y="122" fill={ink} fontSize="8">6. Page (A)</text>
          <text x="190" y="122" fill={warn} fontSize="8">Um</text>
          <text x="210" y="166" fill={mut} fontSize="8.5">Interfaces: MS —(Um)— BTS —(Abis)— BSC —(A)— MSC/VLR —(D)— HLR</text>
        </g>
      </svg>
    ),
  },

  tst_switch: {
    caption: 'Fig — T-S-T digital telephone exchange: Time stages (RAM slot interchange) flank a Space stage (crosspoint matrix) for low-blocking, scalable TDM switching',
    render: () => (
      <svg viewBox="0 0 420 140" className="w-full max-w-[420px] h-auto" role="img" aria-label="T-S-T digital switching network">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          <rect x="38" y="30" width="84" height="62" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.6" />
          <text x="80" y="56" fill={acc} fontWeight="600">T-Stage</text>
          <text x="80" y="74" fill={mut} fontSize="9.5">TSI (RAM)</text>

          <rect x="168" y="30" width="84" height="62" rx="5" fill={warn} fillOpacity="0.14" stroke={warn} strokeWidth="1.6" />
          <text x="210" y="56" fill={warn} fontWeight="600">S-Stage</text>
          <text x="210" y="74" fill={mut} fontSize="9.5">Crossbar</text>

          <rect x="298" y="30" width="84" height="62" rx="5" fill={acc} fillOpacity="0.14" stroke={acc} strokeWidth="1.6" />
          <text x="340" y="56" fill={acc} fontWeight="600">T-Stage</text>
          <text x="340" y="74" fill={mut} fontSize="9.5">TSI (RAM)</text>

          <g stroke={ink} strokeWidth="1.6">
            <line x1="8" y1="61" x2="38" y2="61" />
            <line x1="122" y1="61" x2="168" y2="61" />
            <line x1="252" y1="61" x2="298" y2="61" />
            <line x1="382" y1="61" x2="412" y2="61" />
          </g>
          <text x="210" y="122" fill={mut} fontSize="10">Preferred over S-T-S: RAM time-stages are cheaper &amp; scale cleanly</text>
        </g>
      </svg>
    ),
  },

  mpls_shim: {
    caption: 'Fig — MPLS Layer-2.5 shim header (32 bits) inserted between L2 and L3: LER pushes label at ingress, LSRs swap labels in core, LER pops at egress',
    render: () => (
      <svg viewBox="0 0 420 145" className="w-full max-w-[420px] h-auto" role="img" aria-label="MPLS 32-bit shim header and forwarding">
        <g fontFamily={MONO} fontSize="10">
          <rect x="20" y="18" width="190" height="32" fill={acc} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <rect x="210" y="18" width="54" height="32" fill={warn} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <rect x="264" y="18" width="36" height="32" fill={mut} fillOpacity="0.18" stroke={ink} strokeWidth="1.5" />
          <rect x="300" y="18" width="100" height="32" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.5" />
          <text x="115" y="38" textAnchor="middle" fill={acc} fontWeight="600">Label (20 bits)</text>
          <text x="237" y="38" textAnchor="middle" fill={warn}>TC(3)</text>
          <text x="282" y="38" textAnchor="middle" fill={ink}>S(1)</text>
          <text x="350" y="38" textAnchor="middle" fill={ink}>TTL (8)</text>

          {[
            { x: 26, t: 'Ingress LER', sub: 'PUSH' },
            { x: 162, t: 'Core LSR', sub: 'SWAP' },
            { x: 298, t: 'Egress LER', sub: 'POP' },
          ].map((n) => (
            <g key={n.t}>
              <rect x={n.x} y="76" width="96" height="42" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.4" />
              <text x={n.x + 48} y="94" textAnchor="middle" fill={ink} fontWeight="600">{n.t}</text>
              <text x={n.x + 48} y="110" textAnchor="middle" fill={acc}>{n.sub}</text>
            </g>
          ))}
          <line x1="122" y1="97" x2="162" y2="97" stroke={acc} strokeWidth="1.8" />
          <line x1="258" y1="97" x2="298" y2="97" stroke={acc} strokeWidth="1.8" />
          <text x="210" y="138" textAnchor="middle" fill={mut} fontSize="9.5">L2 Header | MPLS Shim (4 B) | IPv4/IPv6 Packet</text>
        </g>
      </svg>
    ),
  },

  softswitch: {
    caption: 'Fig — Softswitch / NGN architecture decouples call control (MGC / Softswitch) from bearer transport (Media Gateway), linked by H.248 / MGCP',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Softswitch NGN architecture">
        <g fontFamily={MONO} fontSize="10" textAnchor="middle">
          <rect x="125" y="14" width="170" height="38" rx="5" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.7" />
          <text x="210" y="31" fill={acc} fontWeight="600">Softswitch (MGC)</text>
          <text x="210" y="45" fill={mut} fontSize="9">Call Control · SIP · Billing</text>

          <line x1="210" y1="52" x2="210" y2="88" stroke={warn} strokeWidth="1.8" strokeDasharray="4 2" />
          <text x="268" y="74" fill={warn} fontSize="9.5">MGCP / H.248</text>

          <rect x="18" y="90" width="90" height="40" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.4" />
          <text x="63" y="108" fill={ink} fontWeight="600">PSTN / TDM</text>
          <text x="63" y="122" fill={mut} fontSize="9">SS7 / E1</text>

          <rect x="145" y="90" width="130" height="40" rx="5" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.5" />
          <text x="210" y="108" fill={ink} fontWeight="600">Media Gateway</text>
          <text x="210" y="122" fill={mut} fontSize="9">TDM ↔ RTP/UDP</text>

          <rect x="312" y="90" width="90" height="40" rx="5" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.4" />
          <text x="357" y="108" fill={ink} fontWeight="600">IP / VoIP</text>
          <text x="357" y="122" fill={mut} fontSize="9">SIP / RTP</text>

          <line x1="108" y1="110" x2="145" y2="110" stroke={ink} strokeWidth="1.8" />
          <line x1="275" y1="110" x2="312" y2="110" stroke={ink} strokeWidth="1.8" />
        </g>
      </svg>
    ),
  },

  ipv4_header: {
    caption: 'Fig — IPv4 20-byte base header (five 32-bit rows, IHL = 5..15): TTL decrements and Header Checksum recomputes at every router; Fragment Offset counts in 8-byte units',
    render: () => (
      <svg viewBox="0 0 420 195" className="w-full max-w-[420px] h-auto" role="img" aria-label="IPv4 32-bit header layout">
        <g fontFamily={MONO} fontSize="9.2" textAnchor="middle">
          {/* Bit ruler */}
          <text x="20" y="14" fill={mut} fontSize="8">0</text>
          <text x="115" y="14" fill={mut} fontSize="8">8</text>
          <text x="210" y="14" fill={mut} fontSize="8">16</text>
          <text x="305" y="14" fill={mut} fontSize="8">24</text>
          <text x="400" y="14" fill={mut} fontSize="8">31</text>

          {/* Row 1: Ver(4) IHL(4) DSCP/ECN(8) Total Length(16) */}
          <rect x="20" y="20" width="48" height="28" fill={acc} fillOpacity="0.14" stroke={ink} strokeWidth="1.2" />
          <text x="44" y="38" fill={acc} fontWeight="600">Ver(4)</text>
          <rect x="68" y="20" width="47" height="28" fill={acc} fillOpacity="0.22" stroke={ink} strokeWidth="1.2" />
          <text x="91" y="38" fill={acc} fontWeight="600">IHL(4)</text>
          <rect x="115" y="20" width="95" height="28" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.2" />
          <text x="162" y="38" fill={ink}>DSCP(6)+ECN(2)</text>
          <rect x="210" y="20" width="190" height="28" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.2" />
          <text x="305" y="38" fill={ink}>Total Length (16 bits)</text>

          {/* Row 2: Identification(16) Flags(3) Fragment Offset(13) */}
          <rect x="20" y="48" width="190" height="28" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.2" />
          <text x="115" y="66" fill={ink}>Identification (16 bits)</text>
          <rect x="210" y="48" width="52" height="28" fill={warn} fillOpacity="0.16" stroke={ink} strokeWidth="1.2" />
          <text x="236" y="66" fill={warn} fontWeight="600">DF/MF</text>
          <rect x="262" y="48" width="138" height="28" fill={warn} fillOpacity="0.10" stroke={ink} strokeWidth="1.2" />
          <text x="331" y="66" fill={ink}>Frag Offset (13b, ×8 B)</text>

          {/* Row 3: TTL(8) Protocol(8) Header Checksum(16) */}
          <rect x="20" y="76" width="95" height="28" fill={warn} fillOpacity="0.18" stroke={ink} strokeWidth="1.2" />
          <text x="67" y="94" fill={warn} fontWeight="600">TTL (8)</text>
          <rect x="115" y="76" width="95" height="28" fill={acc} fillOpacity="0.12" stroke={ink} strokeWidth="1.2" />
          <text x="162" y="94" fill={ink}>Protocol (8)</text>
          <rect x="210" y="76" width="190" height="28" fill={warn} fillOpacity="0.18" stroke={ink} strokeWidth="1.2" />
          <text x="305" y="94" fill={warn} fontWeight="600">Header Checksum (16b, hdr only)</text>

          {/* Row 4 & 5: Src & Dst IP */}
          <rect x="20" y="104" width="380" height="26" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.2" />
          <text x="210" y="121" fill={ink}>Source IPv4 Address (32 bits)</text>
          <rect x="20" y="130" width="380" height="26" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.2" />
          <text x="210" y="147" fill={ink}>Destination IPv4 Address (32 bits)</text>

          {/* Options row */}
          <rect x="20" y="156" width="380" height="22" fill="none" stroke={mut} strokeWidth="1.1" strokeDasharray="4 3" />
          <text x="210" y="171" fill={mut} fontSize="8.8">Options + Padding (0–40 B when IHL &gt; 5)</text>
          <text x="210" y="191" fill={mut} fontSize="8.5">Header = IHL × 4 bytes (20–60 B)  ·  Protocol: ICMP=1, TCP=6, UDP=17</text>
        </g>
      </svg>
    ),
  },

  sip_call_flow: {
    caption: 'Fig — SIP session setup and teardown: SIP (UDP/TCP 5060) negotiates SDP offer/answer, then voice flows directly over UDP + RTP between endpoints',
    render: () => (
      <svg viewBox="0 0 420 198" className="w-full max-w-[420px] h-auto" role="img" aria-label="SIP and RTP call flow ladder diagram">
        <g fontFamily={MONO} fontSize="9.2">
          {/* Endpoints */}
          <rect x="26" y="10" width="90" height="24" rx="4" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.4" />
          <text x="71" y="26" textAnchor="middle" fill={acc} fontWeight="600">Caller (UAC)</text>
          <rect x="304" y="10" width="90" height="24" rx="4" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.4" />
          <text x="349" y="26" textAnchor="middle" fill={acc} fontWeight="600">Callee (UAS)</text>

          {/* Lifelines */}
          <line x1="71" y1="34" x2="71" y2="188" stroke={mut} strokeWidth="1.3" strokeDasharray="4 3" />
          <line x1="349" y1="34" x2="349" y2="188" stroke={mut} strokeWidth="1.3" strokeDasharray="4 3" />

          {/* Messages */}
          {[
            { y: 52, dir: 'r', text: 'INVITE (SDP offer)', c: acc },
            { y: 72, dir: 'l', text: '100 Trying / 180 Ringing', c: mut },
            { y: 92, dir: 'l', text: '200 OK (SDP answer)', c: acc },
            { y: 112, dir: 'r', text: 'ACK', c: acc },
          ].map((m) => (
            <g key={m.text}>
              <line x1="74" y1={m.y} x2="346" y2={m.y} stroke={m.c} strokeWidth="1.5" />
              {m.dir === 'r' ? (
                <polygon points={`346,${m.y - 3.5} 352,${m.y} 346,${m.y + 3.5}`} fill={m.c} />
              ) : (
                <polygon points={`74,${m.y - 3.5} 68,${m.y} 74,${m.y + 3.5}`} fill={m.c} />
              )}
              <text x="210" y={m.y - 4} textAnchor="middle" fill={m.c} fontWeight="600">{m.text}</text>
            </g>
          ))}

          {/* RTP media band */}
          <rect x="86" y="122" width="248" height="22" rx="4" fill={warn} fillOpacity="0.18" stroke={warn} strokeWidth="1.5" />
          <text x="210" y="137" textAnchor="middle" fill={warn} fontWeight="600">⇄  Bidirectional RTP / UDP Voice Media  ⇄</text>

          {/* Teardown */}
          <line x1="74" y1="160" x2="346" y2="160" stroke={ink} strokeWidth="1.4" />
          <polygon points="346,156.5 352,160 346,163.5" fill={ink} />
          <text x="210" y="156" textAnchor="middle" fill={ink} fontWeight="600">BYE</text>

          <line x1="74" y1="180" x2="346" y2="180" stroke={ink} strokeWidth="1.4" />
          <polygon points="74,176.5 68,180 74,183.5" fill={ink} />
          <text x="210" y="176" textAnchor="middle" fill={ink}>200 OK (session closed)</text>
        </g>
      </svg>
    ),
  },

  adsl_spectrum: {
    caption: 'Fig — ADSL / ADSL2+ frequency allocation over copper twisted pair: POTS (0–4 kHz) is separated by a splitter; DMT divides data into 4.3125 kHz tones with adaptive QAM',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="ADSL DMT frequency spectrum">
        <g fontFamily={MONO} fontSize="9.2">
          <Axes x0={24} y0={114} x1={404} y1={20} />

          {/* POTS 0-4 kHz */}
          <rect x="26" y="64" width="32" height="50" fill={mut} fillOpacity="0.24" stroke={ink} strokeWidth="1.3" />
          <text x="42" y="88" textAnchor="middle" fill={ink} fontWeight="600" fontSize="8.5">POTS</text>
          <text x="42" y="100" textAnchor="middle" fill={mut} fontSize="7.5">0–4k</text>

          {/* Guard */}
          <text x="69" y="106" textAnchor="middle" fill={mut} fontSize="7.5">guard</text>

          {/* Upstream 25-138 kHz */}
          <rect x="82" y="54" width="66" height="60" fill={warn} fillOpacity="0.20" stroke={warn} strokeWidth="1.4" />
          <text x="115" y="78" textAnchor="middle" fill={warn} fontWeight="600">Upstream</text>
          <text x="115" y="92" textAnchor="middle" fill={mut} fontSize="8">25–138 kHz</text>
          <text x="115" y="104" textAnchor="middle" fill={mut} fontSize="7.5">tones 6–31</text>

          {/* Downstream ADSL 138 kHz - 1.104 MHz */}
          <rect x="152" y="34" width="144" height="80" fill={acc} fillOpacity="0.18" stroke={acc} strokeWidth="1.5" />
          <text x="224" y="60" textAnchor="middle" fill={acc} fontWeight="600">ADSL Downstream</text>
          <text x="224" y="76" textAnchor="middle" fill={ink} fontSize="8.5">138 kHz – 1.104 MHz</text>
          <text x="224" y="90" textAnchor="middle" fill={mut} fontSize="8">tones 32–255 (Δf=4.3125 kHz)</text>
          {/* Mini DMT tone ticks */}
          {[164, 174, 184, 194, 204, 214, 224, 234, 244, 254, 264, 274, 284].map((x) => (
            <line key={x} x1={x} y1="100" x2={x} y2="114" stroke={acc} strokeWidth="1" opacity="0.65" />
          ))}

          {/* ADSL2+ extension 1.104 - 2.208 MHz */}
          <rect x="296" y="48" width="98" height="66" fill={acc} fillOpacity="0.08" stroke={acc} strokeWidth="1.3" strokeDasharray="4 3" />
          <text x="345" y="74" textAnchor="middle" fill={acc} fontWeight="600">ADSL2+ Ext.</text>
          <text x="345" y="88" textAnchor="middle" fill={mut} fontSize="8">up to 2.208 MHz</text>
          <text x="345" y="100" textAnchor="middle" fill={mut} fontSize="8">(512 tones)</text>

          {/* Axis ticks */}
          <text x="26" y="128" fill={mut} fontSize="8">0</text>
          <text x="82" y="128" fill={mut} fontSize="8">25k</text>
          <text x="148" y="128" fill={mut} fontSize="8">138k</text>
          <text x="282" y="128" fill={mut} fontSize="8">1.104M</text>
          <text x="372" y="128" fill={mut} fontSize="8">2.208M</text>
          <text x="210" y="146" textAnchor="middle" fill={mut} fontSize="8.8">Frequency →  (DMT symbol rate = 4000 sym/s · Adaptive QAM 0–15 bits/tone)</text>
        </g>
      </svg>
    ),
  },

  draw_lettering: {
    caption: 'Fig — ISO 3098 single-stroke Gothic lettering: Vertical (90°) Type B proportions (top) and Inclined (75°) lettering (bottom)',
    render: () => (
      <svg viewBox="0 0 420 258" className="w-full max-w-[420px] h-auto" role="img" aria-label="ISO 3098 engineering lettering proportions">
        <g fontFamily={MONO}>
          {/* Row 1: Vertical (90 deg) — Type B */}
          <text x="20" y="18" fontSize="11" fill={acc} fontWeight="600">1. Vertical (90°) — Type B (d = h/10)</text>

          {/* Guidelines row 1 */}
          <line x1="48" y1="34" x2="352" y2="34" stroke={mut} strokeWidth="0.9" strokeDasharray="4 3" />
          <line x1="48" y1="52" x2="352" y2="52" stroke={mut} strokeWidth="0.9" strokeDasharray="4 3" />
          <line x1="48" y1="94" x2="352" y2="94" stroke={ink} strokeWidth="1.3" />

          {/* Vertical letters: A  b  E (generous horizontal spacing) */}
          <g stroke={ink} strokeWidth="3" fill="none" strokeLinecap="round" strokeLinejoin="round">
            {/* A */}
            <polyline points="84,94 104,34 124,94" />
            <line x1="91" y1="74" x2="117" y2="74" />
            {/* b */}
            <line x1="168" y1="34" x2="168" y2="94" />
            <path d="M 168 54 C 198 50, 202 94, 168 92" />
            {/* E */}
            <line x1="242" y1="34" x2="242" y2="94" />
            <line x1="242" y1="34" x2="274" y2="34" />
            <line x1="242" y1="63" x2="268" y2="63" />
            <line x1="242" y1="94" x2="276" y2="94" />
          </g>

          {/* Dimension callouts: h (left), c = 0.7h (right), a = 0.2h (gap) */}
          <g stroke={acc} strokeWidth="1.2">
            <line x1="36" y1="34" x2="36" y2="94" />
            <line x1="32" y1="34" x2="40" y2="34" />
            <line x1="32" y1="94" x2="40" y2="94" />
            <line x1="324" y1="52" x2="324" y2="94" />
            <line x1="320" y1="52" x2="328" y2="52" />
            <line x1="320" y1="94" x2="328" y2="94" />
            <line x1="124" y1="103" x2="168" y2="103" />
            <line x1="124" y1="99" x2="124" y2="107" />
            <line x1="168" y1="99" x2="168" y2="107" />
          </g>
          <text x="20" y="68" fontSize="11" fill={acc} fontWeight="600">h</text>
          <text x="334" y="77" fontSize="10" fill={acc} fontWeight="600">c = 0.7h</text>
          <text x="146" y="116" textAnchor="middle" fontSize="9.5" fill={mut}>a = 0.2h (gap)</text>

          {/* Divider */}
          <line x1="20" y1="128" x2="400" y2="128" stroke={mut} strokeWidth="0.7" opacity="0.4" />

          {/* Row 2: Inclined (75 deg) */}
          <text x="20" y="146" fontSize="11" fill={warn} fontWeight="600">2. Inclined (75° forward slant)</text>

          {/* Guidelines row 2 */}
          <line x1="48" y1="162" x2="352" y2="162" stroke={mut} strokeWidth="0.9" strokeDasharray="4 3" />
          <line x1="48" y1="220" x2="352" y2="220" stroke={ink} strokeWidth="1.3" />

          {/* 75 deg slant guide + angle arc (cleanly separated to the left) */}
          <line x1="78" y1="220" x2="94" y2="162" stroke={warn} strokeWidth="1.3" strokeDasharray="4 2" />
          <path d="M 106 220 A 28 28 0 0 0 85 193" fill="none" stroke={warn} strokeWidth="1.3" />
          <text x="108" y="207" fontSize="10.5" fill={warn} fontWeight="600">75°</text>

          {/* Slanted letters: N  E  C (wide horizontal spacing) */}
          <g stroke={ink} strokeWidth="3" fill="none" strokeLinecap="round" strokeLinejoin="round">
            {/* N */}
            <polyline points="154,220 170,162 192,220 208,162" />
            {/* E */}
            <line x1="236" y1="220" x2="252" y2="162" />
            <line x1="252" y1="162" x2="282" y2="162" />
            <line x1="244" y1="191" x2="270" y2="191" />
            <line x1="236" y1="220" x2="268" y2="220" />
            {/* C */}
            <path d="M 334 170 C 314 156, 296 178, 294 202 C 292 222, 314 226, 326 212" />
          </g>

          {/* Summary footer */}
          <text x="210" y="241" textAnchor="middle" fontSize="9.5" fill={mut}>Type A: d = h/14 (narrow)  ·  Type B: d = h/10 (preferred)</text>
          <text x="210" y="254" textAnchor="middle" fontSize="9.5" fill={mut}>Heights h (mm): 2.5, 3.5, 5, 7, 10, 14, 20  (√2 ratio)</text>
        </g>
      </svg>
    ),
  },

  draw_pencils: {
    caption: 'Fig — Drawing pencil hardness scale (9H hardest to 9B softest): Medium grades (3H–B) form the technical drafting core; conical vs chisel tips',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="Drawing pencil hardness scale and point shapes">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Group brackets */}
          <rect x="14" y="28" width="96" height="30" rx="4" fill={mut} fillOpacity="0.14" stroke={mut} strokeWidth="1.2" />
          <text x="62" y="20" fontSize="9.5" fill={mut} fontWeight="600">HARD (9H–4H)</text>
          <text x="62" y="47" fontSize="9.5" fill={mut}>9H · 6H · 4H</text>

          <rect x="116" y="28" width="188" height="30" rx="4" fill={acc} fillOpacity="0.16" stroke={acc} strokeWidth="1.8" />
          <text x="210" y="20" fontSize="9.5" fill={acc} fontWeight="600">MEDIUM — DRAFTING CORE (3H–B)</text>
          <text x="210" y="47" fontSize="9.5" fill={ink} fontWeight="600">3H · 2H · H · F · HB · B</text>

          <rect x="310" y="28" width="96" height="30" rx="4" fill={warn} fillOpacity="0.14" stroke={warn} strokeWidth="1.2" />
          <text x="358" y="20" fontSize="9.5" fill={warn} fontWeight="600">SOFT (2B–9B)</text>
          <text x="358" y="47" fontSize="9.5" fill={warn}>2B · 4B · 9B</text>

          {/* Scale arrow */}
          <line x1="18" y1="70" x2="402" y2="70" stroke={ink} strokeWidth="1.3" />
          <text x="68" y="84" fontSize="9" fill={mut}>← Lighter / More Clay</text>
          <text x="348" y="84" fontSize="9" fill={warn}>Darker / More Graphite →</text>

          {/* Drafting usage callouts */}
          <g fontSize="9" textAnchor="start">
            <rect x="16" y="96" width="246" height="58" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
            <text x="24" y="111" fill={acc} fontWeight="600">3H/4H:</text>
            <text x="64" y="111" fill={ink}>Construction &amp; guide lines</text>
            <text x="24" y="125" fill={acc} fontWeight="600">2H:</text>
            <text x="64" y="125" fill={ink}>Dimension, center, hidden, hatch</text>
            <text x="24" y="139" fill={acc} fontWeight="600">HB/H:</text>
            <text x="64" y="139" fill={ink}>Visible outlines, lettering, arrows</text>
            <text x="24" y="151" fill={warn} fontWeight="600">B/2B:</text>
            <text x="64" y="151" fill={ink}>Borders &amp; freehand sketching</text>
          </g>

          {/* Conical vs Chisel tips */}
          <g>
            <rect x="274" y="96" width="132" height="58" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
            <text x="340" y="109" fontSize="9" fill={ink} fontWeight="600">Lead Point Shapes</text>
            {/* Conical */}
            <polygon points="286,120 318,120 330,126 318,132 286,132" fill={acc} fillOpacity="0.2" stroke={ink} strokeWidth="1.2" />
            <polygon points="318,120 330,126 318,132" fill={ink} />
            <text x="366" y="129" fontSize="8.5" fill={mut}>Conical</text>
            {/* Chisel */}
            <polygon points="286,138 318,138 330,141 330,147 318,150 286,150" fill={warn} fillOpacity="0.2" stroke={ink} strokeWidth="1.2" />
            <polygon points="318,138 330,141 330,147 318,150" fill={ink} />
            <text x="366" y="147" fontSize="8.5" fill={mut}>Chisel</text>
          </g>
        </g>
      </svg>
    ),
  },

  draw_lines: {
    caption: 'Fig — ISO 128 Alphabet of Lines (Thick : Thin = 2 : 1) and Line Precedence: Visible (A) > Hidden (E/F) > Cutting Plane (H) > Center (G)',
    render: () => (
      <svg viewBox="0 0 420 220" className="w-full max-w-[420px] h-auto" role="img" aria-label="ISO 128 engineering drawing line types">
        <g fontFamily={MONO} fontSize="9.5">
          {/* A Continuous Thick */}
          <text x="12" y="20" fill={acc} fontWeight="600">A</text>
          <line x1="30" y1="16" x2="175" y2="16" stroke={ink} strokeWidth="2.8" />
          <text x="186" y="20" fill={ink}>Continuous thick — Visible outlines</text>

          {/* B Continuous Thin */}
          <text x="12" y="42" fill={acc} fontWeight="600">B</text>
          <line x1="30" y1="38" x2="175" y2="38" stroke={ink} strokeWidth="1.1" />
          <text x="186" y="42" fill={ink}>Continuous thin — Dim/ext/hatching</text>

          {/* C Freehand wavy */}
          <text x="12" y="64" fill={acc} fontWeight="600">C</text>
          <path d="M 30 60 Q 42 54, 54 60 T 78 60 T 102 60 T 126 60 T 150 60 T 175 60" fill="none" stroke={ink} strokeWidth="1.1" />
          <text x="186" y="64" fill={ink}>Thin freehand — Short break line</text>

          {/* D Zigzag */}
          <text x="12" y="86" fill={acc} fontWeight="600">D</text>
          <polyline points="30,82 78,82 83,75 91,89 96,82 175,82" fill="none" stroke={ink} strokeWidth="1.1" />
          <text x="186" y="86" fill={ink}>Thin zigzag — Long break line</text>

          {/* E/F Dashed */}
          <text x="12" y="108" fill={acc} fontWeight="600">E/F</text>
          <line x1="34" y1="104" x2="175" y2="104" stroke={ink} strokeWidth="1.7" strokeDasharray="7 4" />
          <text x="186" y="108" fill={ink}>Dashed — Hidden edges &amp; outlines</text>

          {/* G Chain Thin */}
          <text x="12" y="130" fill={acc} fontWeight="600">G</text>
          <line x1="30" y1="126" x2="175" y2="126" stroke={ink} strokeWidth="1.1" strokeDasharray="16 4 3 4" />
          <text x="186" y="130" fill={ink}>Chain thin — Center &amp; symmetry</text>

          {/* H Cutting Plane */}
          <text x="12" y="152" fill={warn} fontWeight="600">H</text>
          <line x1="30" y1="148" x2="50" y2="148" stroke={warn} strokeWidth="2.8" />
          <line x1="54" y1="148" x2="151" y2="148" stroke={warn} strokeWidth="1.1" strokeDasharray="14 4 3 4" />
          <line x1="155" y1="148" x2="175" y2="148" stroke={warn} strokeWidth="2.8" />
          <text x="186" y="152" fill={warn}>Chain thick-ended — Cutting plane</text>

          {/* J Chain Thick */}
          <text x="12" y="174" fill={acc} fontWeight="600">J</text>
          <line x1="30" y1="170" x2="175" y2="170" stroke={ink} strokeWidth="2.5" strokeDasharray="14 4 3 4" />
          <text x="186" y="174" fill={ink}>Chain thick — Special surface req.</text>

          {/* K Chain Double-Dashed */}
          <text x="12" y="196" fill={acc} fontWeight="600">K</text>
          <line x1="30" y1="192" x2="175" y2="192" stroke={ink} strokeWidth="1.1" strokeDasharray="14 3 3 3 3 3" />
          <text x="186" y="196" fill={ink}>Double-dash — Adjacent / extreme</text>

          <text x="210" y="214" textAnchor="middle" fill={mut} fontSize="9">Precedence: Visible (A) &gt; Hidden (E/F) &gt; Cutting Plane (H) &gt; Center (G)</text>
        </g>
      </svg>
    ),
  },

  draw_dimensioning: {
    caption: 'Fig — ISO 129 dimensioning: (left) 1–2 mm gap, 2–3 mm overhang, 3:1 closed arrowheads; (right) Aligned vs Unidirectional systems',
    render: () => (
      <svg viewBox="0 0 420 175" className="w-full max-w-[420px] h-auto" role="img" aria-label="Dimensioning anatomy and Aligned vs Unidirectional systems">
        <g fontFamily={MONO}>
          {/* Left: Anatomy */}
          <text x="102" y="16" textAnchor="middle" fontSize="10" fill={acc} fontWeight="600">Dimension Anatomy</text>
          <rect x="44" y="72" width="116" height="58" fill={acc} fillOpacity="0.1" stroke={ink} strokeWidth="2" />
          <circle cx="102" cy="101" r="14" fill="none" stroke={ink} strokeWidth="1.5" />

          {/* Extension lines with 2mm gap & 3mm overhang */}
          <line x1="44" y1="66" x2="44" y2="34" stroke={mut} strokeWidth="1.1" />
          <line x1="160" y1="66" x2="160" y2="34" stroke={mut} strokeWidth="1.1" />
          {/* Dimension line + 3:1 filled arrows */}
          <line x1="44" y1="42" x2="160" y2="42" stroke={acc} strokeWidth="1.2" />
          <polygon points="44,42 54,39 54,45" fill={acc} />
          <polygon points="160,42 150,39 150,45" fill={acc} />
          <text x="102" y="37" textAnchor="middle" fontSize="10" fill={ink} fontWeight="600">60</text>

          {/* Leader at 45 deg */}
          <polyline points="112,91 140,63 184,63" fill="none" stroke={warn} strokeWidth="1.2" />
          <polygon points="112,91 121,87 116,82" fill={warn} />
          <text x="164" y="59" textAnchor="middle" fontSize="9.5" fill={warn}>∅20</text>

          <text x="102" y="148" textAnchor="middle" fontSize="8.8" fill={mut}>Gap 1–2 mm · Overhang 2–3 mm</text>
          <text x="102" y="162" textAnchor="middle" fontSize="8.8" fill={mut}>Arrowhead L:W = 3:1 · Leader 45°</text>

          {/* Divider */}
          <line x1="210" y1="12" x2="210" y2="166" stroke={mut} strokeWidth="0.9" strokeDasharray="3 3" />

          {/* Right Top: Aligned */}
          <text x="315" y="16" textAnchor="middle" fontSize="10" fill={acc} fontWeight="600">Aligned vs Unidirectional</text>
          <rect x="242" y="42" width="52" height="44" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <line x1="242" y1="32" x2="294" y2="32" stroke={acc} strokeWidth="1.1" />
          <text x="268" y="29" textAnchor="middle" fontSize="9" fill={ink}>40</text>
          <line x1="230" y1="42" x2="230" y2="86" stroke={acc} strokeWidth="1.1" />
          <text x="226" y="64" textAnchor="middle" fontSize="9" fill={ink} transform="rotate(-90 226 64)">30</text>
          <text x="266" y="102" textAnchor="middle" fontSize="9" fill={acc} fontWeight="600">Aligned</text>
          <text x="266" y="114" textAnchor="middle" fontSize="8.2" fill={mut}>Read bottom/right</text>

          {/* Right Bottom/Side: Unidirectional */}
          <rect x="342" y="42" width="52" height="44" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <line x1="342" y1="32" x2="358" y2="32" stroke={warn} strokeWidth="1.1" />
          <line x1="378" y1="32" x2="394" y2="32" stroke={warn} strokeWidth="1.1" />
          <text x="368" y="35" textAnchor="middle" fontSize="9" fill={ink}>40</text>
          <line x1="328" y1="42" x2="328" y2="57" stroke={warn} strokeWidth="1.1" />
          <line x1="328" y1="71" x2="328" y2="86" stroke={warn} strokeWidth="1.1" />
          <text x="328" y="67" textAnchor="middle" fontSize="9" fill={ink}>30</text>
          <text x="366" y="102" textAnchor="middle" fontSize="9" fill={warn} fontWeight="600">Unidirectional</text>
          <text x="366" y="114" textAnchor="middle" fontSize="8.2" fill={mut}>All horizontal</text>

          {/* Chain vs Parallel note */}
          <rect x="224" y="126" width="184" height="38" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
          <text x="316" y="141" textAnchor="middle" fontSize="8.8" fill={ink}>Chain: end-to-end (errors add)</text>
          <text x="316" y="155" textAnchor="middle" fontSize="8.8" fill={acc}>Parallel: common datum (accurate)</text>
        </g>
      </svg>
    ),
  },

  proj_taxonomy: {
    caption: 'Fig — Complete classification of engineering projections: Parallel (center at ∞) vs Perspective (finite Station Point)',
    render: () => (
      <svg viewBox="0 0 420 185" className="w-full max-w-[420px] h-auto" role="img" aria-label="Classification tree of engineering projections">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Root */}
          <rect x="135" y="8" width="150" height="24" rx="4" fill={acc} fillOpacity="0.18" stroke={acc} strokeWidth="1.6" />
          <text x="210" y="24" fontSize="10" fill={acc} fontWeight="600">PROJECTIONS</text>

          {/* Level 1 lines */}
          <polyline points="210,32 210,44 125,44 125,54" fill="none" stroke={ink} strokeWidth="1.3" />
          <polyline points="210,44 340,44 340,54" fill="none" stroke={ink} strokeWidth="1.3" />

          {/* Parallel vs Perspective */}
          <rect x="55" y="54" width="140" height="24" rx="4" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.4" />
          <text x="125" y="70" fontSize="9.5" fill={ink} fontWeight="600">Parallel (CoP at ∞)</text>

          <rect x="268" y="54" width="142" height="24" rx="4" fill="var(--bg-surface)" stroke={warn} strokeWidth="1.4" />
          <text x="339" y="70" fontSize="9.5" fill={warn} fontWeight="600">Perspective (Finite)</text>

          {/* Level 2 lines */}
          <polyline points="125,78 125,90 74,90 74,100" fill="none" stroke={ink} strokeWidth="1.2" />
          <polyline points="125,90 202,90 202,100" fill="none" stroke={ink} strokeWidth="1.2" />
          <line x1="339" y1="78" x2="339" y2="100" stroke={warn} strokeWidth="1.2" />

          {/* Orthographic, Oblique, Perspective types */}
          <rect x="14" y="100" width="120" height="24" rx="4" fill={acc} fillOpacity="0.12" stroke={acc} strokeWidth="1.3" />
          <text x="74" y="116" fontSize="9.2" fill={acc} fontWeight="600">Orthographic (⊥)</text>

          <rect x="146" y="100" width="112" height="24" rx="4" fill={acc} fillOpacity="0.12" stroke={ink} strokeWidth="1.3" />
          <text x="202" y="116" fontSize="9.2" fill={ink} fontWeight="600">Oblique (≠ 90°)</text>

          <rect x="272" y="100" width="136" height="68" rx="4" fill={warn} fillOpacity="0.1" stroke={warn} strokeWidth="1.2" />
          <text x="340" y="117" fontSize="9" fill={ink}>• 1-Point (Parallel)</text>
          <text x="340" y="135" fontSize="9" fill={ink}>• 2-Point (Angular)</text>
          <text x="340" y="153" fontSize="9" fill={ink}>• 3-Point (Oblique)</text>

          {/* Level 3 under Orthographic & Oblique */}
          <line x1="42" y1="124" x2="42" y2="136" stroke={acc} strokeWidth="1.1" />
          <line x1="106" y1="124" x2="106" y2="136" stroke={acc} strokeWidth="1.1" />
          <line x1="202" y1="124" x2="202" y2="136" stroke={ink} strokeWidth="1.1" />

          <rect x="8" y="136" width="66" height="40" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
          <text x="41" y="151" fontSize="8.3" fill={acc} fontWeight="600">Multi-view</text>
          <text x="41" y="164" fontSize="8" fill={mut}>1st / 3rd</text>

          <rect x="78" y="136" width="66" height="40" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
          <text x="111" y="151" fontSize="8.3" fill={acc} fontWeight="600">Axonometric</text>
          <text x="111" y="164" fontSize="8" fill={mut}>Iso/Di/Tri</text>

          <rect x="150" y="136" width="108" height="40" rx="4" fill="var(--bg-surface)" stroke={mut} strokeWidth="1" />
          <text x="204" y="151" fontSize="8.3" fill={ink}>Cavalier (1:1)</text>
          <text x="204" y="164" fontSize="8.3" fill={mut}>Cabinet (1:2)</text>
        </g>
      </svg>
    ),
  },

  proj_axonometric: {
    caption: 'Fig — Axonometric projections compared: Isometric (all 3 axes 120°, scale 0.816), Dimetric (2 equal angles/scales), Trimetric (all 3 distinct)',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Isometric, Dimetric, and Trimetric projection axes">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Isometric */}
          <text x="70" y="18" fontSize="10" fill={acc} fontWeight="600">Isometric</text>
          <g stroke={ink} strokeWidth="1.7" fill="none">
            <line x1="70" y1="84" x2="70" y2="36" stroke={acc} />
            <line x1="70" y1="84" x2="112" y2="108" stroke={acc} />
            <line x1="70" y1="84" x2="28" y2="108" stroke={acc} />
          </g>
          <line x1="22" y1="84" x2="118" y2="84" stroke={mut} strokeWidth="0.9" strokeDasharray="3 2" />
          <text x="48" y="64" fontSize="8.5" fill={mut}>120°</text>
          <text x="92" y="64" fontSize="8.5" fill={mut}>120°</text>
          <text x="70" y="106" fontSize="8.5" fill={mut}>120°</text>
          <text x="70" y="132" fontSize="8.8" fill={ink}>30° / 30° axes</text>
          <text x="70" y="146" fontSize="8.5" fill={acc}>Scale: 0.816 (all 3)</text>

          {/* Dimetric */}
          <text x="210" y="18" fontSize="10" fill={ink} fontWeight="600">Dimetric</text>
          <g stroke={ink} strokeWidth="1.7" fill="none">
            <line x1="210" y1="84" x2="210" y2="36" />
            <line x1="210" y1="84" x2="256" y2="98" />
            <line x1="210" y1="84" x2="164" y2="98" />
          </g>
          <line x1="158" y1="84" x2="262" y2="84" stroke={mut} strokeWidth="0.9" strokeDasharray="3 2" />
          <text x="186" y="64" fontSize="8.5" fill={mut}>105°</text>
          <text x="234" y="64" fontSize="8.5" fill={mut}>105°</text>
          <text x="210" y="108" fontSize="8.5" fill={mut}>150°</text>
          <text x="210" y="132" fontSize="8.8" fill={ink}>2 equal angles</text>
          <text x="210" y="146" fontSize="8.5" fill={mut}>2 equal scales</text>

          {/* Trimetric */}
          <text x="350" y="18" fontSize="10" fill={warn} fontWeight="600">Trimetric</text>
          <g stroke={warn} strokeWidth="1.7" fill="none">
            <line x1="350" y1="84" x2="350" y2="36" />
            <line x1="350" y1="84" x2="394" y2="96" />
            <line x1="350" y1="84" x2="318" y2="114" />
          </g>
          <line x1="306" y1="84" x2="398" y2="84" stroke={mut} strokeWidth="0.9" strokeDasharray="3 2" />
          <text x="330" y="64" fontSize="8.5" fill={mut}>135°</text>
          <text x="372" y="64" fontSize="8.5" fill={mut}>105°</text>
          <text x="354" y="110" fontSize="8.5" fill={mut}>120°</text>
          <text x="350" y="132" fontSize="8.8" fill={ink}>3 unequal angles</text>
          <text x="350" y="146" fontSize="8.5" fill={warn}>3 distinct scales</text>
        </g>
      </svg>
    ),
  },

  proj_oblique: {
    caption: 'Fig — Oblique projection keeps the front face in true shape (circles stay true circles!): Cavalier uses full depth (1:1), Cabinet uses half depth (1:2)',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="Cavalier vs Cabinet oblique projection">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Cavalier */}
          <text x="105" y="18" fontSize="10" fill={warn} fontWeight="600">Cavalier (Depth 1 : 1)</text>
          <polygon points="48,64 114,64 152,32 86,32" fill={warn} fillOpacity="0.12" stroke={ink} strokeWidth="1.5" />
          <polygon points="114,64 152,32 152,98 114,130" fill={warn} fillOpacity="0.06" stroke={ink} strokeWidth="1.5" />
          <rect x="48" y="64" width="66" height="66" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
          <circle cx="81" cy="97" r="18" fill="none" stroke={acc} strokeWidth="1.5" />
          <text x="81" y="100" fontSize="8" fill={acc}>True</text>
          <text x="148" y="118" fontSize="9" fill={warn} fontWeight="600">L (45°)</text>
          <text x="105" y="147" fontSize="8.5" fill={mut}>Projectors at 45° · looks stretched</text>

          {/* Cabinet */}
          <text x="315" y="18" fontSize="10" fill={acc} fontWeight="600">Cabinet (Depth 1 : 2)</text>
          <polygon points="264,64 330,64 352,46 286,46" fill={acc} fillOpacity="0.16" stroke={ink} strokeWidth="1.5" />
          <polygon points="330,64 352,46 352,112 330,130" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.5" />
          <rect x="264" y="64" width="66" height="66" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.8" />
          <circle cx="297" cy="97" r="18" fill="none" stroke={acc} strokeWidth="1.5" />
          <text x="297" y="100" fontSize="8" fill={acc}>True</text>
          <text x="366" y="118" fontSize="9" fill={acc} fontWeight="600">0.5L</text>
          <text x="315" y="147" fontSize="8.5" fill={mut}>Projectors at 63.4° · realistic</text>
        </g>
      </svg>
    ),
  },

  proj_perspective: {
    caption: 'Fig — Perspective (central) projection: parallel receding lines converge to Vanishing Points (VP) on the Horizon Line (HL)',
    render: () => (
      <svg viewBox="0 0 420 155" className="w-full max-w-[420px] h-auto" role="img" aria-label="1-point, 2-point, and 3-point perspective">
        <g fontFamily={MONO} textAnchor="middle">
          {/* 1-Point */}
          <text x="70" y="16" fontSize="9.5" fill={acc} fontWeight="600">1-Point</text>
          <line x1="12" y1="48" x2="128" y2="48" stroke={mut} strokeWidth="1" strokeDasharray="3 2" />
          <circle cx="70" cy="48" r="3" fill={warn} />
          <text x="70" y="41" fontSize="8.5" fill={warn}>VP</text>
          <g stroke={mut} strokeWidth="0.9" strokeDasharray="2 2">
            <line x1="34" y1="84" x2="70" y2="48" />
            <line x1="88" y1="84" x2="70" y2="48" />
            <line x1="88" y1="124" x2="70" y2="48" />
          </g>
          <polygon points="34,84 88,84 80,68 48,68" fill={acc} fillOpacity="0.14" stroke={ink} strokeWidth="1.4" />
          <polygon points="88,84 88,124 80,98 80,68" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.4" />
          <rect x="34" y="84" width="54" height="40" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.6" />
          <text x="70" y="146" fontSize="8.3" fill={mut}>1 face ∥ PP</text>

          {/* 2-Point */}
          <text x="210" y="16" fontSize="9.5" fill={acc} fontWeight="600">2-Point</text>
          <line x1="146" y1="48" x2="274" y2="48" stroke={mut} strokeWidth="1" strokeDasharray="3 2" />
          <circle cx="152" cy="48" r="3" fill={warn} />
          <circle cx="268" cy="48" r="3" fill={warn} />
          <text x="155" y="41" fontSize="8" fill={warn}>VP₁</text>
          <text x="264" y="41" fontSize="8" fill={warn}>VP₂</text>
          <g stroke={mut} strokeWidth="0.8" strokeDasharray="2 2">
            <line x1="210" y1="82" x2="152" y2="48" />
            <line x1="210" y1="122" x2="152" y2="48" />
            <line x1="210" y1="82" x2="268" y2="48" />
            <line x1="210" y1="122" x2="268" y2="48" />
          </g>
          <polygon points="210,82 182,66 210,56 238,66" fill={acc} fillOpacity="0.15" stroke={ink} strokeWidth="1.4" />
          <polygon points="210,82 182,66 182,99 210,122" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <polygon points="210,82 238,66 238,99 210,122" fill={acc} fillOpacity="0.08" stroke={ink} strokeWidth="1.5" />
          <text x="210" y="146" fontSize="8.3" fill={mut}>Verticals ∥ PP</text>

          {/* 3-Point */}
          <text x="350" y="16" fontSize="9.5" fill={warn} fontWeight="600">3-Point</text>
          <line x1="290" y1="44" x2="412" y2="44" stroke={mut} strokeWidth="1" strokeDasharray="3 2" />
          <circle cx="296" cy="44" r="3" fill={warn} />
          <circle cx="404" cy="44" r="3" fill={warn} />
          <circle cx="350" cy="134" r="3" fill={warn} />
          <text x="300" y="37" fontSize="8" fill={warn}>VP₁</text>
          <text x="400" y="37" fontSize="8" fill={warn}>VP₂</text>
          <text x="366" y="137" fontSize="8" fill={warn}>VP₃</text>
          <g stroke={mut} strokeWidth="0.8" strokeDasharray="2 2">
            <line x1="350" y1="74" x2="350" y2="134" />
            <line x1="324" y1="62" x2="350" y2="134" />
            <line x1="376" y1="62" x2="350" y2="134" />
          </g>
          <polygon points="350,74 324,62 350,52 376,62" fill={warn} fillOpacity="0.16" stroke={ink} strokeWidth="1.4" />
          <polygon points="350,74 324,62 334,94 350,108" fill="var(--bg-surface)" stroke={ink} strokeWidth="1.5" />
          <polygon points="350,74 376,62 366,94 350,108" fill={warn} fillOpacity="0.08" stroke={ink} strokeWidth="1.5" />
          <text x="350" y="149" fontSize="8.3" fill={mut}>No edge ∥ PP</text>
        </g>
      </svg>
    ),
  },

  ortho_proj: {
    caption: 'Fig — Orthographic projection symbols: First-Angle (Europe/Nepal/ISO: Top view below Front) vs Third-Angle (USA: Top view above Front)',
    render: () => (
      <svg viewBox="0 0 420 140" className="w-full max-w-[420px] h-auto" role="img" aria-label="First-angle vs Third-angle projection symbols">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          <text x="105" y="18" fill={acc} fontWeight="600">First-Angle (ISO / Nepal)</text>
          <polygon points="35,52 95,40 95,96 35,84" fill={acc} fillOpacity="0.14" stroke={ink} strokeWidth="1.6" />
          <circle cx="148" cy="68" r="28" fill="none" stroke={ink} strokeWidth="1.6" />
          <circle cx="148" cy="68" r="14" fill="none" stroke={acc} strokeWidth="1.6" />
          <line x1="24" y1="68" x2="184" y2="68" stroke={mut} strokeWidth="1" strokeDasharray="6 3 2 3" />
          <text x="105" y="122" fill={mut} fontSize="9.5">Object between Observer &amp; Plane</text>

          <text x="315" y="18" fill={warn} fontWeight="600">Third-Angle (USA)</text>
          <circle cx="268" cy="68" r="28" fill="none" stroke={ink} strokeWidth="1.6" />
          <circle cx="268" cy="68" r="14" fill="none" stroke={warn} strokeWidth="1.6" />
          <polygon points="322,52 382,40 382,96 322,84" fill={warn} fillOpacity="0.14" stroke={ink} strokeWidth="1.6" />
          <line x1="232" y1="68" x2="394" y2="68" stroke={mut} strokeWidth="1" strokeDasharray="6 3 2 3" />
          <text x="315" y="122" fill={mut} fontSize="9.5">Plane between Observer &amp; Object</text>
        </g>
      </svg>
    ),
  },

  econ_cfd: {
    caption: 'Fig — Cash Flow Diagram (CFD) convention: upward arrows = receipts/inflows (+), downward arrows = disbursements/outflows (−) at period ends',
    render: () => (
      <svg viewBox="0 0 430 156" className="w-full max-w-[430px] h-auto" role="img" aria-label="Cash Flow Diagram conventions">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Timeline */}
          <line x1="36" y1="84" x2="394" y2="84" stroke={ink} strokeWidth="1.8" />
          {[0, 1, 2, 3, 4, 5].map((t) => {
            const x = 56 + t * 62;
            return (
              <g key={t}>
                <line x1={x} y1="80" x2={x} y2="88" stroke={ink} strokeWidth="1.4" />
                <text x={x} y="100" fontSize="9.5" fill={mut}>{t}</text>
              </g>
            );
          })}
          <text x="408" y="87" fontSize="9" fill={mut}>t (yr)</text>

          {/* Initial Investment P (downward at t=0) */}
          <line x1="56" y1="84" x2="56" y2="134" stroke={warn} strokeWidth="2.2" />
          <polygon points="56,140 51,130 61,130" fill={warn} />
          <text x="56" y="151" fontSize="9.5" fill={warn} fontWeight="600">−P (Outflow)</text>

          {/* Annual inflows A (upward at t=1..4) */}
          {[1, 2, 3, 4].map((t) => {
            const x = 56 + t * 62;
            return (
              <g key={t}>
                <line x1={x} y1="84" x2={x} y2="42" stroke={acc} strokeWidth="2" />
                <polygon points={`${x},36 ${x - 4.5},45 ${x + 4.5},45`} fill={acc} />
              </g>
            );
          })}
          <text x="211" y="28" fontSize="9.5" fill={acc} fontWeight="600">+A (Annual Receipts / Inflows)</text>

          {/* Salvage + final inflow at t=5 */}
          <line x1="366" y1="84" x2="366" y2="24" stroke={acc} strokeWidth="2.2" />
          <polygon points="366,18 361.5,27 370.5,27" fill={acc} />
          <text x="366" y="13" fontSize="9" fill={acc} fontWeight="600">+A + S</text>

          {/* Mid-life O&M overhaul at t=3 */}
          <line x1="242" y1="84" x2="242" y2="116" stroke={warn} strokeWidth="1.8" />
          <polygon points="242,122 238,113 246,113" fill={warn} />
          <text x="242" y="133" fontSize="8.8" fill={warn}>−O&amp;M</text>

          {/* Legend */}
          <text x="225" y="151" fontSize="8.5" fill={mut}>End-of-period convention: t = 0 is Today (Present)</text>
        </g>
      </svg>
    ),
  },

  econ_cashflows: {
    caption: 'Fig — Standard Cash Flow Patterns: (1) Single Payment P↔F, (2) Equal Series A, (3) Arithmetic Gradient G, (4) Geometric Gradient g%',
    render: () => (
      <svg viewBox="0 0 430 198" className="w-full max-w-[430px] h-auto" role="img" aria-label="Four standard cash flow patterns">
        <g fontFamily={MONO} textAnchor="middle">
          {/* Panel 1: Single Payment */}
          <rect x="6" y="6" width="204" height="88" rx="6" fill="var(--bg-surface)" stroke={mut} strokeOpacity="0.35" strokeWidth="1" />
          <text x="108" y="21" fontSize="9.5" fill={acc} fontWeight="600">1. Single Payment (F/P, P/F)</text>
          <line x1="24" y1="62" x2="192" y2="62" stroke={ink} strokeWidth="1.4" />
          <line x1="42" y1="62" x2="42" y2="83" stroke={warn} strokeWidth="2" />
          <polygon points="42,88 38.5,81 45.5,81" fill={warn} />
          <text x="58" y="84" fontSize="9" fill={warn}>P</text>
          <line x1="172" y1="62" x2="172" y2="33" stroke={acc} strokeWidth="2" />
          <polygon points="172,28 168.5,35 175.5,35" fill={acc} />
          <text x="184" y="42" fontSize="9" fill={acc}>F</text>
          <text x="42" y="56" fontSize="8" fill={mut}>0</text>
          <text x="172" y="73" fontSize="8" fill={mut}>n</text>

          {/* Panel 2: Equal Payment Series */}
          <rect x="220" y="6" width="204" height="88" rx="6" fill="var(--bg-surface)" stroke={mut} strokeOpacity="0.35" strokeWidth="1" />
          <text x="322" y="21" fontSize="9.5" fill={acc} fontWeight="600">2. Equal Series (A/P, P/A, F/A, A/F)</text>
          <line x1="238" y1="68" x2="406" y2="68" stroke={ink} strokeWidth="1.4" />
          {[0, 1, 2, 3, 4].map((t) => {
            const x = 252 + t * 34;
            return (
              <g key={t}>
                <text x={x} y="80" fontSize="8" fill={mut}>{t === 4 ? 'n' : t}</text>
                {t > 0 && (
                  <>
                    <line x1={x} y1="68" x2={x} y2="40" stroke={acc} strokeWidth="1.8" />
                    <polygon points={`${x},35 ${x - 3.5},42 ${x + 3.5},42`} fill={acc} />
                  </>
                )}
              </g>
            );
          })}
          <text x="338" y="32" fontSize="8.8" fill={acc}>A (uniform)</text>

          {/* Panel 3: Arithmetic Gradient */}
          <rect x="6" y="104" width="204" height="88" rx="6" fill="var(--bg-surface)" stroke={mut} strokeOpacity="0.35" strokeWidth="1" />
          <text x="108" y="119" fontSize="9.5" fill={warn} fontWeight="600">3. Arithmetic Gradient (+G/yr)</text>
          <line x1="24" y1="168" x2="192" y2="168" stroke={ink} strokeWidth="1.4" />
          {[0, 1, 2, 3, 4].map((t) => {
            const x = 38 + t * 34;
            const h = t <= 1 ? 0 : (t - 1) * 12;
            return (
              <g key={t}>
                <text x={x} y="180" fontSize="8" fill={mut}>{t}</text>
                {h > 0 && (
                  <>
                    <line x1={x} y1="168" x2={x} y2={168 - h} stroke={warn} strokeWidth="1.8" />
                    <polygon points={`${x},${163 - h} ${x - 3.5},${170 - h} ${x + 3.5},${170 - h}`} fill={warn} />
                  </>
                )}
              </g>
            );
          })}
          <text x="72" y="162" fontSize="7.8" fill={mut}>0</text>
          <text x="106" y="149" fontSize="7.8" fill={warn}>G</text>
          <text x="140" y="137" fontSize="7.8" fill={warn}>2G</text>
          <text x="174" y="125" fontSize="7.8" fill={warn}>3G</text>

          {/* Panel 4: Geometric Gradient */}
          <rect x="220" y="104" width="204" height="88" rx="6" fill="var(--bg-surface)" stroke={mut} strokeOpacity="0.35" strokeWidth="1" />
          <text x="322" y="119" fontSize="9.5" fill={warn} fontWeight="600">4. Geometric Gradient (×(1+g))</text>
          <line x1="238" y1="168" x2="406" y2="168" stroke={ink} strokeWidth="1.4" />
          {[1, 2, 3, 4].map((t) => {
            const x = 252 + t * 34;
            const h = Math.round(12 * Math.pow(1.45, t - 1));
            return (
              <g key={t}>
                <text x={x} y="180" fontSize="8" fill={mut}>{t}</text>
                <line x1={x} y1="168" x2={x} y2={168 - h} stroke={warn} strokeWidth="1.8" />
                <polygon points={`${x},${163 - h} ${x - 3.5},${170 - h} ${x + 3.5},${170 - h}`} fill={warn} />
              </g>
            );
          })}
          <text x="252" y="180" fontSize="8" fill={mut}>0</text>
          <text x="286" y="150" fontSize="7.8" fill={warn}>A₁</text>
          <text x="388" y="124" fontSize="7.5" fill={warn}>A₁(1+g)³</text>
        </g>
      </svg>
    ),
  },

  econ_payback: {
    caption: 'Fig — Simple vs Discounted Payback Period: discounting pushes breakeven later; both ignore cash flows after payback',
    render: () => (
      <svg viewBox="0 0 430 156" className="w-full max-w-[430px] h-auto" role="img" aria-label="Simple vs Discounted Payback Period graph">
        <g fontFamily={MONO}>
          {/* Axes */}
          <line x1="56" y1="16" x2="56" y2="138" stroke={ink} strokeWidth="1.4" />
          <line x1="56" y1="78" x2="404" y2="78" stroke={ink} strokeWidth="1.4" />
          <text x="48" y="81" fontSize="9" fill={mut} textAnchor="end">0</text>
          <text x="48" y="130" fontSize="9" fill={warn} textAnchor="end">−C₀</text>
          <text x="48" y="28" fontSize="9" fill={acc} textAnchor="end">+CF</text>
          <text x="408" y="81" fontSize="8.8" fill={mut}>t (yr)</text>

          {/* Simple Payback Curve (straighter, faster) */}
          <polyline points="56,128 136,101 216,74 296,47 376,22" fill="none" stroke={acc} strokeWidth="2.2" />
          {/* Discounted Payback Curve (curved, slower) */}
          <polyline points="56,128 136,106 216,89 296,74 376,62" fill="none" stroke={warn} strokeWidth="2" strokeDasharray="5 3" />

          {/* Crossing points */}
          <circle cx="204" cy="78" r="4" fill={acc} />
          <line x1="204" y1="78" x2="204" y2="136" stroke={acc} strokeWidth="1" strokeDasharray="2 2" />
          <text x="204" y="149" fontSize="9" fill={acc} textAnchor="middle" fontWeight="600">Simple Nₚ</text>

          <circle cx="274" cy="78" r="4" fill={warn} />
          <line x1="274" y1="78" x2="274" y2="136" stroke={warn} strokeWidth="1" strokeDasharray="2 2" />
          <text x="284" y="149" fontSize="9" fill={warn} textAnchor="middle" fontWeight="600">Discounted N_dp</text>

          {/* Labels */}
          <text x="336" y="28" fontSize="9" fill={acc} fontWeight="600">Simple (i = 0)</text>
          <text x="336" y="56" fontSize="9" fill={warn} fontWeight="600">Discounted (i = MARR)</text>
          <text x="348" y="106" fontSize="8.3" fill={mut} textAnchor="middle">Post-payback profits</text>
          <text x="348" y="117" fontSize="8.3" fill={mut} textAnchor="middle">(ignored by payback)</text>
        </g>
      </svg>
    ),
  },

  econ_equiv_worth: {
    caption: 'Fig — Equivalent Worth Methods: PW collapses all cash flows to t = 0, FW to t = n, and AW spreads them uniformly; all three always agree',
    render: () => (
      <svg viewBox="0 0 430 144" className="w-full max-w-[430px] h-auto" role="img" aria-label="PW, FW, and AW equivalence">
        <g fontFamily={MONO} textAnchor="middle">
          {/* PW */}
          <rect x="10" y="10" width="128" height="122" rx="6" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.5" />
          <text x="74" y="28" fontSize="10" fill={acc} fontWeight="600">PW (t = 0)</text>
          <line x1="24" y1="84" x2="124" y2="84" stroke={ink} strokeWidth="1.4" />
          <line x1="34" y1="84" x2="34" y2="46" stroke={acc} strokeWidth="2.6" />
          <polygon points="34,40 29.5,48 38.5,48" fill={acc} />
          <text x="34" y="96" fontSize="8.5" fill={mut}>0</text>
          <text x="116" y="96" fontSize="8.5" fill={mut}>n</text>
          <text x="74" y="114" fontSize="8.5" fill={ink}>Accept: PW ≥ 0</text>
          <text x="74" y="126" fontSize="8" fill={mut}>Base reference</text>

          {/* FW */}
          <rect x="151" y="10" width="128" height="122" rx="6" fill="var(--bg-surface)" stroke={warn} strokeWidth="1.5" />
          <text x="215" y="28" fontSize="10" fill={warn} fontWeight="600">FW (t = n)</text>
          <line x1="165" y1="84" x2="265" y2="84" stroke={ink} strokeWidth="1.4" />
          <line x1="255" y1="84" x2="255" y2="42" stroke={warn} strokeWidth="2.6" />
          <polygon points="255,36 250.5,44 259.5,44" fill={warn} />
          <text x="173" y="96" fontSize="8.5" fill={mut}>0</text>
          <text x="255" y="96" fontSize="8.5" fill={mut}>n</text>
          <text x="215" y="114" fontSize="8.5" fill={ink}>FW = PW(F/P,i,n)</text>
          <text x="215" y="126" fontSize="8" fill={mut}>Accept: FW ≥ 0</text>

          {/* AW */}
          <rect x="292" y="10" width="128" height="122" rx="6" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.5" />
          <text x="356" y="28" fontSize="10" fill={acc} fontWeight="600">AW (1 … n)</text>
          <line x1="306" y1="84" x2="406" y2="84" stroke={ink} strokeWidth="1.4" />
          {[1, 2, 3, 4].map((t) => {
            const x = 310 + t * 22;
            return (
              <g key={t}>
                <line x1={x} y1="84" x2={x} y2="56" stroke={acc} strokeWidth="2" />
                <polygon points={`${x},51 ${x - 3.5},58 ${x + 3.5},58`} fill={acc} />
              </g>
            );
          })}
          <text x="312" y="96" fontSize="8.5" fill={mut}>0</text>
          <text x="398" y="96" fontSize="8.5" fill={mut}>n</text>
          <text x="356" y="114" fontSize="8.5" fill={ink}>AW = PW(A/P,i,n)</text>
          <text x="356" y="126" fontSize="8" fill={mut}>Best for unequal lives!</text>
        </g>
      </svg>
    ),
  },

  econ_irr_profile: {
    caption: 'Fig — NPV vs Interest Rate (i) profile: IRR is the x-intercept (NPV = 0); accept when MARR < IRR, interpolate between i₁ (PW > 0) and i₂ (PW < 0)',
    render: () => (
      <svg viewBox="0 0 430 162" className="w-full max-w-[430px] h-auto" role="img" aria-label="NPV vs discount rate IRR profile">
        <g fontFamily={MONO}>
          {/* Axes */}
          <line x1="60" y1="14" x2="60" y2="146" stroke={ink} strokeWidth="1.4" />
          <line x1="60" y1="92" x2="404" y2="92" stroke={ink} strokeWidth="1.4" />
          <text x="52" y="24" fontSize="9" fill={acc} textAnchor="end">+PW</text>
          <text x="52" y="95" fontSize="9" fill={mut} textAnchor="end">0</text>
          <text x="52" y="142" fontSize="9" fill={warn} textAnchor="end">−PW</text>
          <text x="412" y="95" fontSize="9" fill={mut}>i (%)</text>

          {/* Accept / Reject shading along x-axis */}
          <rect x="60" y="18" width="174" height="74" fill={acc} fillOpacity="0.06" />
          <rect x="234" y="92" width="160" height="50" fill={warn} fillOpacity="0.06" />

          {/* Convex NPV curve */}
          <path d="M 60,24 Q 150,52 234,92 T 394,138" fill="none" stroke={acc} strokeWidth="2.4" />

          {/* Interpolation chord i1 -> i2 */}
          <circle cx="192" cy="73" r="3.5" fill={ink} />
          <circle cx="274" cy="109" r="3.5" fill={ink} />
          <line x1="192" y1="73" x2="274" y2="109" stroke={warn} strokeWidth="1.3" strokeDasharray="3 2" />
          <text x="184" y="66" fontSize="8.5" fill={ink} textAnchor="end">(i₁, PW₁&gt;0)</text>
          <text x="282" y="114" fontSize="8.5" fill={ink}>(i₂, PW₂&lt;0)</text>

          {/* IRR point */}
          <circle cx="234" cy="92" r="4.5" fill={warn} />
          <text x="234" y="83" fontSize="9.5" fill={warn} fontWeight="600" textAnchor="middle">IRR (i*)</text>

          {/* MARR marker */}
          <line x1="138" y1="92" x2="138" y2="52" stroke={acc} strokeWidth="1.2" strokeDasharray="3 2" />
          <circle cx="138" cy="52" r="3.5" fill={acc} />
          <text x="138" y="106" fontSize="9" fill={acc} textAnchor="middle" fontWeight="600">MARR</text>

          {/* Region labels */}
          <text x="128" y="34" fontSize="9" fill={acc} textAnchor="middle" fontWeight="600">ACCEPT (MARR &lt; IRR)</text>
          <text x="328" y="134" fontSize="9" fill={warn} textAnchor="middle" fontWeight="600">REJECT (MARR &gt; IRR)</text>
        </g>
      </svg>
    ),
  },

  cpm_network: {
    caption: 'Fig — CPM network: Critical Path (A → B → D, 13 days, Total Float = 0) is the LONGEST duration path; parallel path A → C → D (9 days) has 4 days of float',
    render: () => (
      <svg viewBox="0 0 420 150" className="w-full max-w-[420px] h-auto" role="img" aria-label="CPM Critical Path network">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          <rect x="18" y="54" width="66" height="36" rx="5" fill={warn} fillOpacity="0.18" stroke={warn} strokeWidth="2" />
          <text x="51" y="70" fill={warn} fontWeight="600">A (3d)</text>
          <text x="51" y="84" fill={mut} fontSize="9">TF=0</text>

          <rect x="158" y="16" width="84" height="36" rx="5" fill={warn} fillOpacity="0.18" stroke={warn} strokeWidth="2" />
          <text x="200" y="32" fill={warn} fontWeight="600">B (6d)</text>
          <text x="200" y="46" fill={mut} fontSize="9">TF=0</text>

          <rect x="158" y="92" width="84" height="36" rx="5" fill="var(--bg-surface)" stroke={acc} strokeWidth="1.5" />
          <text x="200" y="108" fill={acc}>C (2d)</text>
          <text x="200" y="122" fill={mut} fontSize="9">TF=4d</text>

          <rect x="318" y="54" width="80" height="36" rx="5" fill={warn} fillOpacity="0.18" stroke={warn} strokeWidth="2" />
          <text x="358" y="70" fill={warn} fontWeight="600">D (4d)</text>
          <text x="358" y="84" fill={mut} fontSize="9">TF=0</text>

          <g strokeWidth="2" fill="none">
            <line x1="84" y1="64" x2="158" y2="34" stroke={warn} />
            <line x1="242" y1="34" x2="318" y2="64" stroke={warn} />
            <line x1="84" y1="80" x2="158" y2="110" stroke={acc} strokeDasharray="4 3" />
            <line x1="242" y1="110" x2="318" y2="80" stroke={acc} strokeDasharray="4 3" />
          </g>
          <text x="210" y="144" fill={warn} fontSize="10">Critical Path: A → B → D = 3 + 6 + 4 = 13 days</text>
        </g>
      </svg>
    ),
  },

  ohs_hierarchy: {
    caption: 'Fig — OHS Hierarchy of Controls: always start at the top (Elimination) and treat PPE strictly as the last line of defense',
    render: () => (
      <svg viewBox="0 0 420 165" className="w-full max-w-[420px] h-auto" role="img" aria-label="OHS Hierarchy of Controls">
        <g fontFamily={MONO} fontSize="10.5" textAnchor="middle">
          {[
            { y: 12, w: 320, t: '1. Elimination (remove hazard)', c: acc, op: 0.24 },
            { y: 40, w: 270, t: '2. Substitution (safer alternative)', c: acc, op: 0.18 },
            { y: 68, w: 220, t: '3. Engineering Controls (guards)', c: acc, op: 0.12 },
            { y: 96, w: 170, t: '4. Administrative (SOPs)', c: warn, op: 0.14 },
            { y: 124, w: 120, t: '5. PPE (last)', c: warn, op: 0.22 },
          ].map((l) => (
            <g key={l.t}>
              <rect x={210 - l.w / 2} y={l.y} width={l.w} height="24" rx="4" fill={l.c} fillOpacity={l.op} stroke={l.c} strokeWidth="1.4" />
              <text x="210" y={l.y + 16} fill={ink} fontWeight="600" fontSize="10">{l.t}</text>
            </g>
          ))}
          <text x="210" y="160" fill={mut} fontSize="9.5">Most Effective (Top)  →  Least Effective / Last Resort (Bottom)</text>
        </g>
      </svg>
    ),
  },
};
