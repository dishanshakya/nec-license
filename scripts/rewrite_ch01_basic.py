#!/usr/bin/env python3
"""Rewrite subtopic 1.1 of scripts/book/ch01.json as a full textbook section
(derivations, numbered equations, diagrams, worked examples)."""
import json

P = "scripts/book/ch01.json"
d = json.load(open(P))

S = []


def sec(heading, body, diagram=None, analogy=None, table=None):
    x = {"heading": heading, "body": body}
    if diagram:
        x["diagram"] = diagram
    if analogy:
        x["analogy"] = analogy
    if table:
        x["table"] = table
    S.append(x)


sec("Electric charge", [
    r"All matter contains charged particles. **Charge is a conserved quantity**: it can be moved from place to place but never created or destroyed. Its SI unit is the **coulomb (C)**. The smallest free charge is that of the electron, $e = 1.602\times10^{-19}\,\text{C}$, so one coulomb corresponds to about $6.24\times10^{18}$ electrons.",
    r"Conservation of charge is the physical basis of **Kirchhoff's current law**, which we meet later in this section. Keep it in mind: whenever a circuit law looks arbitrary, ask what is being conserved.",
])

sec("Electric current and carrier drift", [
    r"When charges move in an organised way through a material, a **current** flows. Current is the rate at which charge crosses a given cross-section:",
    r"$$i(t) = \frac{dq}{dt}, \qquad I = \frac{Q}{t}\ \text{(steady current)}$$",
    r"The unit is the ampere: $1\,\text{A} = 1\,\text{C/s}$. By historical convention the direction of current is the direction in which *positive* charge would move, from the positive terminal to the negative terminal through the external circuit. In metals the real carriers are electrons moving the opposite way; analysis is unaffected as long as you stay consistent.",
    r"**Current in terms of carrier motion.** Take a conductor of cross-sectional area $A$ with $n$ free carriers per unit volume, each of charge $q$, moving with average drift velocity $v_d$. In time $\Delta t$, every carrier within a length $v_d\Delta t$ of a cross-section passes through it. That region has volume $A v_d\Delta t$, so the charge crossing is $\Delta Q = n q A v_d \Delta t$, and therefore",
    r"$$I = n\,q\,A\,v_d \tag{1.1}$$",
    r"The **current density** (current per unit area) is $J = I/A = n q v_d$. **Direct current (DC)** has constant magnitude and fixed direction; **alternating current (AC)** reverses periodically, usually as a sinusoid.",
], diagram="drift",
    analogy="Picture cars on a motorway. The cars' speed ($v_d$) is slow, but if the road is packed ($n$ large) and wide ($A$ large), many cars per second still pass a checkpoint. Electrons drift at fractions of a millimetre per second, yet the current is huge because $n$ is enormous.")

sec("Voltage, potential difference and EMF", [
    r"Moving a charge against an electric field requires work. The **potential difference** between two points is the work done per unit charge moving between them:",
    r"$$V = \frac{W}{Q} \tag{1.2}$$",
    r"with unit the volt, $1\,\text{V} = 1\,\text{J/C}$. Voltage is always defined *between two points*, and one point is usually chosen as the reference (ground, $0\,\text{V}$).",
    r"The **electromotive force (EMF)** $E$ of a source such as a battery is the energy the source supplies per unit charge to drive it around the complete circuit. A real source has internal resistance $r$, so when it delivers current $I$ the voltage at its terminals is",
    r"$$V_{\text{terminal}} = E - I r \tag{1.3}$$",
    r"This is lower than $E$ under load and equals $E$ only on open circuit ($I=0$).",
], diagram="source",
    analogy="Voltage is *pressure* in a water pipe, current is the *flow rate*. The EMF is the pump's rated pressure; the pump's own internal friction (internal resistance) eats some of that pressure the harder you make it work.")

