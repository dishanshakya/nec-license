import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

S = [
 sec("How alternating voltage is generated", [
  r"Take a rectangular coil of $N$ turns and area $A$ and spin it at angular speed $\omega$ in a uniform magnetic field $B$. The flux linking the coil is $\Phi = BA\cos\omega t$. By **Faraday's law** the induced EMF is $e = -N\,d\Phi/dt$, so",
  r"$$e(t) = NBA\omega\,\sin\omega t = E_m\sin(2\pi ft) \tag{1.31}$$",
  r"The EMF is a sine wave because the flux linkage varies as a cosine and its slope as a sine. It reverses direction twice per revolution. For a machine with $P$ poles running at $N_s$ rpm, one revolution passes $P/2$ pole-pairs, so",
  r"$$f = \frac{P\,N_s}{120} \tag{1.32}$$",
  r"**Terms.** *Cycle*: one complete set of positive and negative values. *Period* $T = 1/f$. *Frequency* $f$ in hertz. *Angular frequency* $\omega = 2\pi f$. *Phase*: angular offset from a reference. Nepal's grid is $50\,\text{Hz}$, so $T = 20\,\text{ms}$ and $\omega = 314.16\,\text{rad/s}$; a 4-pole alternator must run at $120\times50/4 = 1500\,\text{rpm}$.",
 ], diagram="sine"),
 sec("Effective (RMS) value", [
  r"An AC voltage changes continuously, so which single number describes its strength? The practical answer is *heating power*. The **RMS (effective) value** is the DC value that would dissipate the same average power in a resistor. Equating $I_{rms}^2R$ with the average of $i^2R$:",
  r"$$I_{rms} = \sqrt{\frac1T\int_0^Ti^2\,dt} \tag{1.33}$$",
  r"The name says the procedure: **S**quare the waveform, take the **M**ean, then the square **R**oot. For $i = I_m\sin\theta$:",
  r"$$I_{rms}^2 = \frac{I_m^2}{2\pi}\int_0^{2\pi}\sin^2\theta\,d\theta = \frac{I_m^2}{2\pi}\cdot\pi = \frac{I_m^2}{2}\ \Rightarrow\ I_{rms} = \frac{I_m}{\sqrt2} = 0.707\,I_m \tag{1.34}$$",
  r"Because $\sin^2$ averages to $\tfrac12$, the sine's RMS value is $0.707$ of its peak. AC voltmeters and ammeters read RMS; a '$230\,\text{V}$ supply' means $V_{rms} = 230\,\text{V}$ and peak $325\,\text{V}$.",
 ]),
 sec("Average value, form factor and peak factor", [
  r"A full sine cycle has zero mean (positive and negative halves cancel), so its *average* is defined over a **half cycle**:",
  r"$$I_{avg} = \frac1\pi\int_0^\pi I_m\sin\theta\,d\theta = \frac{2I_m}{\pi} = 0.637\,I_m \tag{1.35}$$",
  r"Two dimensionless ratios describe a waveform's *shape*:",
  r"$$\text{Form factor} = \frac{V_{rms}}{V_{avg}} = \frac{0.707}{0.637} = 1.11,\qquad \text{Peak factor} = \frac{V_m}{V_{rms}} = \sqrt2 = 1.414 \tag{1.36}$$",
  r"The form factor links the reading of an average-responding meter to the RMS value; the peak (crest) factor tells you the insulation stress relative to the heating value. Other waveforms differ: a square wave has $V_{rms} = V_{avg} = V_m$ so both factors are $1$; a triangular wave has $V_{rms} = V_m/\sqrt3$, $V_{avg} = V_m/2$, form factor $1.155$, peak factor $1.732$.",
 ], table=tab("Waveform factors (±$V_m$ symmetric waves)", ["Waveform", "$V_{rms}$", "$V_{avg}$ (half cycle)", "Form factor", "Peak factor"], [
   ["Sine", "$0.707V_m$", "$0.637V_m$", "1.11", "1.414"],
   ["Square", "$V_m$", "$V_m$", "1.0", "1.0"],
   ["Triangle", "$0.577V_m$", "$0.5V_m$", "1.155", "1.732"],
   ["Half-wave rectified sine", "$0.5V_m$", "$0.318V_m$", "1.57", "2"],
 ])),
 sec("Phase and phasors", [
  r"Two sinusoids of the same frequency differ only in amplitude and **phase**: $v = V_m\sin(\omega t)$ and $i = I_m\sin(\omega t - \phi)$. If $i$ reaches its peak later, it *lags*; earlier, it *leads*. Because adding sines of the same frequency gives another sine of that frequency, we can drop the time dependence and represent each as a rotating arrow frozen at $t=0$ — a **phasor** with length (RMS) and angle (phase). Phasor addition is vector addition, which is how Kirchhoff's laws are used in AC.",
  r"**Pure elements.** Resistor: $\mathbf V = \mathbf I R$, in phase. Inductor: $v = L\,di/dt$ gives $\mathbf V = j\omega L\,\mathbf I$, so $I$ **lags** $V$ by $90^\circ$. Capacitor: $i = C\,dv/dt$ gives $\mathbf I = j\omega C\,\mathbf V$, so $I$ **leads** $V$ by $90^\circ$. Mnemonic: *ELI the ICE man* — in an inductor ($L$) voltage ($E$) leads current ($I$); in a capacitor ($C$) current leads voltage.",
 ], diagram="phasor"),
 sec("Single-phase vs three-phase supply", [
  r"A single-phase supply delivers power that pulses at $2f$ (it drops to zero twice per cycle). **Three-phase** uses three windings placed $120^\circ$ apart, producing three voltages of equal magnitude displaced by $120^\circ$:",
  r"$$v_R = V_m\sin\omega t,\quad v_Y = V_m\sin(\omega t - 120^\circ),\quad v_B = V_m\sin(\omega t - 240^\circ)$$",
  r"Their instantaneous sum is zero, and the total instantaneous power of a balanced load is *constant* — hence smooth torque in motors. Three-phase also moves more power per kilogram of copper (three conductors carry $\sqrt3$ times the power of two for single-phase), which is why generation and transmission are three-phase. Nepal's distribution is $400\,\text{V}$ line-to-line, $230\,\text{V}$ line-to-neutral, $50\,\text{Hz}$.",
 ]),
 sec("Star (Y) and delta (Δ) connections", [
  r"**Star.** The three windings share a common point (neutral). Each line connects to one winding, so $I_L = I_{ph}$. The line voltage is the phasor difference of two phase voltages $120^\circ$ apart:",
  r"$$V_{RY} = v_R - v_Y = V_{ph}\left(\tfrac32 + j\tfrac{\sqrt3}{2}\right)\ \Rightarrow\ V_L = \sqrt3\,V_{ph}\ \text{(leading } v_R \text{ by } 30^\circ) \tag{1.37}$$",
  r"**Delta.** Windings form a triangle; each is across two lines, so $V_L = V_{ph}$. KCL at a corner gives line current as the phasor difference of two phase currents: $I_L = \sqrt3\,I_{ph}$ (lagging $I_{ph}$ by $30^\circ$).",
  r"**Power.** For a balanced load, each phase carries $V_{ph}I_{ph}\cos\phi$, so in both connections",
  r"$$P = 3V_{ph}I_{ph}\cos\phi = \sqrt3\,V_LI_L\cos\phi,\quad Q = \sqrt3\,V_LI_L\sin\phi,\quad S = \sqrt3\,V_LI_L \tag{1.38}$$",
  r"Here $\phi$ is the angle between *phase* voltage and *phase* current — not between line quantities. Star gives access to a neutral and two voltage levels (230/400 V); delta has no neutral but tolerates the loss of one winding in an open-delta emergency.",
 ], diagram="three_phase", table=tab("Star vs delta (balanced)", ["Quantity", "Star (Y)", "Delta (Δ)"], [
   ["Line voltage", "$\\sqrt3\\,V_{ph}$", "$V_{ph}$"],
   ["Line current", "$I_{ph}$", "$\\sqrt3\\,I_{ph}$"],
   ["Neutral available", "Yes", "No"],
   ["Phase angle between $V_L$ and $V_{ph}$ / $I_L$ and $I_{ph}$", "$V_L$ leads $V_{ph}$ by $30^\\circ$", "$I_L$ lags $I_{ph}$ by $30^\\circ$"],
   ["Power", "$\\sqrt3 V_LI_L\\cos\\phi$", "$\\sqrt3 V_LI_L\\cos\\phi$"],
 ])),
 sec("Measuring three-phase power", [
  r"In a three-wire system the total power can be measured with **two wattmeters** (Aron connection), without any neutral. Their readings are $W_1 = V_LI_L\cos(30^\circ-\phi)$ and $W_2 = V_LI_L\cos(30^\circ+\phi)$. Then",
  r"$$P = W_1 + W_2,\qquad \tan\phi = \sqrt3\,\frac{W_1 - W_2}{W_1 + W_2} \tag{1.39}$$",
  r"At unity p.f. the two readings are equal; at $0.5$ p.f. one reads zero; below $0.5$ one reading reverses sign. For a balanced load the two readings therefore also give you the power factor.",
 ]),
]

