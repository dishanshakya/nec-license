#!/usr/bin/env python3
"""Enhance subtopics 1.2-1.6: attach a figure to each key section and add
textbook-style derivation sections with numbered equations."""
import json

P = "scripts/book/ch01.json"
d = json.load(open(P))
sub = {s["id"]: s for s in d["subtopics"]}


def attach(sid, mapping):
    for i, key in mapping.items():
        sub[sid]["sections"][i]["diagram"] = key


def insert(sid, after, heading, body, analogy=None):
    x = {"heading": heading, "body": body}
    if analogy:
        x["analogy"] = analogy
    sub[sid]["sections"].insert(after + 1, x)


# ---------------- 1.2 Network theorems ----------------
attach("1.2", {1: "thevenin", 2: "mpt", 3: "1.2", 4: "power_triangle"})
insert("1.2", 1, "Derivation: why Thevenin's theorem works", [
    r"Connect a load $R_L$ to terminals $a$–$b$ of a linear network. Because the network is linear, the terminal voltage must be a straight-line function of the load current: $V_{ab} = V_{oc} - R_{th}\,I$. That is the whole proof. The intercept at $I=0$ is the **open-circuit voltage** $V_{th} = V_{oc}$, and the slope is the **Thevenin resistance**.",
    r"Setting the terminals in short circuit ($V_{ab}=0$) gives $I_{sc} = V_{oc}/R_{th}$, so",
    r"$$R_{th} = \frac{V_{oc}}{I_{sc}} \tag{1.20}$$",
    r"This is also the **Norton** equivalent: $I_N = I_{sc}$ in parallel with $R_N = R_{th}$. The load then sees $I_L = V_{th}/(R_{th}+R_L)$.",
    r"**Procedure.** (1) Remove the load. (2) Find $V_{oc}$ across the open terminals. (3) Zero all independent sources (voltage sources short, current sources open; keep dependent sources) and find $R_{ab}$, or use $V_{oc}/I_{sc}$. (4) Redraw $V_{th}$ in series with $R_{th}$ and reattach the load.",
])
insert("1.2", 4, "Derivation: series resonance and the quality factor", [
    r"For a series RLC circuit the impedance is $Z = R + j(\omega L - 1/\omega C)$. It is purely resistive when the reactances cancel, $\omega_0L = 1/\omega_0C$, which gives",
    r"$$\omega_0 = \frac{1}{\sqrt{LC}},\qquad f_0 = \frac{1}{2\pi\sqrt{LC}} \tag{1.21}$$",
    r"At resonance $Z = R$ (minimum), so current is maximum, $I_0 = V/R$. The voltage across the inductor is $I_0\omega_0L$, and relative to the source voltage this is the **quality factor**:",
    r"$$Q = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 CR} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{f_0}{BW} \tag{1.22}$$",
    r"So $V_L = V_C = Q\,V$: a high-$Q$ circuit magnifies voltage. The half-power frequencies ($I = I_0/\sqrt2$) are $f_{1,2} = f_0\left(\sqrt{1+1/4Q^2}\mp 1/2Q\right)$ and $BW = f_2 - f_1 = f_0/Q$ — higher $Q$ means a narrower, more selective response.",
], analogy="A resonant circuit is a child's swing: push at exactly its natural frequency and the amplitude builds. $Q$ says how long it keeps swinging after you stop; the less friction ($R$), the higher $Q$ and the sharper the peak.")

