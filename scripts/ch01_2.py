import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

S = [
 sec("Why we need network theorems", [
  r"Kirchhoff's laws always work, but for a circuit with many sources and loops they give many simultaneous equations. **Network theorems** are shortcuts that exploit one property — *linearity* — to turn a big circuit into a small one. Every theorem in this section assumes the network is made of linear elements (R, L, C, linear dependent sources) and independent sources. Diodes and transistors in their non-linear region are excluded.",
  r"The big ideas are: (1) a circuit with several sources is the *sum* of circuits with one source each (superposition); (2) a circuit seen from two terminals is just a source plus one resistor (Thevenin/Norton); (3) a load extracts the most power when it matches the source (maximum power transfer).",
 ]),
 sec("Superposition theorem", [
  r"**Statement.** In a linear bilateral network with several independent sources, the voltage across (or current through) any element equals the algebraic sum of the voltages (or currents) produced by *each source acting alone*, with all the other independent sources set to zero.",
  r"**Why it works.** Writing KVL/KCL for a linear network gives linear equations, $\mathbf{R}\,\mathbf{i} = \mathbf{v}_s$. A linear system's response to a sum of inputs is the sum of its responses: if $\mathbf{v}_s = \mathbf{v}_1 + \mathbf{v}_2$, then $\mathbf{i} = \mathbf{i}_1 + \mathbf{i}_2$.",
  r"**Procedure.** (1) Keep one independent source; replace every other *voltage* source by a **short circuit** and every *current* source by an **open circuit**. (2) Solve for the desired quantity. (3) Repeat for each source. (4) Add the results with their signs. Dependent sources are never turned off — they stay in every sub-circuit.",
  r"**Power is not superposable.** Because $P = I^2R$ is quadratic, $P \neq P_1 + P_2$. Find the total current first by superposition, then compute $I^2R$.",
 ], diagram="superposition",
    analogy="Two people push a trolley from opposite sides. The net motion is what you get by adding the motion each push would cause alone — but the *energy* spent is not the sum of the two energies taken separately."),
 sec("Thevenin's theorem", [
  r"**Statement.** Any linear two-terminal network can be replaced, as seen from its terminals, by a single voltage source $V_{th}$ in series with a resistance $R_{th}$.",
  r"**Derivation.** Connect a variable load. Since the network is linear, the terminal voltage is a straight line in the load current: $V_{ab} = V_{oc} - R_{th}I$. At $I = 0$ the terminals are open, so the intercept is the open-circuit voltage; at $V_{ab}=0$ the terminals are shorted and $I = I_{sc} = V_{oc}/R_{th}$. Therefore",
  r"$$V_{th} = V_{oc},\qquad R_{th} = \frac{V_{oc}}{I_{sc}} \tag{1.20}$$",
  r"**Procedure.** (1) Remove the load and mark terminals $a$–$b$. (2) Compute $V_{oc}$. (3) Deactivate independent sources (short V, open I) and find the resistance looking into $a$–$b$; or divide $V_{oc}$ by $I_{sc}$. If dependent sources are present, apply a test source $V_t$ and find $R_{th} = V_t/I_t$. (4) Draw $V_{th}$ in series with $R_{th}$ and reconnect the load: $I_L = V_{th}/(R_{th}+R_L)$.",
 ], diagram="thevenin"),
 sec("Norton's theorem and source transformation", [
  r"**Norton's theorem** is the dual: the network is equivalent to a current source $I_N = I_{sc}$ in parallel with $R_N = R_{th}$. The two equivalents are interchangeable:",
  r"$$I_N = \frac{V_{th}}{R_{th}},\qquad R_N = R_{th} \tag{1.21}$$",
  r"This also gives **source transformation**: a voltage source $E$ in series with $R$ is equivalent to a current source $E/R$ in parallel with $R$. Use it to merge parallel branches or collapse series ones while reducing a circuit step by step. The sources are equivalent *at the terminals only* — the internal power dissipation differs (an open circuit dissipates $0$ in the Thevenin form but $I_N^2R_N$ in the Norton form).",
 ]),
 sec("Maximum power transfer", [
  r"For a DC load fed by a Thevenin source, $P_L = V_{th}^2R_L/(R_{th}+R_L)^2$. Setting $dP_L/dR_L = 0$ gives $R_L = R_{th}$ (see Section 1.1), and",
  r"$$P_{\max} = \frac{V_{th}^2}{4R_{th}},\qquad \eta = 50\% \tag{1.22}$$",
  r"**AC case.** With source impedance $Z_{th} = R_{th}+jX_{th}$ and load $Z_L = R_L+jX_L$, the current magnitude is $|I| = V/\sqrt{(R_{th}+R_L)^2+(X_{th}+X_L)^2}$. Power in $R_L$ is largest when the reactive term vanishes ($X_L = -X_{th}$) and then, as in DC, $R_L = R_{th}$. So",
  r"$$Z_L = Z_{th}^{*} \quad(\text{complex-conjugate match}) \tag{1.23}$$",
  r"If only $R_L$ can be varied (with $X_L$ fixed), the best choice is $R_L = \sqrt{R_{th}^2 + (X_{th}+X_L)^2}$. Matching is used in radio and audio, where signal power is precious; power utilities do the opposite — make source impedance tiny — because 50% loss would be unaffordable.",
 ], diagram="mpt"),
 sec("AC circuit basics: reactance, impedance and phasors", [
  r"In AC steady state, voltages and currents are sinusoids of the same frequency, so we describe each by a **phasor** — a complex number carrying amplitude (RMS) and phase. Resistors keep $V = IR$. Inductors and capacitors oppose current by their **reactance**:",
  r"$$X_L = \omega L = 2\pi fL,\qquad X_C = \frac{1}{\omega C} = \frac{1}{2\pi fC} \tag{1.24}$$",
  r"$X_L$ grows with frequency (an inductor resists change in current), while $X_C$ shrinks (a capacitor passes fast changes easily). The combined opposition is the **impedance** $Z = R + j(X_L - X_C)$, magnitude $|Z| = \sqrt{R^2 + (X_L-X_C)^2}$ and phase $\phi = \tan^{-1}[(X_L-X_C)/R]$. Ohm's law becomes $\mathbf{V} = \mathbf{I}\,\mathbf{Z}$, and every DC theorem above works unchanged with $Z$ in place of $R$. The reciprocal of impedance is **admittance** $Y = 1/Z = G + jB$.",
 ]),
 sec("Series RLC resonance", [
  r"In a series RLC circuit $Z = R + j(\omega L - 1/\omega C)$. At low frequency the capacitor dominates (current leads); at high frequency the inductor dominates (current lags). In between, there is a frequency where the two reactances cancel: $\omega_0L = 1/\omega_0C$, so",
  r"$$\omega_0 = \frac{1}{\sqrt{LC}},\qquad f_0 = \frac{1}{2\pi\sqrt{LC}} \tag{1.25}$$",
  r"At resonance $Z = R$ (minimum), so current peaks at $I_0 = V/R$ with unity power factor. The voltage across $L$ or $C$ is $I_0X$, which exceeds the source voltage by the **quality factor**:",
  r"$$Q = \frac{\omega_0L}{R} = \frac{1}{\omega_0CR} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{f_0}{BW} \tag{1.26}$$",
  r"So $V_L = V_C = QV$ — a high-$Q$ circuit gives *voltage magnification*. The half-power (−3 dB) points are where $|Z| = \sqrt2R$ (current $= I_0/\sqrt2$); the bandwidth between them is $BW = f_0/Q = R/2\pi L$. High $Q$ means narrow bandwidth and sharp tuning. A series resonant circuit is an **acceptor**: it passes its resonant frequency readily.",
 ], diagram="1.2",
    analogy="A playground swing: pushing at exactly its natural frequency builds large swings with small effort ($Q$ magnifies). Less friction (smaller $R$) means a taller peak and a narrower range of pushing rates that work."),
 sec("Parallel resonance", [
  r"For an ideal parallel LC tank the inductor current lags and the capacitor current leads the supply voltage by $90^\circ$, so they point in opposite directions and cancel at $\omega_0 = 1/\sqrt{LC}$. The line current falls to a minimum while the circulating current inside the tank is large. For a practical coil of series resistance $R$ in parallel with a capacitor:",
  r"$$f_0 \approx \frac{1}{2\pi\sqrt{LC}},\qquad Z_{\max} = \frac{L}{CR} = Q\,\omega_0L \tag{1.27}$$",
  r"The impedance is **maximum** and the current **minimum** — a **rejector** circuit, used to block an unwanted frequency or as the load of tuned amplifiers. Current magnification equals $Q$. Remember the duality: series resonance = min $Z$/max $I$; parallel resonance = max $Z$/min $I$.",
 ], table=tab("Series vs parallel resonance", ["Property", "Series RLC", "Parallel (tank)"], [
   ["Impedance at $f_0$", "Minimum ($=R$)", "Maximum ($=L/CR$)"],
   ["Line current", "Maximum", "Minimum"],
   ["Magnifies", "Voltage ($Q\\times V$)", "Current ($Q\\times I$)"],
   ["Behaviour", "Acceptor", "Rejector"],
   ["Power factor", "Unity", "Unity"],
 ])),
 sec("AC power and the power triangle", [
  r"With $v = V_m\sin\omega t$ and $i = I_m\sin(\omega t - \phi)$, instantaneous power $vi$ has an average (real) part and an oscillating part at $2f$. The average power, the one that does work, is",
  r"$$P = VI\cos\phi\ \ (\text{W}) \tag{1.28}$$",
  r"with $V, I$ RMS. Inductors and capacitors store energy and return it every quarter cycle; that exchange is **reactive power** $Q = VI\sin\phi$ (VAR). The vector sum is **apparent power** $S = VI$ (VA), which is what the supply and cables must carry:",
  r"$$S^2 = P^2 + Q^2,\qquad \text{p.f.} = \cos\phi = \frac{P}{S} \tag{1.29}$$",
  r"A low power factor means large current for the same useful power, hence larger cable and generator ratings and higher $I^2R$ losses — which is why utilities penalise low p.f. and industries fit capacitor banks. To improve the p.f. from $\cos\phi_1$ to $\cos\phi_2$ at constant $P$, the capacitor must supply",
  r"$$Q_C = P(\tan\phi_1 - \tan\phi_2) \tag{1.30}$$",
 ], diagram="power_triangle"),
]