EX = [
 ex("RMS of a rectified wave", r"Find $V_{rms}$ of a half-wave rectified $10\,\text{V}$ peak sine.",
  [r"Only the positive half-cycle conducts, so over a full period $V_{rms}^2 = \frac1{2\pi}\int_0^\pi V_m^2\sin^2\theta\,d\theta = \frac{V_m^2}{2\pi}\cdot\frac\pi2 = \frac{V_m^2}{4}$.",
   r"$V_{rms} = V_m/2 = 5\,\text{V}$.",
   r"$V_{avg} = V_m/\pi = 3.18\,\text{V}$; form factor $= 5/3.18 = 1.57$."],
  "Squaring then averaging makes the half-wave's RMS $1/\\sqrt2$ of the full-wave's."),
 ex("Balanced star load", r"A balanced star load on a $400\,\text{V}$, $50\,\text{Hz}$ supply draws $I_L = 10\,\text{A}$ at p.f. $0.8$ lagging. Find $V_{ph}$, $I_{ph}$, $P$, $Q$, $S$.",
  [r"$V_{ph} = 400/\sqrt3 = 231\,\text{V}$; $I_{ph} = I_L = 10\,\text{A}$.",
   r"$S = \sqrt3\times400\times10 = 6.93\,\text{kVA}$.",
   r"$P = S\cos\phi = 6.93\times0.8 = 5.54\,\text{kW}$; $Q = S\sin\phi = 6.93\times0.6 = 4.16\,\text{kVAR}$.",
   r"Per-phase impedance $|Z| = 231/10 = 23.1\,\Omega$ with $R = 18.5\,\Omega$, $X = 13.9\,\Omega$."],
  "Convert once to per-phase values and everything else follows."),
 ex("Same load in delta", r"The same three impedances ($23.1\,\Omega$ at p.f. $0.8$) are connected in delta across $400\,\text{V}$. Compare line currents.",
  [r"$V_{ph} = V_L = 400\,\text{V}$, so $I_{ph} = 400/23.1 = 17.3\,\text{A}$.",
   r"$I_L = \sqrt3\times17.3 = 30\,\text{A}$ — three times the star line current.",
   r"$P = \sqrt3\times400\times30\times0.8 = 16.6\,\text{kW}$ — also three times."],
  "Delta draws 3× the power of star for identical impedances; that's the basis of star-delta motor starting."),
 ex("Two-wattmeter method", r"Two wattmeters read $5\,\text{kW}$ and $2\,\text{kW}$ on a balanced load. Find total power and p.f.",
  [r"$P = 5+2 = 7\,\text{kW}$.", r"$\tan\phi = \sqrt3\,\frac{5-2}{5+2} = 0.742\Rightarrow\phi = 36.6^\circ$.", r"p.f. $=\cos36.6^\circ = 0.80$."],
  "The difference of readings carries the reactive information."),
]

