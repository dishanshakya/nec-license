import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

S = [
 sec("What an amplifier does", [
  r"An amplifier increases the amplitude of a signal by taking energy from a DC supply and shaping it to follow the input. Voltage gain is $A_v = V_{out}/V_{in}$, usually in decibels: $A_{dB} = 20\log_{10}A_v$ (power gain: $10\log_{10}A_p$). Ideal amplifiers reproduce the input exactly; real ones have limited bandwidth, noise and distortion. Amplifiers divide into **small-signal** (voltage amplifiers, near-linear) and **large-signal** (power amplifiers, which deliver watts to loudspeakers, antennas or motors).",
 ]),
 sec("Power amplifier classes", [
  r"Power amplifiers are classified by the fraction of the input cycle during which the output device conducts — the **conduction angle**. A larger conduction angle gives lower distortion; a smaller one gives higher efficiency.",
  r"**Class A** (360°): the transistor conducts at all times, biased in the middle of its load line. Linear and simple but wasteful — it burns power even with no signal. Maximum efficiency is $25\%$ (resistive load) or $50\%$ (transformer/inductor-coupled). **Class B** (180°): two complementary transistors in a push-pull pair, each handling one half-cycle. No idle current; maximum efficiency $\pi/4 = 78.5\%$, but there is **crossover distortion** near zero where neither conducts. **Class AB** (180°–360°): a small bias keeps both transistors slightly on near zero, removing crossover distortion at a modest efficiency cost (~$50$–$70\%$). **Class C** (<180°): conducts for only a fraction of the cycle; very efficient (over $80\%$) but highly distorted, so it needs a resonant tank to restore the sine — used for **tuned RF amplifiers** in transmitters.",
  r"Class B's maximum efficiency follows from $P_{dc} = V_{CC}I_{dc}$ with $I_{dc} = 2I_m/\pi$ and $P_{ac} = V_mI_m/2$ at $V_m = V_{CC}$: $\eta = P_{ac}/P_{dc} = \pi/4$.",
  r"$$\eta_{B,\max} = \frac{\pi}{4} = 78.5\% \tag{1.53}$$",
 ], diagram="amp_classes", table=tab("Power-amplifier classes", ["Class", "Conduction", "Max efficiency", "Distortion", "Use"], [
   ["A", "360°", "25% (50% coupled)", "Lowest", "Hi-fi preamps"],
   ["B", "180°", "78.5%", "Crossover", "Push-pull audio output"],
   ["AB", "180–360°", "50–70%", "Low", "Audio power amps"],
   ["C", "<180°", ">80%", "High (tuned out)", "RF transmitters"],
 ])),
 sec("Tuned amplifiers", [
  r"A **tuned amplifier** replaces the resistive collector load with a parallel LC tank. The tank's impedance is large only near $f_0 = 1/(2\pi\sqrt{LC})$, so gain peaks at that frequency and falls elsewhere — the amplifier doubles as a filter. Selectivity is set by $Q$ and bandwidth $BW = f_0/Q$. Used in radio and IF stages, with class C operation in transmitter output stages (the tank supplies the missing half-cycles by 'flywheel' action).",
 ]),
 sec("The operational amplifier", [
  r"An **op-amp** is a high-gain DC-coupled differential amplifier in an IC, with an inverting (−) input, non-inverting (+) input and one output: $V_{out} = A_{OL}(V_+ - V_-)$. A good voltage amplifier has high input and low output resistance, so an **ideal op-amp** has $A_{OL}=\infty$, $R_{in}=\infty$, $R_{out}=0$, infinite bandwidth, zero offset, and infinite CMRR.",
  r"A **practical** op-amp (e.g. 741) has $A_{OL}\approx10^5$, $R_{in}\approx2\,\text{M}\Omega$, $R_{out}\approx75\,\Omega$, unity-gain bandwidth $\approx1\,\text{MHz}$ and slew rate $0.5\,\text{V}/\mu\text{s}$. Because a differential amplifier should amplify the *difference* and reject the *common* signal, we define the **common-mode rejection ratio**:",
  r"$$\text{CMRR} = \frac{A_d}{A_{cm}},\qquad \text{CMRR}_{dB} = 20\log_{10}\frac{A_d}{A_{cm}} \tag{1.54}$$",
  r"The **slew rate** is the maximum rate at which the output can change, $SR = (dV_{out}/dt)_{\max}$ (V/µs). For an undistorted sine of peak $V_p$ the highest usable frequency is $f_{\max} = SR/(2\pi V_p)$ — the *full-power bandwidth*.",
 ]),
 sec("Negative feedback and the virtual short", [
  r"With the output connected back to the inverting input, any difference at the inputs is amplified and fed back to cancel itself. Since $A_{OL}$ is enormous, $V_+ - V_- = V_{out}/A_{OL}\approx0$, and the input current is $\approx0$ because $R_{in}$ is huge. These give the two **golden rules** of op-amp circuits with negative feedback: (1) the inputs sit at the same voltage — the **virtual short**; (2) no current flows into either input. Negative feedback also trades gain for stability, bandwidth and low distortion, and sets gain by resistor ratios, independent of the op-amp itself.",
 ]),
 sec("Inverting, non-inverting and buffer amplifiers", [
  r"**Inverting.** The $+$ input is grounded, so the $-$ node is a virtual ground. The input current $V_{in}/R_{in}$ cannot enter the op-amp, so it flows through $R_f$, dropping $-V_{out}$ there:",
  r"$$\frac{V_{in}}{R_{in}} = -\frac{V_{out}}{R_f}\ \Rightarrow\ A_v = -\frac{R_f}{R_{in}},\qquad R_{in(\text{circuit})} = R_{in} \tag{1.55}$$",
  r"**Non-inverting.** $V_{in}$ is applied to $+$; the virtual short puts the same voltage at $-$, set by the divider $R_{in}$ & $R_f$: $V_{in} = V_{out}R_{in}/(R_{in}+R_f)$, so",
  r"$$A_v = 1 + \frac{R_f}{R_{in}} \tag{1.56}$$",
  r"The input resistance is enormous. With $R_f = 0$ (and $R_{in}=\infty$) the gain is $1$: the **voltage follower / buffer**, used to isolate a high-impedance source from a heavy load. A **summing amplifier** (inverting with several inputs) gives $V_{out} = -R_f\sum V_k/R_k$, and the **difference amplifier** gives $V_{out} = (R_f/R_1)(V_2-V_1)$ when resistors are matched.",
 ], diagram="opamp_inv"),
 sec("Integrator and differentiator", [
  r"Replace $R_f$ by a capacitor and use the golden rules. The input current is $V_{in}/R$ and the capacitor current is $C\,d(0-V_{out})/dt$. Equating:",
  r"$$V_{out} = -\frac{1}{RC}\int V_{in}\,dt \tag{1.57}$$",
  r"This **integrator** turns a constant input into a linearly rising ramp, and a square wave into a triangle. Swapping the positions of $R$ and $C$ gives the **differentiator**:",
  r"$$V_{out} = -RC\,\frac{dV_{in}}{dt} \tag{1.58}$$",
  r"which turns a triangle into a square wave. Practical circuits add a small resistor/capacitor to limit noise gain (differentiator) and a feedback resistor in parallel with $C$ to stop DC drift (integrator). Together with summers they form **analog computers** that solve differential equations in real time.",
 ], diagram="integrator"),
]