sec("Resistance and Ohm's law: where it comes from", [
    r"In a conductor, free electrons are repeatedly accelerated by the field $E$ and then scatter off lattice ions. Let $\tau$ be the average time between collisions (the **relaxation time**). Between collisions an electron of mass $m$ and charge $e$ accelerates at $a = eE/m$, so the average velocity gained — the drift velocity — is",
    r"$$v_d = a\tau = \frac{e\tau}{m}E$$",
    r"Substituting into $J = n e v_d$:",
    r"$$J = \frac{n e^2\tau}{m}E = \sigma E \tag{1.4}$$",
    r"where $\sigma = n e^2\tau/m$ is the **conductivity** and $\rho = 1/\sigma$ the **resistivity**. Equation (1.4) is the *point form* of Ohm's law: current density is proportional to the applied field.",
    r"**Macroscopic form.** For a uniform conductor of length $L$ and area $A$ with potential difference $V$ across its ends, the field is $E = V/L$ and $I = JA$. Using (1.4), $I = \sigma (V/L) A$, so $V = I\,(\rho L/A)$. The factor multiplying $I$ defines the resistance:",
    r"$$R = \frac{\rho L}{A} \tag{1.5}$$",
    r"$$V = I R \tag{1.6}$$",
    r"Equation (1.6) is **Ohm's law**: at constant temperature, current through a conductor is proportional to the potential difference across it. The unit of $R$ is the ohm, $1\,\Omega = 1\,\text{V/A}$; the reciprocal $G = 1/R$ is conductance, in siemens (S). Resistance rises with length, falls with area, and depends on the material through $\rho$.",
    r"**Limitations.** Ohm's law holds only where $\tau$ (hence $\sigma$) does not depend on field or current, giving a straight V–I line through the origin. It fails for diodes, transistors, thermistors, electric arcs, gas-discharge tubes, and any component that heats appreciably with current.",
], diagram="vi",
    analogy="Resistance is a pipe packed with gravel: longer pipe (large $L$) resists more, a fatter pipe (large $A$) resists less, and the type of gravel ($\\rho$) sets how coarse the obstruction is.")

sec("Effect of temperature", [
    r"As a metal heats up, lattice vibrations grow, which reduces $\tau$ and raises resistivity. Over moderate ranges the variation is nearly linear:",
    r"$$R_T = R_0\left[1 + \alpha\,(T - T_0)\right] \tag{1.7}$$",
    r"where $\alpha$ is the temperature coefficient of resistance at $T_0$. For metals $\alpha > 0$. For carbon, electrolytes and semiconductors $\alpha < 0$, because heating releases extra carriers and this outweighs the extra scattering.",
])

sec("Electrical power and energy", [
    r"When charge $dQ$ moves through a potential difference $V$, the energy transferred is $dW = V\,dQ$. Power is the rate of energy transfer, $P = dW/dt = V\,(dQ/dt) = VI$. Combining with Ohm's law gives three equivalent forms:",
    r"$$P = VI = I^2R = \frac{V^2}{R} \tag{1.8}$$",
    r"For a resistor this power is dissipated as heat (**Joule heating**). Over time $t$ the energy is",
    r"$$W = Pt = VIt = I^2Rt \tag{1.9}$$",
    r"The SI unit is the joule, but electricity is billed in the **kilowatt-hour**: $1\,\text{kWh} = 1000\times3600 = 3.6\times10^6\,\text{J}$ — the 'unit' on your bill. Efficiency of any device is $\eta = P_{\text{out}}/P_{\text{in}} = P_{\text{out}}/(P_{\text{out}}+P_{\text{losses}})$.",
])

sec("Maximum power transfer theorem", [
    r"A practical source (EMF $E$, internal resistance $R_s$) drives a load $R_L$. The current is $I = E/(R_s+R_L)$, so the load power is",
    r"$$P_L = I^2R_L = \frac{E^2R_L}{(R_s+R_L)^2}$$",
    r"To find the load that extracts the most power, differentiate with respect to $R_L$ and set to zero:",
    r"$$\frac{dP_L}{dR_L} = E^2\,\frac{(R_s+R_L)^2 - 2R_L(R_s+R_L)}{(R_s+R_L)^4} = 0 \;\Rightarrow\; (R_s+R_L) - 2R_L = 0$$",
    r"$$R_L = R_s \tag{1.10}$$",
    r"The maximum power is $P_{\max} = E^2/(4R_s)$. At this point exactly half the total power is lost inside the source, so the efficiency is only **50%**. That is acceptable for small-signal sources (communications, audio) but never used in power systems, where efficiency matters more.",
], diagram="mpt",
    analogy="If the load is tiny, current is huge but voltage across the load collapses; if the load is huge, voltage is high but current dies. Power = $V\\times I$ peaks where the two compromise: $R_L = R_s$.")