replace("scripts/book/ch01.json", "1.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing RMS with peak.** '$230\,\text{V}$' is RMS; the peak is $325\,\text{V}$.",
  r"**Using the full-cycle average of a sine.** It is zero; the useful average is over a half cycle ($0.637V_m$).",
  r"**Mixing star and delta rules.** Star: $V_L=\sqrt3V_{ph}$, $I_L=I_{ph}$. Delta: the opposite. Power formula $\sqrt3V_LI_L\cos\phi$ is the same, with $\phi$ the phase (not line) angle.",
 ],
 bigPicture=r"Alternating current exists because spinning a coil in a field is the easiest way to generate electricity, and because AC can be stepped up and down by transformers for efficient transmission. A sine wave is described by its peak, frequency and phase — but engineers prefer one effective number, the RMS value, which matches heating power. Three phases, $120^\circ$ apart, make power delivery smooth and copper-efficient, and the star and delta connections give the two simple rules (with $\sqrt3$) that appear in almost every exam.",
 keyPoints=[
  r"$e = E_m\sin\omega t$; $f = PN_s/120$; Nepal: $50\,\text{Hz}$, $230/400\,\text{V}$.",
  r"$V_{rms} = V_m/\sqrt2$, $V_{avg}=2V_m/\pi$ (half cycle), FF $=1.11$, PF $=1.414$ for a sine.",
  r"Inductor: $I$ lags $V$ by $90^\circ$; capacitor: $I$ leads by $90^\circ$ (ELI the ICE man).",
  r"Star: $V_L=\sqrt3V_{ph}$, $I_L=I_{ph}$; Delta: $V_L=V_{ph}$, $I_L=\sqrt3I_{ph}$.",
  r"$P=\sqrt3V_LI_L\cos\phi$ for both; two-wattmeter: $P=W_1+W_2$.",
 ])