EX = [
 ex("Superposition with two sources", r"A $10\,\text{V}$ source and a $2\,\text{A}$ current source feed a $5\,\Omega$ resistor $R$. The $10\,\text{V}$ source is in series with $R$; the $2\,\text{A}$ source is connected in parallel with $R$ (with $R_1 = 5\,\Omega$ in series with the voltage source). Find the current in $R$.",
  [r"Voltage source alone (current source open): total series resistance $R_1+R = 10\,\Omega$, so $I' = 10/10 = 1\,\text{A}$.",
   r"Current source alone (voltage source shorted): $R_1$ and $R$ are in parallel and the $2\,\text{A}$ splits equally, so $I'' = 2\times\frac{5}{5+5} = 1\,\text{A}$ (same direction as $I'$).",
   r"Total $I = I' + I'' = 2\,\text{A}$."],
  "Each source is solved with simple series/parallel rules; no simultaneous equations."),
 ex("Thevenin equivalent", r"A $24\,\text{V}$ source feeds $R_1 = 6\,\Omega$ in series with a branch where $R_2 = 12\,\Omega$ is across terminals $a$–$b$. Find the Thevenin equivalent seen at $a$–$b$ and the current in a $4\,\Omega$ load.",
  [r"$V_{th}$ = open-circuit voltage across $R_2$ = divider: $24\times\frac{12}{6+12} = 16\,\text{V}$.",
   r"$R_{th}$: short the 24 V source; $R_1\parallel R_2 = \frac{6\times12}{18} = 4\,\Omega$.",
   r"Load current $I_L = \frac{16}{4+4} = 2\,\text{A}$.",
   r"Check: $P_{\max}$ occurs for $R_L = 4\,\Omega$ here: $\frac{16^2}{4\times4} = 16\,\text{W}$."],
  "The load given happens to equal $R_{th}$, so it is also the maximum-power case."),
 ex("Series resonance design", r"A coil $L = 100\,\text{mH}$ with $R = 20\,\Omega$ is in series with $C$ across a $10\,\text{V}$ supply. Choose $C$ for resonance at $1\,\text{kHz}$; find $I$, $Q$, $V_C$ and $BW$.",
  [r"$C = \frac{1}{(2\pi f_0)^2L} = \frac{1}{(6283)^2\times0.1} = 0.253\,\mu\text{F}$.",
   r"At resonance $Z = R$: $I = 10/20 = 0.5\,\text{A}$.",
   r"$Q = \frac{\omega_0L}{R} = \frac{6283\times0.1}{20} = 31.4$.",
   r"$V_C = QV = 31.4\times10 = 314\,\text{V}$ — far above the supply!",
   r"$BW = f_0/Q = 1000/31.4 = 31.8\,\text{Hz}$."],
  "High $Q$ voltage magnification can exceed component ratings."),
 ex("Power-factor correction", r"A $2\,\text{kW}$ load at $230\,\text{V}$, $50\,\text{Hz}$ has p.f. $0.6$ lagging. Find the capacitor needed to raise p.f. to $0.95$.",
  [r"$\phi_1 = \cos^{-1}0.6 = 53.13^\circ$, $\tan\phi_1 = 1.333$; $\phi_2 = \cos^{-1}0.95 = 18.19^\circ$, $\tan\phi_2 = 0.329$.",
   r"$Q_C = 2000\,(1.333-0.329) = 2008\,\text{VAR}$.",
   r"$C = \frac{Q_C}{\omega V^2} = \frac{2008}{314.16\times230^2} = 121\,\mu\text{F}$.",
   r"Line current falls from $2000/(230\times0.6) = 14.5\,\text{A}$ to $2000/(230\times0.95) = 9.15\,\text{A}$."],
  "The capacitor cancels reactive power; real power $P$ is unchanged."),
]

