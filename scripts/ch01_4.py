import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

S = [
 sec("Intrinsic and doped semiconductors", [
  r"Pure silicon or germanium (**intrinsic**) has four valence electrons, each bonded to a neighbour. At room temperature a few bonds break, freeing an electron and leaving a *hole* that behaves like a positive carrier; electrons and holes are created in equal numbers, $n = p = n_i$. Conductivity is poor and rises steeply with temperature.",
  r"**Doping** adds a tiny amount of impurity. A *pentavalent* donor (P, As, Sb) supplies an extra electron, giving **N-type** material where electrons are the majority carriers. A *trivalent* acceptor (B, Ga, In) creates a hole, giving **P-type** with holes as majority. The **mass-action law** $np = n_i^2$ holds at equilibrium, so adding electrons suppresses holes. Doping with one impurity atom per $10^{7}$ silicon atoms raises conductivity by orders of magnitude.",
  r"Current has two parts: **drift** (carriers pushed by a field, $J = q(n\mu_n + p\mu_p)E$) and **diffusion** (carriers moving from high to low concentration). The PN junction exists because of the tension between them.",
 ], diagram="bands"),
 sec("The PN junction", [
  r"Join P and N material. Electrons diffuse from N to P and holes from P to N; near the interface they recombine, leaving fixed ionised atoms — positive donors on the N side, negative acceptors on the P side. This **depletion region** has an electric field that opposes further diffusion, setting up a **barrier potential** $V_0 \approx 0.7\,\text{V}$ (Si) or $0.3\,\text{V}$ (Ge), falling about $2\,\text{mV}/^\circ\text{C}$.",
  r"**Forward bias** (P to +): the external voltage cancels part of the barrier; the depletion region narrows and majority carriers cross, so current rises exponentially once $V$ exceeds the knee. **Reverse bias**: the barrier grows, the region widens, and only a tiny minority-carrier **reverse saturation current** $I_s$ flows (it roughly doubles for every $10^\circ\text{C}$). The Shockley equation summarises both:",
  r"$$I = I_s\left(e^{V/\eta V_T} - 1\right),\qquad V_T = \frac{kT}{q}\approx 26\,\text{mV at } 300\,\text{K} \tag{1.40}$$",
  r"Large reverse voltage causes **breakdown**: *Zener* (field-induced, below about 5 V, negative temperature coefficient) or *avalanche* (impact ionisation, above about 5 V, positive coefficient). Around 5–6 V they cancel, giving a temperature-stable reference.",
 ], diagram="1.4"),
 sec("Diode circuits: Zener regulation and clipping", [
  r"A **Zener diode** is doped to break down at a precise voltage $V_Z$ and run safely in reverse breakdown. In a shunt regulator a series resistor $R_s$ drops the surplus voltage: $I_S = (V_{in}-V_Z)/R_s$, split between the load $I_L = V_Z/R_L$ and the Zener $I_Z = I_S - I_L$. The Zener must always carry at least $I_{Z,\min}$ and never exceed $I_{Z,\max}$ (set by its power rating $P_Z = V_ZI_{Z,\max}$). So $R_s$ must satisfy",
  r"$$\frac{V_{in,\max}-V_Z}{I_{Z,\max}+I_{L,\min}} \le R_s \le \frac{V_{in,\min}-V_Z}{I_{Z,\min}+I_{L,\max}} \tag{1.41}$$",
  r"**Clippers** cut off the portion of a waveform above or below a level (a diode with a bias battery); **clampers** (a capacitor, diode and resistor) shift the DC level of a waveform without changing its shape. For these, use the *constant-drop model*: the diode is an open circuit below $0.7\,\text{V}$ and a $0.7\,\text{V}$ battery above it.",
 ]),
 sec("Rectifiers", [
  r"A rectifier converts AC to pulsating DC using the diode's one-way conduction. The *half-wave* circuit passes only the positive half-cycles. The *full-wave* circuit passes both — either with a centre-tapped transformer and two diodes, or a four-diode **bridge** (no tap needed, only two diodes conduct at a time).",
  r"**Half-wave efficiency.** With $i = I_m\sin\theta$ for $0<\theta<\pi$: $I_{dc} = I_m/\pi$ and $I_{rms} = I_m/2$. Then $P_{dc} = I_{dc}^2R_L$, $P_{ac} = I_{rms}^2R_L$, so",
  r"$$\eta = \frac{P_{dc}}{P_{ac}} = \frac{4}{\pi^2} = 40.6\% \tag{1.42}$$",
  r"**Full-wave:** $I_{dc} = 2I_m/\pi$, $I_{rms} = I_m/\sqrt2$, giving",
  r"$$\eta = \frac{8}{\pi^2} = 81.2\% \tag{1.43}$$",
  r"The **ripple factor** $\gamma = \sqrt{(I_{rms}/I_{dc})^2-1}$ measures the AC left in the output: $1.21$ (half-wave) and $0.482$ (full-wave). A **filter** capacitor reduces ripple; with load current $I$, the ripple is approximately $V_r \approx I/(fC)$ for half-wave and $I/(2fC)$ for full-wave. The **PIV** each diode must withstand is $V_m$ for half-wave and bridge, but $2V_m$ for the centre-tapped circuit.",
 ], diagram="rectifier", table=tab("Rectifier comparison", ["Parameter", "Half-wave", "Centre-tap FW", "Bridge FW"], [
   ["Diodes", "1", "2", "4"],
   ["$V_{dc}$", "$V_m/\\pi$", "$2V_m/\\pi$", "$2V_m/\\pi$"],
   ["Efficiency", "40.6%", "81.2%", "81.2%"],
   ["Ripple factor", "1.21", "0.482", "0.482"],
   ["Ripple frequency", "$f$", "$2f$", "$2f$"],
   ["PIV per diode", "$V_m$", "$2V_m$", "$V_m$"],
   ["Transformer", "Plain", "Centre-tapped", "Plain"],
 ])),
 sec("The bipolar junction transistor (BJT)", [
  r"A BJT is two back-to-back junctions: NPN (N–P–N) or PNP. The **emitter** is heavily doped and emits carriers; the **base** is thin and lightly doped; the **collector** is large and collects them. In the **active region** the base–emitter junction is forward biased and the base–collector junction reverse biased. Emitter electrons enter the thin base, a small fraction recombine (forming the base current), and almost all are swept across to the collector. Hence",
  r"$$I_E = I_B + I_C,\qquad I_C = \beta I_B,\qquad \alpha = \frac{I_C}{I_E} = \frac{\beta}{\beta+1},\qquad \beta = \frac{\alpha}{1-\alpha} \tag{1.44}$$",
  r"**Operating regions:** *cutoff* (both junctions reverse — switch OFF), *active* (amplifier), *saturation* (both forward, $V_{CE(sat)}\approx0.2\,\text{V}$ — switch ON). Writing KVL around the collector loop gives the **load line** $V_{CE} = V_{CC} - I_CR_C$; the intersection with the device curve is the **Q-point**. For undistorted amplification centre it so the signal swings equally towards cutoff and saturation.",
  r"**Biasing.** *Fixed bias* is simple but $\beta$-dependent. *Emitter feedback* adds $R_E$ for stability. *Voltage-divider bias* uses a stiff divider for $V_B$ and $R_E$ to set $I_E \approx (V_B-0.7)/R_E$ independently of $\beta$ — the best thermal stability and the standard choice.",
 ], diagram="bjt_curves"),
 sec("BJT configurations", [
  r"A BJT is a three-terminal device; one terminal is common to input and output. This yields three amplifier configurations with distinct personalities.",
 ], table=tab("BJT configurations", ["Property", "Common Emitter", "Common Base", "Common Collector"], [
   ["Voltage gain", "High", "High", "≈ 1"],
   ["Current gain", "High ($\\beta$)", "≈ 1 ($\\alpha$)", "High ($\\beta+1$)"],
   ["Input resistance", "Medium", "Low", "High"],
   ["Output resistance", "Medium-high", "High", "Low"],
   ["Phase shift", "$180^\\circ$", "$0^\\circ$", "$0^\\circ$"],
   ["Typical use", "General amplifier", "High-frequency, current buffer", "Buffer / emitter follower"],
 ])),
 sec("The MOSFET", [
  r"A MOSFET controls current with an electric field. A metal gate sits over an oxide insulator; the oxide means the gate draws essentially **no DC current** (input resistance $\approx\infty$). In an **n-channel enhancement** device, applying $V_{GS} > V_T$ attracts electrons to the surface and forms a conducting *channel* between source and drain.",
  r"**Triode (ohmic) region**, $V_{DS} < V_{GS}-V_T$: the channel acts as a voltage-controlled resistor. **Saturation region**, $V_{DS} \ge V_{GS}-V_T$: the channel pinches off at the drain and the current becomes nearly independent of $V_{DS}$:",
  r"$$I_D = \tfrac12 k_n\left(V_{GS}-V_T\right)^2\ \text{(saturation)},\qquad I_D = k_n\left[(V_{GS}-V_T)V_{DS} - \tfrac12V_{DS}^2\right]\ \text{(triode)} \tag{1.45}$$",
  r"Use the saturation region for amplification and the triode/cutoff regions for switching. *Depletion* MOSFETs (and JFETs) conduct at $V_{GS}=0$ and need negative bias to turn off. MOSFETs are voltage-controlled, tiny, and need almost no drive power — the reason ICs are built from them.",
 ], diagram="mosfet"),
 sec("CMOS logic", [
  r"A **CMOS** gate pairs a PMOS pull-up network with an NMOS pull-down network driven by the same inputs. In a CMOS inverter, input HIGH turns the NMOS on and the PMOS off (output LOW); input LOW does the reverse. In steady state one transistor is always off, so there is **no DC path** from $V_{DD}$ to ground and static power is nearly zero.",
  r"Power is dissipated only while switching, when the load capacitance $C_L$ is charged and discharged:",
  r"$$P_{dyn} = C_L\,V_{DD}^2\,f \tag{1.46}$$",
  r"This is why lowering $V_{DD}$ is the most effective way to cut power (it appears squared), and why clock frequency directly raises heat. CMOS has high noise margins, rail-to-rail swing and high packing density.",
 ]),
]