sec("Conducting, insulating and semiconducting materials", [
    r"Materials differ enormously in how easily they conduct, and **band theory** explains why. In an isolated atom electrons occupy discrete levels. In a solid these merge into allowed *bands* separated by forbidden *gaps*. The highest filled band is the **valence band**; the next one up is the **conduction band**. Only electrons in the conduction band (or a partially filled band) can respond to a field and carry current.",
    r"**Conductors.** Bands overlap or the top band is only partly filled, so free electrons are abundant even at room temperature. Resistivity $\sim10^{-8}\,\Omega\text{m}$. Silver is best, then copper, gold, aluminium. Copper dominates wiring (conductivity, ductility, cost); aluminium is lighter and used in overhead lines; tungsten has a very high melting point (filaments); nichrome has high resistivity and resists oxidation (heating elements).",
    r"**Insulators.** A wide forbidden gap (several eV) leaves almost no electrons able to reach the conduction band. Resistivity $\sim10^{10}$–$10^{16}\,\Omega\text{m}$. Examples: rubber, glass, mica, porcelain, PVC, paper. A good insulator also needs high **dielectric strength** (kV/mm), low dielectric loss and thermal stability.",
    r"**Semiconductors.** The gap is small ($\approx1.1\,\text{eV}$ Si, $0.67\,\text{eV}$ Ge), so thermal energy lifts a few electrons across; conductivity lies between the extremes and *rises* with temperature. It can also be tuned over many orders of magnitude by **doping**, the foundation of all electronics.",
], diagram="bands")

sec("Series and parallel circuits", [
    r"**Series.** Elements are in series when connected end to end so the same current flows through each. By KVL the source voltage equals the sum of drops, $V = I(R_1+R_2+\dots+R_n)$, so",
    r"$$R_{eq} = R_1 + R_2 + \dots + R_n \tag{1.11}$$",
    r"**Voltage divider.** Since $I = V/R_{eq}$, the voltage across the $k$-th resistor is",
    r"$$V_k = V\,\frac{R_k}{R_{eq}} \tag{1.12}$$",
    r"Voltage splits in proportion to resistance; the largest resistor takes the largest share. If any element opens, the whole series circuit stops conducting.",
    r"**Parallel.** Elements are in parallel when both ends of each connect to the same two nodes, so each has the same voltage. By KCL, $I = V(1/R_1 + 1/R_2 + \dots + 1/R_n)$, hence",
    r"$$\frac{1}{R_{eq}} = \sum_{k}\frac{1}{R_k}, \quad\text{i.e. } G_{eq} = G_1+G_2+\dots+G_n \tag{1.13}$$",
    r"For two resistors, $R_{eq} = R_1R_2/(R_1+R_2)$. The equivalent is always *smaller than the smallest branch*, since each branch adds another path.",
    r"**Current divider** (two branches). The voltage across the pair is $V = I\,R_1R_2/(R_1+R_2)$, so",
    r"$$I_1 = I\,\frac{R_2}{R_1+R_2}, \qquad I_2 = I\,\frac{R_1}{R_1+R_2} \tag{1.14}$$",
    r"Note the cross-over: each branch current has the *other* resistance in the numerator, and the smaller resistor carries more current. Domestic wiring is parallel so that every appliance gets full supply voltage and works independently.",
    r"**Series–parallel networks.** Replace the innermost series or parallel group by its equivalent, redraw, repeat until one resistance remains, then work back outwards for individual currents and voltages.",
], diagram="series_parallel",
    analogy="Series: one-lane road — every car passes every toll booth, one closed booth blocks everyone. Parallel: many lanes — more lanes always means less total resistance to traffic.")