# ---------------- 1.3 AC fundamentals ----------------
attach("1.3", {0: "sine", 1: "sine", 2: "phasor", 3: "three_phase"})
# remove duplicate sine on sec1 (keep on first)
sub["1.3"]["sections"][1].pop("diagram", None)
insert("1.3", 1, "Derivation: RMS, average, form and peak factor", [
    r"The **RMS** (effective) value is defined by equal heating: a DC current $I_{rms}$ dissipates the same average power in $R$ as the AC current. So $I_{rms}^2R = \frac{1}{T}\int_0^T i^2R\,dt$, i.e.",
    r"$$I_{rms} = \sqrt{\frac{1}{T}\int_0^T i^2\,dt} \tag{1.23}$$",
    r"For $i = I_m\sin\omega t$: $\;I_{rms}^2 = \dfrac{I_m^2}{2\pi}\displaystyle\int_0^{2\pi}\sin^2\theta\,d\theta = \dfrac{I_m^2}{2\pi}\cdot\pi = \dfrac{I_m^2}{2}$, so",
    r"$$I_{rms} = \frac{I_m}{\sqrt2} = 0.707\,I_m \tag{1.24}$$",
    r"A full sine cycle averages to zero, so the **average value** is taken over a half cycle:",
    r"$$I_{avg} = \frac{1}{\pi}\int_0^{\pi} I_m\sin\theta\,d\theta = \frac{2I_m}{\pi} = 0.637\,I_m \tag{1.25}$$",
    r"The shape ratios follow directly: form factor $= I_{rms}/I_{avg} = 1.11$ and peak (crest) factor $= I_m/I_{rms} = 1.414$. For Nepal's $230\,\text{V}$ supply the peak is $230\sqrt2 \approx 325\,\text{V}$.",
])
insert("1.3", 4, "Derivation: why $V_L = \\sqrt3\\,V_{ph}$ in a star connection", [
    r"In a balanced system the phase voltages have equal magnitude $V_{ph}$ and are $120^\circ$ apart: $v_R = V_{ph}\angle0^\circ$, $v_Y = V_{ph}\angle{-120^\circ}$. The line voltage is their phasor difference:",
    r"$$V_{RY} = v_R - v_Y = V_{ph}\left[1 - \left(-\tfrac12 - j\tfrac{\sqrt3}{2}\right)\right] = V_{ph}\left(\tfrac32 + j\tfrac{\sqrt3}{2}\right)$$",
    r"$$|V_{RY}| = V_{ph}\sqrt{\tfrac94+\tfrac34} = \sqrt3\,V_{ph},\quad\text{leading } v_R \text{ by } 30^\circ \tag{1.26}$$",
    r"In delta the winding is directly across two lines, so $V_L = V_{ph}$, and KCL at a corner gives $I_L = \sqrt3\,I_{ph}$ by the same phasor algebra. Total power in either connection is",
    r"$$P = 3V_{ph}I_{ph}\cos\phi = \sqrt3\,V_LI_L\cos\phi \tag{1.27}$$",
])

# ---------------- 1.4 Semiconductor devices ----------------
attach("1.4", {0: "1.4", 1: "rectifier", 2: "bjt_curves", 3: "mosfet"})
insert("1.4", 1, "Derivation: rectifier efficiency and ripple", [
    r"For a half-wave rectifier with $v = V_m\sin\omega t$ and load $R_L$ (ideal diode), the DC (average) current is $I_{dc} = I_m/\pi$ and the RMS current is $I_{rms} = I_m/2$. DC output power is $P_{dc} = I_{dc}^2R_L = I_m^2R_L/\pi^2$; AC input power is $P_{ac} = I_{rms}^2R_L = I_m^2R_L/4$. Hence",
    r"$$\eta = \frac{P_{dc}}{P_{ac}} = \frac{4}{\pi^2} = 40.6\% \quad(\text{half-wave}) \tag{1.28}$$",
    r"For full-wave (centre-tap or bridge) $I_{dc} = 2I_m/\pi$ and $I_{rms} = I_m/\sqrt2$, giving",
    r"$$\eta = \frac{8}{\pi^2} = 81.2\% \quad(\text{full-wave}) \tag{1.29}$$",
    r"The **ripple factor** $\gamma = \sqrt{(I_{rms}/I_{dc})^2 - 1}$ equals $1.21$ for half-wave and $0.482$ for full-wave. The **PIV** (peak inverse voltage) is $V_m$ for half-wave and bridge, but $2V_m$ for the centre-tapped full-wave circuit.",
])
insert("1.4", 3, "BJT relations and the Q-point", [
    r"For a BJT in the active region the emitter junction is forward biased and the collector junction reverse biased. The terminal currents obey",
    r"$$I_E = I_B + I_C,\qquad I_C = \beta I_B,\qquad \alpha = \frac{I_C}{I_E} = \frac{\beta}{\beta+1} \tag{1.30}$$",
    r"Writing KVL around the collector loop gives the **load line** $V_{CE} = V_{CC} - I_CR_C$. Its intersection with the device curve for the chosen $I_B$ is the **Q-point**. Centre it so the signal can swing equally towards cutoff (top clipping) and saturation (bottom clipping). Voltage-divider bias holds the Q-point steady against changes in $\beta$ and temperature.",
])