EX = [
 ex("Zener regulator", r"$V_{in} = 15\,\text{V}$, $V_Z = 9.1\,\text{V}$, $R_s = 220\,\Omega$, $R_L = 1\,\text{k}\Omega$. Find the currents.",
  [r"$I_S = (15-9.1)/220 = 26.8\,\text{mA}$.", r"$I_L = 9.1/1000 = 9.1\,\text{mA}$.", r"$I_Z = 26.8-9.1 = 17.7\,\text{mA}$; $P_Z = 9.1\times17.7\,\text{mA} = 161\,\text{mW}$."],
  "The Zener absorbs whatever the load does not take, holding $V_L$ fixed."),
 ex("Bridge rectifier output", r"A bridge rectifier is fed by a $12\,\text{V}$ RMS secondary into $R_L = 100\,\Omega$ (silicon diodes). Find $V_{dc}$ and $I_{dc}$ accounting for diode drops.",
  [r"$V_m = 12\sqrt2 = 16.97\,\text{V}$.", r"Two diodes conduct: peak at load $= 16.97 - 1.4 = 15.57\,\text{V}$.", r"$V_{dc} = 2\times15.57/\pi = 9.91\,\text{V}$; $I_{dc} = 99\,\text{mA}$.", r"PIV $\approx V_m = 17\,\text{V}$."],
  "Always subtract two diode drops for a bridge."),
 ex("BJT bias point", r"NPN, $\beta = 100$, $V_{CC} = 10\,\text{V}$, $R_C = 2\,\text{k}\Omega$, $I_B = 20\,\mu\text{A}$. Find $I_C$, $I_E$, $V_{CE}$.",
  [r"$I_C = \beta I_B = 2\,\text{mA}$.", r"$I_E = I_C + I_B = 2.02\,\text{mA}$.", r"$V_{CE} = 10 - 2\,\text{mA}\times2\,\text{k}\Omega = 6\,\text{V}$ — comfortably active (above $0.2\,\text{V}$)."],
  "Check $V_{CE}>0.2\,\text{V}$ to confirm the active region."),
 ex("MOSFET saturation current", r"An n-MOSFET has $k_n = 2\,\text{mA/V}^2$, $V_T = 1\,\text{V}$, $V_{GS} = 3\,\text{V}$. Find $I_D$ in saturation and the minimum $V_{DS}$ for saturation.",
  [r"$I_D = \tfrac12\times2\times(3-1)^2 = 4\,\text{mA}$.", r"Saturation requires $V_{DS}\ge V_{GS}-V_T = 2\,\text{V}$."],
  "Overdrive voltage $V_{GS}-V_T$ sets both current and the saturation boundary."),
 ex("CMOS dynamic power", r"A gate has $C_L = 50\,\text{fF}$, $V_{DD} = 1.2\,\text{V}$, switching at $1\,\text{GHz}$. Find dynamic power; then at $V_{DD} = 0.9\,\text{V}$.",
  [r"$P = 50\times10^{-15}\times1.44\times10^9 = 72\,\mu\text{W}$.", r"At $0.9\,\text{V}$: $50\text{ fF}\times0.81\times1\text{ GHz} = 40.5\,\mu\text{W}$ — a $44\%$ saving."],
  "Power scales with $V_{DD}^2$."),
]