sec("Kirchhoff's laws", [
    r"Ohm's law with series–parallel reduction fails for networks with several sources or bridge-like structure. Kirchhoff's two laws apply to any lumped circuit. **Terminology:** a *node* is where two or more elements join; a *branch* is a path with one element between two nodes; a *loop* is any closed path; a *mesh* is a loop containing no other loop.",
    r"**KCL.** The algebraic sum of currents at a node is zero:",
    r"$$\sum I = 0 \quad\text{(equivalently } \sum I_{in} = \sum I_{out}) \tag{1.15}$$",
    r"*Basis:* a node has no volume and cannot store charge. Since charge is conserved, whatever flows in per second must flow out — KCL is **conservation of charge**.",
    r"**KVL.** The algebraic sum of voltages around any closed loop is zero:",
    r"$$\sum V = 0 \quad\text{(around any loop)} \tag{1.16}$$",
    r"*Basis:* the electrostatic field is conservative — the work on a unit charge taken round a closed path is zero, otherwise energy could be gained from nothing. KVL is **conservation of energy**.",
    r"**Sign convention.** Choose a direction of travel. Crossing a source from − to + is a rise ($+E$); crossing a resistor in the direction of assumed current is a drop ($-IR$). If a solved current is negative, the real current is opposite to the assumed one; the magnitude is still right.",
    r"**Mesh analysis.** For a planar network assign a circulating current to each mesh and write KVL round each. A shared branch carries the *difference* of the two mesh currents. With $b$ branches and $n$ nodes there are $b-n+1$ independent meshes, and that many equations.",
    r"**Nodal analysis.** The dual method picks a reference node and writes KCL at each other node, with branch currents as (voltage difference)$/R$. With $n$ nodes this gives $n-1$ equations — more efficient when there are fewer nodes than meshes.",
], diagram="kirchhoff")

sec("Star–delta transformation", [
    r"A bridge of five resistors is neither purely series nor parallel, so Section reductions fail. But any three resistors in a triangle (**delta, $\Delta$**) can be replaced by three in a **star (Y)** — or vice versa — without changing behaviour at the three external terminals A, B, C. This usually turns a bridge into a series–parallel network.",
    r"**Derivation.** Two networks are equivalent if the resistance between every pair of terminals is the same with the third left open. With $S = R_{AB}+R_{BC}+R_{CA}$:",
    r"$$R_A + R_B = \frac{R_{AB}(R_{BC}+R_{CA})}{S} \tag{i}$$",
    r"$$R_B + R_C = \frac{R_{BC}(R_{CA}+R_{AB})}{S} \tag{ii}$$",
    r"$$R_C + R_A = \frac{R_{CA}(R_{AB}+R_{BC})}{S} \tag{iii}$$",
    r"**Delta to star.** Add (i) and (iii), subtract (ii): $2R_A = 2R_{AB}R_{CA}/S$, and by cyclic symmetry",
    r"$$R_A = \frac{R_{AB}R_{CA}}{S},\quad R_B = \frac{R_{AB}R_{BC}}{S},\quad R_C = \frac{R_{BC}R_{CA}}{S} \tag{1.17}$$",
    r"Each star resistor equals the product of the two delta resistors adjacent to its terminal over the sum of all three.",
    r"**Star to delta.** Form $P = R_AR_B + R_BR_C + R_CR_A$ from (1.17). It simplifies to $P = R_{AB}R_{BC}R_{CA}/S$. Dividing by $R_C = R_{BC}R_{CA}/S$ gives $P/R_C = R_{AB}$, so by cyclic permutation",
    r"$$R_{AB} = \frac{P}{R_C},\quad R_{BC} = \frac{P}{R_A},\quad R_{CA} = \frac{P}{R_B} \tag{1.18}$$",
    r"i.e. $R_{AB} = R_A + R_B + R_AR_B/R_C$. Each delta resistor is the sum of pairwise star products divided by the star resistor *opposite* to it.",
    r"**Balanced case.** If $R_{AB}=R_{BC}=R_{CA}=R_\Delta$ then $S = 3R_\Delta$ and (1.17) gives",
    r"$$R_Y = \frac{R_\Delta}{3},\qquad R_\Delta = 3R_Y \tag{1.19}$$",
], diagram="star_delta",
    analogy="Think of a three-way junction: you can describe the same traffic behaviour either as three roads meeting at a roundabout (star) or as three roads linking the towns directly in a ring (delta). The towns can't tell the difference.")