EX = [
 ex("Inverting amplifier gain", r"$R_{in} = 2\,\text{k}\Omega$, $R_f = 20\,\text{k}\Omega$, $V_{in} = 0.3\,\text{V}$. Find $A_v$, $V_{out}$, and input current.",
  [r"$A_v = -20/2 = -10$.", r"$V_{out} = -10\times0.3 = -3\,\text{V}$.", r"$I_{in} = 0.3/2000 = 150\,\mu\text{A}$ (flows through $R_f$)."],
  "Gain depends only on resistors."),
 ex("Non-inverting amplifier", r"Design a non-inverting amplifier with gain $11$ using $R_{in} = 1\,\text{k}\Omega$.",
  [r"$A_v = 1 + R_f/R_{in} = 11\Rightarrow R_f = 10\,\text{k}\Omega$.", r"For $V_{in} = 0.5\,\text{V}$: $V_{out} = 5.5\,\text{V}$."],
  "Non-inverting gain is always $\\ge1$."),
 ex("Slew-rate limit", r"An op-amp with $SR = 0.5\,\text{V}/\mu\text{s}$ drives a $10\,\text{V}$-peak sine. Find the maximum undistorted frequency.",
  [r"$f_{\max} = \frac{SR}{2\pi V_p} = \frac{0.5\times10^6}{2\pi\times10} = 7.96\,\text{kHz}$."],
  "Above this the sine turns into a triangle."),
 ex("Integrator output", r"An integrator with $R = 10\,\text{k}\Omega$, $C = 0.1\,\mu\text{F}$ receives a constant $+2\,\text{V}$ step. Find $V_{out}$ after $5\,\text{ms}$.",
  [r"$RC = 10^4\times10^{-7} = 1\,\text{ms}$.", r"$V_{out} = -\frac{2}{RC}\,t = -2\times5 = -10\,\text{V}$ (ramp, until saturation)."],
  "A DC level in = a ramp out; the circuit saturates without a DC-stabilising resistor."),
 ex("CMRR in dB", r"A differential amplifier has $A_d = 5000$, $A_{cm} = 0.5$. Find CMRR.",
  [r"CMRR $= 5000/0.5 = 10^4$.", r"$20\log_{10}10^4 = 80\,\text{dB}$."],
  "Higher CMRR means better rejection of noise common to both inputs."),
]

replace("scripts/book/ch01.json", "1.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using the virtual-short rule without negative feedback.** In a comparator or Schmitt trigger (positive feedback/open loop) the inputs are *not* equal.",
  r"**Forgetting the sign.** The inverting amplifier gain is $-R_f/R_{in}$; the non-inverting is $1 + R_f/R_{in}$.",
  r"**Assuming class B is distortion-free.** Without bias it has crossover distortion; class AB fixes it.",
 ],
 bigPicture=r"Amplification is the art of making a small signal control a large supply. Transistor stages are organised by how long they conduct — class A for fidelity, B and AB for efficient audio power, C for radio — and the op-amp packages a high-gain differential amplifier so that negative feedback, rather than the transistors, determines the behaviour. With two rules (inputs equal, no input current) you can derive every op-amp circuit in this section.",
 keyPoints=[
  r"Efficiency: A $25$–$50\%$, B $78.5\%$, AB between, C $>80\%$; class C needs a tuned load.",
  r"Ideal op-amp: $A=\infty$, $R_{in}=\infty$, $R_{out}=0$; CMRR $=A_d/A_{cm}$; $SR=2\pi f V_p$.",
  r"Inverting $A_v=-R_f/R_{in}$; non-inverting $A_v=1+R_f/R_{in}$; buffer $A_v=1$.",
  r"Integrator $V_{out}=-\frac1{RC}\int V_{in}dt$; differentiator $V_{out}=-RC\,dV_{in}/dt$.",
  r"Negative feedback: virtual short and zero input current.",
 ])
