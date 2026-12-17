import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

S = [
 sec("What a signal generator does", [
  r"A signal generator produces a periodic waveform — sine, square, triangle or pulse — **without an input signal**. It converts DC power into AC. Every receiver's local oscillator, every digital clock and every function-generator on a lab bench is one. All oscillators follow the same recipe: an amplifier, a frequency-selective feedback network, and a loop that returns just enough signal to sustain itself.",
  r"The two big families: **sinusoidal (harmonic) oscillators** (RC for audio, LC and crystal for radio frequencies) and **relaxation oscillators** (multivibrators, 555 timer) that charge and discharge a capacitor between thresholds to give square or pulse waves.",
 ]),
 sec("Feedback and the Barkhausen criterion", [
  r"Place a feedback network $\beta$ around an amplifier of gain $A$. With *negative* feedback the closed-loop gain is $A/(1+A\beta)$ (stable, lower gain). With **positive** feedback the returned signal adds in phase:",
  r"$$A_f = \frac{A}{1-A\beta} \tag{1.47}$$",
  r"An oscillator produces output with **no input**, so $A_f$ must be infinite: the denominator must vanish, $A\beta = 1$. Because $A\beta$ is complex, this means two conditions — the **Barkhausen criterion**:",
  r"$$|A\beta| = 1\quad\text{and}\quad \angle A\beta = 0^\circ\ \text{or}\ 360^\circ \tag{1.48}$$",
  r"If $|A\beta|<1$ oscillations die out; if $>1$ they grow until the amplifier saturates and clips. Practical circuits start with $|A\beta|$ slightly above 1 (so noise at start-up builds up) and let non-linearity or an amplitude-control element (lamp, diode) trim it to exactly 1. The feedback network fixes *at which frequency* the phase is $0^\circ$ — that frequency is the oscillator's.",
 ], diagram="barkhausen",
    analogy="A microphone placed too close to its own loudspeaker 'howls': the speaker output re-enters the mic, is amplified and comes back in phase with loop gain $\\ge 1$. An oscillator is that howl, deliberately tuned to one pure pitch."),
 sec("RC oscillators (audio frequencies)", [
  r"**RC phase-shift oscillator.** An inverting amplifier gives $180^\circ$. Three cascaded RC sections each add up to $60^\circ$ lag, and exactly $60^\circ$ each at one frequency, giving the remaining $180^\circ$ for $360^\circ$ total:",
  r"$$f = \frac{1}{2\pi RC\sqrt6},\qquad |A| \ge 29 \tag{1.49}$$",
  r"The three-stage network attenuates by a factor $1/29$ at that frequency, so the amplifier needs gain of at least 29.",
  r"**Wien-bridge oscillator.** A non-inverting amplifier with a series-RC / parallel-RC network (the Wien network). At $f_0$ the network has zero phase shift and attenuation $1/3$:",
  r"$$f = \frac{1}{2\pi RC},\qquad A \ge 3 \tag{1.50}$$",
  r"The amplifier gain is set by a resistor ratio ($1+R_f/R_1 = 3$) and stabilised by a lamp or thermistor in the feedback, producing a very clean low-distortion sine wave. RC oscillators are practical to about $1\,\text{MHz}$; beyond that, resistor/capacitor parasitics and amplifier phase shift make LC and crystal designs better.",
 ]),
 sec("LC and crystal oscillators (radio frequencies)", [
  r"An LC **tank** circuit is a resonant circuit: energy swaps between the inductor's magnetic field and the capacitor's electric field at $f_0 = 1/(2\pi\sqrt{LC})$. Resistance damps it, so an amplifier feeds back energy to keep it ringing. Two classic arrangements differ in how they tap the tank:",
  r"$$\text{Hartley: } f = \frac{1}{2\pi\sqrt{(L_1+L_2)\,C}}\qquad\text{Colpitts: } f = \frac{1}{2\pi\sqrt{L\,\dfrac{C_1C_2}{C_1+C_2}}} \tag{1.51}$$",
  r"**Hartley** uses a *tapped inductor* (two inductors $L_1, L_2$ and one capacitor); **Colpitts** uses a *capacitive divider* ($C_1, C_2$ and one inductor) and is easier to build. Both have feedback ratio set by the tap — for Hartley $\beta = L_1/L_2$, for Colpitts $\beta = C_1/C_2$.",
  r"**Crystal oscillator.** A slice of quartz vibrates mechanically when a voltage is applied (the **piezoelectric effect**), behaving as an extremely high-$Q$ ($10^4$–$10^6$) resonant circuit with a series resonance $f_s$ and a slightly higher parallel resonance $f_p$. Frequency stability reaches parts per million, which is why clocks, microcontrollers and radio transmitters use quartz.",
 ], table=tab("Oscillator selection guide", ["Type", "Frequency", "Gain condition", "Stability / use"], [
   ["RC phase-shift", "$1/(2\\pi RC\\sqrt6)$", "$\\ge 29$", "Low-cost audio"],
   ["Wien bridge", "$1/(2\\pi RC)$", "$\\ge 3$", "Low-distortion audio"],
   ["Hartley", "$1/2\\pi\\sqrt{(L_1+L_2)C}$", "$L_2/L_1$-dependent", "RF, tunable"],
   ["Colpitts", "$1/2\\pi\\sqrt{LC_{eq}}$", "$C_2/C_1$-dependent", "RF, higher frequency"],
   ["Crystal", "$f_s$ / $f_p$", "~1", "Very stable clocks"],
 ])),
 sec("Multivibrators, 555 timer and Schmitt trigger", [
  r"Relaxation oscillators use a capacitor that charges through a resistor until a threshold is reached, then flips a switch. Three kinds exist: **astable** (no stable state, free-running square wave), **monostable** (one stable state; a trigger produces a single pulse of fixed width) and **bistable** (two stable states — a flip-flop).",
  r"**555 timer.** Astable: $f = \dfrac{1.44}{(R_1+2R_2)C}$, duty cycle $=\dfrac{R_1+R_2}{R_1+2R_2}$. Monostable pulse width: $T = 1.1\,RC$. Internally the capacitor charges between $\tfrac13V_{CC}$ and $\tfrac23V_{CC}$.",
  r"**Schmitt trigger.** A comparator with *positive* feedback has two thresholds: it switches HIGH at the **upper trip point** $V_{UT}$ and LOW at the **lower trip point** $V_{LT}$. The gap $V_{UT}-V_{LT}$ is **hysteresis**:",
  r"$$V_{H} = V_{UT} - V_{LT} \tag{1.52}$$",
  r"Hysteresis prevents a noisy, slowly changing input from making the output chatter, and it converts slow or irregular signals into clean digital edges.",
 ], diagram="schmitt"),
]