sec("Classification of circuits and elements", [
    r"**Linear vs non-linear.** An element is linear if it satisfies *homogeneity* (scale the input by $k$, the output scales by $k$) and *additivity* (response to a sum is the sum of responses). Together: superposition. For a resistor, $R(i_1+i_2) = v_1+v_2$, and the V–I graph is a line through the origin. Resistors, ideal capacitors ($i=C\,dv/dt$) and ideal inductors ($v=L\,di/dt$) are linear, so superposition, Thevenin and Norton apply. A diode, $I = I_s(e^{V/V_T}-1)$, is non-linear: doubling $V$ does not double $I$. Transistors, thyristors, thermistors and saturated iron-core inductors are also non-linear; they are analysed graphically, iteratively, or by linearising about an operating point.",
    r"**Bilateral vs unilateral.** A bilateral element has a V–I characteristic symmetric about the origin, $v(i) = -v(-i)$, so terminal reversal changes nothing (R, L, C). A unilateral element (diode, rectifier, transistor) behaves differently by current direction, so polarity matters. The two classifications are independent: a bilateral element can be non-linear.",
    r"**Active vs passive.** A passive element never delivers net energy ($\int v\,i\,dt \ge 0$): it dissipates (resistor) or stores and returns it (capacitor $\tfrac12CV^2$, inductor $\tfrac12LI^2$). An active element can deliver net energy: batteries, generators, transistors, op-amps (the last two as controlled converters from a DC supply, but they provide power gain).",
    r"**Lumped vs distributed.** Lumped circuits assume each element sits at a point and signals cross the circuit instantly — valid when dimensions $\ll$ wavelength. Long lines and very high frequencies need distributed-parameter models.",
    r"**Ideal vs practical sources.** An ideal voltage source holds fixed voltage at any current ($R_s=0$); an ideal current source holds fixed current at any voltage ($R_s=\infty$). A practical voltage source ($E$ in series with $R_s$) and practical current source ($I_s = E/R_s$ in parallel with $R_s$) are equivalent at the terminals, enabling **source conversion**. **Independent** sources have self-fixed values; **dependent** (controlled) sources are set by a voltage or current elsewhere — they appear in transistor and op-amp models.",
], table={
    "caption": "Element classification at a glance",
    "headers": ["Element", "Linear", "Bilateral", "Active / Passive"],
    "rows": [
        ["Resistor, capacitor, inductor", "Yes", "Yes", "Passive"],
        ["Diode / SCR", "No", "No (unilateral)", "Passive (as a device)"],
        ["BJT / MOSFET", "No (large-signal)", "No", "Active"],
        ["Op-amp", "Linear in its linear region", "No", "Active"],
        ["Battery / generator", "—", "—", "Active"],
    ],
})