MISTAKES = [
  r"**Applying superposition to power.** $P = I^2R$ is quadratic; add currents or voltages, never powers.",
  r"**Zeroing the wrong way.** Voltage sources become shorts, current sources become opens — and dependent sources stay.",
  r"**Thinking max power transfer = max efficiency.** At $R_L = R_{th}$, $\eta = 50\%$; efficiency rises with $R_L$ but power then falls.",
  r"**Mixing up resonance types.** Series = min $Z$, max $I$ (acceptor); parallel = max $Z$, min $I$ (rejector).",
]

replace("scripts/book/ch01.json", "1.2", sections=S, workedExamples=EX, commonMistakes=MISTAKES,
 bigPicture=r"Real circuits have many sources, loops and reactive parts. Network theorems let you shrink them without losing the answer: superposition splits a many-source problem into one-source problems, Thevenin/Norton collapse everything behind two terminals to a source and a resistor, and maximum power transfer tells you what load to attach. Extending the same ideas to AC through impedance explains resonance — the principle behind every radio tuner — and the power triangle explains why a poor power factor costs real money.",
 keyPoints=[
  r"Superposition: linear bilateral networks, voltage/current only (not power); short V sources, open I sources.",
  r"Thevenin: $V_{th} = V_{oc}$, $R_{th} = V_{oc}/I_{sc}$; Norton: $I_N = V_{th}/R_{th}$, $R_N = R_{th}$.",
  r"Max power: DC $R_L = R_{th}$, $P_{\max} = V_{th}^2/4R_{th}$, $\eta = 50\%$; AC $Z_L = Z_{th}^*$.",
  r"$X_L = 2\pi fL$, $X_C = 1/2\pi fC$; series resonance $f_0 = 1/2\pi\sqrt{LC}$, $Z = R$, $V_L = V_C = QV$.",
  r"$Q = f_0/BW = \frac1R\sqrt{L/C}$; parallel resonance: $Z_{\max} = L/CR$, current minimum.",
  r"$P = VI\cos\phi$, $Q = VI\sin\phi$, $S^2 = P^2+Q^2$; correction capacitor $Q_C = P(\tan\phi_1-\tan\phi_2)$.",
 ])