replace("scripts/book/ch01.json", "1.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Believing a diode obeys Ohm's law.** Its V–I curve is exponential; below $\approx0.7\,\text{V}$ (Si) it barely conducts.",
  r"**Forgetting the bridge needs two drops.** Peak output is $V_m - 2V_D$, not $V_m - V_D$.",
  r"**Confusing BJT and MOSFET control.** BJT: current-controlled ($I_B$), draws base current. MOSFET: voltage-controlled ($V_{GS}$), near-zero gate current.",
  r"**Assuming CMOS uses no power.** Static power is near zero, but dynamic power $C_LV_{DD}^2f$ grows with speed.",
 ],
 bigPicture=r"Semiconductors are the materials that let us control current rather than merely carry it. A PN junction is a one-way valve; two junctions back to back give a transistor in which a small input steers a large output; and an insulated gate gives the MOSFET, which switches with an electric field and almost no current. Rectifiers, regulators, amplifiers and every digital chip are built from these three ideas.",
 keyPoints=[
  r"Barrier $0.7\,\text{V}$ (Si), $0.3\,\text{V}$ (Ge); $I_s$ doubles per $10^\circ\text{C}$; Zener $<5\,\text{V}$, avalanche $>5\,\text{V}$.",
  r"Efficiency: half-wave $40.6\%$, full-wave $81.2\%$; ripple $1.21$ / $0.482$; PIV $V_m$ (HW, bridge), $2V_m$ (centre-tap).",
  r"$I_C=\beta I_B$, $I_E=I_B+I_C$, $\alpha=\beta/(\beta+1)$; CE: $180^\circ$, CC: $A_v\approx1$, CB: wide bandwidth.",
  r"Voltage-divider bias gives the best Q-point stability.",
  r"MOSFET: triode $V_{DS}<V_{GS}-V_T$; saturation $I_D=\tfrac12k_n(V_{GS}-V_T)^2$.",
  r"CMOS: near-zero static power; $P_{dyn}=C_LV_{DD}^2f$.",
 ])