EX = [
    {"title": "Stretching a wire", "problem": r"A wire has resistance $5\,\Omega$. It is stretched uniformly to double its length. Find its new resistance.",
     "steps": [r"Volume $AL$ stays constant, so doubling $L$ halves $A$.", r"$R' = \rho\dfrac{2L}{A/2} = 4\rho\dfrac{L}{A} = 4R = 20\,\Omega$."],
     "takeaway": r"$R\propto L^2$ at fixed volume — a very common NEC trick."},
    {"title": "Cost of running a heater", "problem": r"A $1.5\,\text{kW}$ heater runs 4 h/day for 30 days at Rs. 10 per unit. Find the monthly cost.",
     "steps": [r"Energy $= 1.5\times4\times30 = 180\,\text{kWh}$.", r"Cost $= 180\times10 = $ Rs. $1800$."],
     "takeaway": "A 'unit' on the bill is exactly one kWh."},
    {"title": "Series–parallel network", "problem": r"$R_1 = 6\,\Omega$ is in series with the parallel pair $R_2 = 12\,\Omega$, $R_3 = 4\,\Omega$, across $18\,\text{V}$. Find all currents.",
     "steps": [r"Parallel part: $\dfrac{12\times4}{12+4} = 3\,\Omega$.", r"$R_{eq} = 6+3 = 9\,\Omega$, so $I = 18/9 = 2\,\text{A}$.", r"Voltage across the parallel part $= 2\times3 = 6\,\text{V}$, so $I_2 = 6/12 = 0.5\,\text{A}$, $I_3 = 6/4 = 1.5\,\text{A}$.", r"Check: $0.5+1.5 = 2\,\text{A}$ ✓ (KCL)."],
     "takeaway": "Always finish with a KCL/KVL check; it catches arithmetic slips."},
    {"title": "Two-mesh network", "problem": r"Mesh 1: $10\,\text{V}$ source and $R_1 = 2\,\Omega$. Mesh 2: $4\,\text{V}$ source (opposing the clockwise direction) and $R_3 = 3\,\Omega$. Shared branch $R_2 = 4\,\Omega$. Both mesh currents clockwise.",
     "steps": [r"Mesh 1: $10 = 2I_1 + 4(I_1 - I_2) \Rightarrow 6I_1 - 4I_2 = 10$.", r"Mesh 2: $-4 = 3I_2 + 4(I_2 - I_1) \Rightarrow -4I_1 + 7I_2 = -4$.", r"Determinant $\Delta = 6\cdot7 - (-4)(-4) = 26$.", r"$I_1 = \dfrac{10\cdot7 - (-4)(-4)}{26} = \dfrac{54}{26}\approx2.077\,\text{A}$; $I_2 = \dfrac{6(-4) - (-4)(10)}{26} = \dfrac{16}{26}\approx0.615\,\text{A}$.", r"Shared branch: $I_1 - I_2 \approx 1.46\,\text{A}$."],
     "takeaway": "Shared branches carry the difference of mesh currents."},
    {"title": "Delta to star conversion", "problem": r"Delta: $R_{AB}=10\,\Omega$, $R_{BC}=20\,\Omega$, $R_{CA}=30\,\Omega$. Find the equivalent star.",
     "steps": [r"$S = 60\,\Omega$.", r"$R_A = \dfrac{10\times30}{60} = 5\,\Omega$, $R_B = \dfrac{10\times20}{60} = 3.33\,\Omega$, $R_C = \dfrac{20\times30}{60} = 10\,\Omega$.", r"Check via (1.18): $P = 5(3.33)+3.33(10)+10(5) = 100$, so $R_{AB} = P/R_C = 10\,\Omega$ ✓."],
     "takeaway": "Convert back as a check — if you recover the delta, the star is right."},
]

sub = d["subtopics"][0]
sub["bigPicture"] = (
    "Every circuit, from a torch to a telecom exchange, rests on one idea: **charge is conserved and energy is conserved**. "
    "Current is charge flowing, voltage is the energy given to each unit of charge, and resistance is the material's opposition to that flow. "
    "Kirchhoff's laws are nothing more than those two conservation statements written for a node and a loop. Ohm's law, power, dividers, "
    "maximum power transfer and the star–delta transformation then fall out as consequences. This section builds them from the microscopic picture upwards."
)
sub["sections"] = S
sub["workedExamples"] = EX
sub["keyPoints"] = [
    r"$I = nqAv_d$; $V = W/Q$; $R = \rho L/A$; $V = IR$.",
    r"$R_T = R_0[1+\alpha(T-T_0)]$: metals $\alpha>0$; carbon, electrolytes, semiconductors $\alpha<0$.",
    r"$P = VI = I^2R = V^2/R$; $1\,\text{kWh} = 3.6\times10^6\,\text{J}$.",
    r"Max power transfer: $R_L = R_s$, $P_{\max} = E^2/4R_s$, efficiency $50\%$.",
    r"Series: $R_{eq} = \sum R$, voltage divides. Parallel: $1/R_{eq} = \sum 1/R$, current divides, $R_{eq} <$ smallest branch.",
    r"KCL = conservation of charge; KVL = conservation of energy; independent meshes $= b-n+1$; nodal equations $= n-1$.",
    r"$\Delta\to Y$: product of adjacent / sum; $Y\to\Delta$: pairwise sum / opposite; balanced $R_\Delta = 3R_Y$.",
]
sub["commonMistakes"] = [
    r"**Treating Ohm's law as universal.** It describes ohmic conductors only; diodes, transistors and thermistors do not obey it.",
    r"**Confusing current direction.** Conventional current runs + to −, electrons drift the other way; analysis only needs consistency.",
    r"**Assuming maximum power means maximum efficiency.** At $R_L = R_s$ efficiency is just $50\%$.",
]
print(len(S), "sections;", sum(len(" ".join(s["body"]).split()) for s in S), "body words")
json.dump(d, open(P, "w"), indent=2, ensure_ascii=False)