EX = [
 ex("Wien-bridge design", r"Design a Wien-bridge oscillator for $1\,\text{kHz}$ with $C = 10\,\text{nF}$.",
  [r"$R = \frac{1}{2\pi fC} = \frac{1}{2\pi\times1000\times10^{-8}} = 15.9\,\text{k}\Omega$.", r"Amplifier gain $=1+R_f/R_1 \ge 3\Rightarrow R_f \ge 2R_1$ (set $R_f$ slightly above $2R_1$, e.g. $R_1 = 10\,\text{k}\Omega$, $R_f = 21\,\text{k}\Omega$)."],
  "Frequency comes from the bridge; sustain-and-stabilise comes from the amplifier."),
 ex("Colpitts frequency", r"A Colpitts oscillator has $C_1 = 100\,\text{pF}$, $C_2 = 400\,\text{pF}$, $L = 50\,\mu\text{H}$. Find $f$ and the feedback factor.",
  [r"$C_{eq} = \frac{100\times400}{500} = 80\,\text{pF}$.", r"$f = \frac{1}{2\pi\sqrt{50\times10^{-6}\times80\times10^{-12}}} = \frac{1}{2\pi\times2\times10^{-8}} = 7.96\,\text{MHz}$.", r"$\beta \approx C_1/C_2 = 0.25$, so a gain $A\ge4$ is needed."],
  "The two capacitors in series set frequency; their ratio sets feedback."),
 ex("555 astable", r"$R_1 = 1\,\text{k}\Omega$, $R_2 = 10\,\text{k}\Omega$, $C = 0.1\,\mu\text{F}$. Find $f$ and duty cycle.",
  [r"$f = \frac{1.44}{(1000+20000)\times10^{-7}} = 686\,\text{Hz}$.", r"Duty $= \frac{11000}{21000} = 52.4\%$."],
  "Duty cycle is always above 50% for the basic astable (since $R_2$ is in both charge and discharge paths)."),
 ex("Schmitt trigger thresholds", r"An inverting Schmitt trigger has $\pm V_{sat} = \pm12\,\text{V}$, $R_1 = 10\,\text{k}\Omega$, $R_2 = 90\,\text{k}\Omega$ (positive feedback from output to $+$ input through $R_2$, $R_1$ to ground).",
  [r"$\beta = \frac{R_1}{R_1+R_2} = 0.1$.", r"$V_{UT} = +\beta V_{sat} = +1.2\,\text{V}$; $V_{LT} = -1.2\,\text{V}$.", r"Hysteresis $= 2.4\,\text{V}$."],
  "Noise below the hysteresis width is ignored."),
]

replace("scripts/book/ch01.json", "1.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Quoting $|A\beta|=1$ alone.** The phase condition ($0^\circ$/$360^\circ$) is equally essential.",
  r"**Thinking oscillators create energy.** They convert DC supply power to AC; the loop only compensates losses.",
  r"**Confusing Hartley and Colpitts.** Hartley = tapped *inductor*; Colpitts = tapped *capacitor*.",
 ],
 bigPicture=r"An oscillator is an amplifier that listens to itself. Feed a fraction of the output back in phase, and if the loop gain is exactly one, the circuit sustains a steady wave — its pitch chosen by the frequency-selective feedback network: an RC network for audio, an LC tank for radio, a quartz crystal for precision. Relaxation oscillators take a different route, repeatedly charging a capacitor to a threshold to make square waves, and the Schmitt trigger cleans up noisy edges with hysteresis.",
 keyPoints=[
  r"Barkhausen: $|A\beta|=1$ and loop phase $0^\circ/360^\circ$; $A_f=A/(1-A\beta)$.",
  r"RC phase-shift: $f=1/(2\pi RC\sqrt6)$, $|A|\ge29$; Wien: $f=1/2\pi RC$, $A\ge3$.",
  r"Hartley: tapped inductor; Colpitts: tapped capacitor; crystal: piezoelectric, very stable.",
  r"555: astable $f=1.44/[(R_1+2R_2)C]$; monostable $T=1.1RC$.",
  r"Schmitt trigger: positive feedback, hysteresis $V_{UT}-V_{LT}$ rejects noise.",
 ])