# ---------------- 1.5 Signal generator ----------------
attach("1.5", {0: "barkhausen", 3: "schmitt"})
insert("1.5", 0, "Derivation: the Barkhausen criterion", [
    r"An amplifier of gain $A$ with a feedback network $\beta$ added in phase has closed-loop gain",
    r"$$A_f = \frac{A}{1 - A\beta} \tag{1.31}$$",
    r"Oscillation means an output with **no input**, so $A_f \to \infty$, i.e. the denominator must vanish: $A\beta = 1$. As a complex number this demands two conditions: $|A\beta| = 1$ and a loop phase shift of $0^\circ$ or $360^\circ$. If $|A\beta|<1$ the oscillation dies; if $>1$ it grows until the amplifier saturates and clips, so practical designs start slightly above 1 and let non-linearity trim the amplitude.",
    r"The feedback network fixes *when* the phase condition holds, hence the frequency: RC phase-shift $f = 1/(2\pi RC\sqrt6)$ with $|A|\ge29$; Wien bridge $f = 1/(2\pi RC)$ with $A\ge3$; Hartley $f = 1/(2\pi\sqrt{(L_1+L_2)C})$; Colpitts $f = 1/(2\pi\sqrt{L\,C_1C_2/(C_1+C_2)})$.",
])

# ---------------- 1.6 Amplifiers ----------------
attach("1.6", {0: "amp_classes", 4: "integrator"})
insert("1.6", 2, "Derivation: inverting and non-inverting gain", [
    r"With negative feedback and very large open-loop gain, the op-amp keeps its two inputs at (almost) the same voltage — the **virtual short** — and draws (almost) no input current. These two golden rules are enough to derive everything.",
    r"**Inverting.** The $+$ input is grounded, so the $-$ node is a virtual ground. The input current $V_{in}/R_{in}$ cannot enter the op-amp, so it all flows through $R_f$, dropping $-V_{out}$ there:",
    r"$$\frac{V_{in}}{R_{in}} = -\frac{V_{out}}{R_f}\;\Rightarrow\; A_v = -\frac{R_f}{R_{in}} \tag{1.32}$$",
    r"**Non-inverting.** $V_{in}$ appears at the $-$ node through the divider $R_{in}$ & $R_f$: $V_{in} = V_{out}\,\dfrac{R_{in}}{R_{in}+R_f}$, so",
    r"$$A_v = 1 + \frac{R_f}{R_{in}} \tag{1.33}$$",
    r"Setting $R_f = 0$ gives the **buffer** (unity gain, very high input resistance). For an inverting integrator replace $R_f$ with a capacitor: $i = V_{in}/R = -C\,dV_{out}/dt$, so $V_{out} = -\frac1{RC}\int V_{in}\,dt$; swapping $R$ and $C$ gives the differentiator $V_{out} = -RC\,dV_{in}/dt$.",
])
# put inverting diagram on the new derivation section
for s in sub["1.6"]["sections"]:
    if s["heading"].startswith("Derivation: inverting"):
        s["diagram"] = "opamp_inv"

# 1.2,1.4,1.6 legacy single diagram now redundant but harmless (skipped when sections carry diagrams)
json.dump(d, open(P, "w"), indent=2, ensure_ascii=False)
for sid in ["1.2", "1.3", "1.4", "1.5", "1.6"]:
    print(sid, len(sub[sid]["sections"]), "sections", sum(1 for s in sub[sid]["sections"] if s.get("diagram")), "figs")
