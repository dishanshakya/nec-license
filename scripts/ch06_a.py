import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch06.json"


# ============================ 6.1 Electric field and Magnetic field ============================
S = [
 sec("Electrostatics: Coulomb's law, Gauss's law and electric potential", [
  r"Stationary electric charges create an **electric field** $\mathbf{E}$ (in $\text{V/m}$ or $\text{N/C}$) around them, defined as force per unit positive test charge. For a point charge $Q$ in a medium of permittivity $\varepsilon = \varepsilon_0 \varepsilon_r$ ($\varepsilon_0 = 8.854\times 10^{-12}\text{ F/m}$; $\varepsilon_r$ is **dimensionless**), Coulomb's law gives $\mathbf{E} = \frac{Q}{4\pi\varepsilon r^2}\hat{\mathbf{a}}_r$. Defining the **electric flux density** $\mathbf{D} = \varepsilon\mathbf{E}$ ($\text{C/m}^2$) yields **Gauss's law** — electric flux leaving any closed surface equals the enclosed charge:",
  r"$$\oint_S \mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}} \iff \nabla\cdot\mathbf{D} = \rho_v \tag{6.1}$$",
  r"Because the electrostatic field is conservative ($\nabla\times\mathbf{E} = \mathbf{0}$), we can define a scalar **electric potential** $V$ such that $\mathbf{E} = -\nabla V$ (field points downhill from high to low potential). Substituting into Gauss's law gives **Poisson's equation** $\nabla^2 V = -\rho_v/\varepsilon$ (reducing to **Laplace's equation** $\nabla^2 V = 0$ in charge-free space). A dielectric stores energy per unit volume $w_e = \frac{1}{2}\varepsilon E^2\text{ J/m}^3$.",
 ]),

 sec("Magnetostatics: Biot–Savart, Ampere's law and Lorentz force", [
  r"Moving charges (currents) create a **magnetic field** $\mathbf{H}$ ($\text{A/m}$) and magnetic flux density $\mathbf{B} = \mu\mathbf{H}$ (in tesla $\text{T} = \text{Wb/m}^2$, where $\mu = \mu_0\mu_r$, $\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$, and $\mu_r$ is **dimensionless**). The **Biot–Savart law** computes $d\mathbf{H} = \frac{I\,d\mathbf{l}\times\hat{\mathbf{a}}_R}{4\pi R^2}$; for symmetric geometries (infinite wire, solenoid, coaxial cable), **Ampere's circuital law** is far simpler:",
  r"$$\oint_C \mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}} \iff \nabla\times\mathbf{H} = \mathbf{J}, \qquad \nabla\cdot\mathbf{B} = 0 \tag{6.2}$$",
  r"$\nabla\cdot\mathbf{B} = 0$ expresses the experimental fact that **magnetic monopoles do not exist** — every magnetic field line forms a closed loop. A charge $q$ moving at velocity $\mathbf{v}$ experiences the **Lorentz force**:",
  r"$$\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B}) \tag{6.3}$$",
  r"Because $\mathbf{v}\times\mathbf{B}$ is always **perpendicular** to $\mathbf{v}$, a pure magnetic field curves a particle's trajectory but performs **zero work** and never changes its kinetic energy! Magnetic energy density is $w_m = \frac{1}{2}\mu H^2\text{ J/m}^3$.",
 ]),

 sec("Boundary conditions between two media", [
  r"Whenever an electric or magnetic field crosses an interface between Medium 1 $(\varepsilon_1, \mu_1)$ and Medium 2 $(\varepsilon_2, \mu_2)$, applying Maxwell's integral equations to an infinitesimal pillbox (for normal components) and an infinitesimal loop (for tangential components) gives the four universal **boundary conditions**:",
  r"$$E_{t1} = E_{t2}, \qquad D_{n1} - D_{n2} = \rho_s, \qquad B_{n1} = B_{n2}, \qquad H_{t1} - H_{t2} = K \tag{6.4}$$",
  r"Memorize the invariant pair: **tangential $\mathbf{E}$ and normal $\mathbf{B}$ are ALWAYS continuous** across any boundary, even if free surface charge $\rho_s$ or surface current $K$ sits on the interface. At a perfect conductor ($\mathbf{E} = \mathbf{0}$ inside), $\mathbf{E}$ outside must strike the surface strictly perpendicularly ($E_t = 0$).",
 ], table=tab("Electrostatic vs Magnetostatic duality", ["Concept", "Electric field", "Magnetic field"], [
   ["Field & Flux density", r"$\mathbf{E}$ (V/m), $\mathbf{D} = \varepsilon\mathbf{E}$ (C/m$^2$)", r"$\mathbf{H}$ (A/m), $\mathbf{B} = \mu\mathbf{H}$ (T)"],
   ["Divergence", r"$\nabla\cdot\mathbf{D} = \rho_v$", r"$\nabla\cdot\mathbf{B} = 0$ (no monopoles)"],
   ["Energy density", r"$w_e = \frac{1}{2}\varepsilon E^2$", r"$w_m = \frac{1}{2}\mu H^2$"],
   ["Always continuous", r"Tangential $E_t$", r"Normal $B_n$"],
 ])),
]

EX = [
 ex("Magnetic field inside a long wire & solenoid",
    r"Find the magnetic field intensity $H$ at radial distance $r = 0.1\text{ m}$ from an infinitely long straight wire carrying $I = 10\text{ A}$.",
    [r"By Ampere's law on a circular path of radius $r$: $H(2\pi r) = I$.",
     r"$H = \frac{I}{2\pi r} = \frac{10}{2\pi(0.1)} = \frac{50}{\pi} \approx 15.92\text{ A/m}$."],
    r"Infinite wire: $H = I/(2\pi r)$; long solenoid: $H = nI$ ($n =$ turns/meter)."),
 ex("Work done by a magnetic field on a moving electron",
    r"An electron enters a uniform $0.5\text{ T}$ magnetic field perpendicularly at $v = 2\times 10^6\text{ m/s}$. How much work does the magnetic field do after one semicircle?",
    [r"Magnetic force $\mathbf{F}_m = q(\mathbf{v}\times\mathbf{B})$ is always orthogonal to velocity $\mathbf{v}$ ($d\mathbf{l} = \mathbf{v}\,dt$).",
     r"Work $W = \int \mathbf{F}_m \cdot d\mathbf{l} = 0\text{ J}$ — the electron's speed stays unchanged."],
    "A static magnetic field NEVER does work on a moving charge."),
 ex("Electric boundary condition between two dielectrics",
    r"A charge-free interface ($\rho_s = 0$) separates air ($\varepsilon_{r1} = 1$) and glass ($\varepsilon_{r2} = 4$). If $\mathbf{E}_1 = 3\hat{\mathbf{a}}_x + 8\hat{\mathbf{a}}_z\text{ V/m}$ (with $z$ normal to the interface), find $\mathbf{E}_2$.",
    [r"Tangential component is continuous: $E_{x2} = E_{x1} = 3\text{ V/m}$.",
     r"Normal $\mathbf{D}$ is continuous ($\rho_s = 0$): $\varepsilon_1 E_{z1} = \varepsilon_2 E_{z2} \implies E_{z2} = \frac{1}{4}(8) = 2\text{ V/m}$.",
     r"Hence $\mathbf{E}_2 = 3\hat{\mathbf{a}}_x + 2\hat{\mathbf{a}}_z\text{ V/m}$."],
    "Keep tangential $E$ identical; scale normal $E$ inversely by $\varepsilon_r$."),
]

replace(P, "6.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Assigning units to $\varepsilon_r$ or $\mu_r$.** Relative permittivity and permeability are dimensionless ratios.",
  r"**Assuming $\mathbf{E}$ normal component is continuous across dielectrics.** *Normal $\mathbf{D}$* is continuous (when $\rho_s = 0$), so $E_n$ jumps by $\varepsilon_1/\varepsilon_2$.",
  r"**Computing non-zero work for a magnetic force.** $\mathbf{F}_m \perp \mathbf{v}$ always yields zero work.",
 ],
 bigPicture=r"Static electric and magnetic fields obey four elegant vector laws that govern capacitors, inductors, shielding, and dielectric interfaces — setting the stage for Maxwell's leap to time-varying electromagnetic waves.",
 keyPoints=[
  r"$\mathbf{D}=\varepsilon\mathbf{E}$, $\mathbf{B}=\mu\mathbf{H}$; $\varepsilon_0 = 8.854\times 10^{-12}\text{ F/m}$, $\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$; $\varepsilon_r, \mu_r$ are unitless.",
  r"$\nabla\cdot\mathbf{D}=\rho_v$, $\nabla\cdot\mathbf{B}=0$, $\mathbf{E}=-\nabla V$; $w_e=\frac{1}{2}\varepsilon E^2$, $w_m=\frac{1}{2}\mu H^2$.",
  r"Lorentz force $\mathbf{F} = q(\mathbf{E}+\mathbf{v}\times\mathbf{B})$ — magnetic field does zero work.",
  r"Always continuous across boundaries: tangential $E_t$ and normal $B_n$.",
 ])

# ============================ 6.2 Wave propagation and antenna ============================
S = [
 sec("Maxwell's equations, displacement current and TEM plane waves", [
  r"Static electricity and magnetism look separate, until fields vary in time. **Faraday's law** shows a time-varying $\mathbf{B}$ induces a curling $\mathbf{E}$, and Maxwell's stroke of genius was adding the **displacement current** $\partial\mathbf{D}/\partial t$ to Ampere's law so a time-varying $\mathbf{E}$ induces a curling $\mathbf{H}$:",
  r"$$\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}, \qquad \nabla\times\mathbf{H} = \mathbf{J} + \frac{\partial\mathbf{D}}{\partial t} \tag{6.5}$$",
  r"Together these two coupled equations sustain a self-propagating **Transverse Electromagnetic (TEM) wave** where $\mathbf{E} \perp \mathbf{H} \perp \mathbf{k}$ and instantaneous power flow is given by the **Poynting vector** $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ ($\text{W/m}^2$). In free space, wave speed and **intrinsic impedance** are:",
  r"$$c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 3\times 10^8\text{ m/s}, \qquad \eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 120\pi \approx 377\;\Omega \tag{6.6}$$",
  r"In a lossless dielectric $(\varepsilon_r, \mu_r)$, speed slows to $v = c/\sqrt{\mu_r\varepsilon_r}$ and $\eta = \eta_0\sqrt{\mu_r/\varepsilon_r}$. In a good conductor ($\sigma \gg \omega\varepsilon$), waves attenuate exponentially over the **skin depth** $\delta = \frac{1}{\sqrt{\pi f\mu\sigma}}$ — which is why high-frequency currents hug the outer skin of copper wires.",
 ], diagram="em_wave"),

 sec("Transmission lines, reflection, VSWR and Brewster angle", [
  r"When a wave on a transmission line of characteristic impedance $Z_0 = \sqrt{L/C}$ (lossless) strikes a load $Z_L \ne Z_0$, part of the wave reflects back, forming standing waves. The **reflection coefficient** $\Gamma$ and **Voltage Standing Wave Ratio (VSWR)** measure the mismatch:",
  r"$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}, \qquad \text{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|} \ge 1 \tag{6.7}$$",
  r"A matched load ($Z_L = Z_0$) gives $\Gamma = 0$ and $\text{VSWR} = 1$ (zero reflection, maximum power transfer); an open or short gives $|\Gamma| = 1$ and $\text{VSWR} = \infty$. A **quarter-wave transformer** ($l = \lambda/4$) of impedance $Z_q = \sqrt{Z_0 Z_L}$ matches any real load $Z_L$ to $Z_0$. For obliquely incident waves between dielectrics, parallel-polarized waves suffer **zero reflection** at the **Brewster angle** $\tan\theta_B = \sqrt{\varepsilon_2/\varepsilon_1}$.",
 ]),

 sec("Waveguides and antennas", [
  r"At microwave frequencies, coax losses grow excessive, so hollow metallic **rectangular waveguides** (dimensions $a > b$) are used. Because a hollow single-conductor tube cannot support a static potential difference, it **NEVER supports TEM mode** — only **TE** (Transverse Electric, $E_z = 0$) and **TM** (Transverse Magnetic, $H_z = 0$) modes propagate above their **cutoff frequency**. The dominant (lowest cutoff) mode is always **$\text{TE}_{10}$**:",
  r"$$f_{c,10} = \frac{c}{2a}, \qquad \lambda_{c,10} = 2a \tag{6.8}$$",
  r"An **antenna** converts guided waves into free-space EM radiation. Key figures of merit: **Directivity** $D$ (ratio of peak radiation intensity to isotropic average), **Gain** $G = \eta_{\text{rad}} D$, **Effective Aperture** $A_e = \frac{\lambda^2}{4\pi} G$, and **Friis transmission equation** $P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi R}\right)^2$. Memorize the **half-wave dipole** ($\ell = \lambda/2$): radiation resistance $R_{\text{rad}} = 73\;\Omega$, directivity $1.64$ ($2.15\text{ dBi}$); a **quarter-wave monopole** over a ground plane has $R_{\text{rad}} = 36.5\;\Omega$.",
 ]),
]

EX = [
 ex("Reflection coefficient and VSWR on a 50 Ω line",
    r"A $50\;\Omega$ coaxial line feeds a $150\;\Omega$ resistive antenna load. Find $\Gamma$, VSWR, and the percentage of incident power reflected.",
    [r"$\Gamma = \frac{150 - 50}{150 + 50} = \frac{100}{200} = 0.5$.",
     r"$\text{VSWR} = \frac{1 + 0.5}{1 - 0.5} = \frac{1.5}{0.5} = 3$.",
     r"Reflected power fraction $= |\Gamma|^2 = 0.25$ ($25\%$ reflected, $75\%$ delivered)."],
    r"Reflected power scales as $|\Gamma|^2$, NOT $|\Gamma|$."),
 ex("Rectangular waveguide dominant mode cutoff",
    r"An air-filled rectangular waveguide has inner dimensions $a = 3\text{ cm}$, $b = 1.5\text{ cm}$. Find the cutoff frequency of the dominant $\text{TE}_{10}$ mode.",
    [r"Since $a = 0.03\text{ m} > b$, dominant mode is $\text{TE}_{10}$ with $\lambda_c = 2a = 0.06\text{ m}$.",
     r"$f_{c,10} = \frac{c}{2a} = \frac{3\times 10^8}{0.06} = 5\text{ GHz}$."],
    "Signals below $5\text{ GHz}$ are evanescent (exponentially attenuated) in this waveguide."),
 ex("Skin depth scaling with frequency",
    r"Copper has a skin depth of $0.66\text{ mm}$ at $10\text{ kHz}$. What is its skin depth at $40\text{ kHz}$?",
    [r"$\delta = \frac{1}{\sqrt{\pi f\mu\sigma}} \propto \frac{1}{\sqrt{f}}$.",
     r"Quadrupling $f$ ($4\times$) reduces $\delta$ by $\sqrt{4} = 2\times \implies \delta = 0.33\text{ mm}$."],
    r"Doubling $f$ shrinks skin depth by $\sqrt{2}$; quadrupling $f$ halves skin depth."),
]

replace(P, "6.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Claiming a hollow rectangular waveguide supports TEM mode.** TEM requires at least two isolated conductors (coax, twin-lead, microstrip).",
  r"**Confusing $\text{VSWR} = 0$ with a matched line.** Minimum possible VSWR is **$1$** (when $\Gamma = 0$).",
  r"**Mixing up half-wave dipole ($73\;\Omega$) and quarter-wave monopole ($36.5\;\Omega$) radiation resistance.**",
 ],
 bigPicture=r"Maxwell's curl equations unite electricity and magnetism into light and radio waves, explaining how energy travels through free space at $3\times 10^8\text{ m/s}$, reflects off mismatched transmission lines, funnels through metallic waveguides, and radiates from antennas.",
 keyPoints=[
  r"Free space: $c = 3\times 10^8\text{ m/s}$, $\eta_0 = 120\pi \approx 377\;\Omega$; Poynting $\mathbf{S} = \mathbf{E}\times\mathbf{H}$.",
  r"Skin depth $\delta = 1/\sqrt{\pi f\mu\sigma}$; Brewster angle $\tan\theta_B = \sqrt{\varepsilon_2/\varepsilon_1}$.",
  r"$\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$, $\text{VSWR} = (1+|\Gamma|)/(1-|\Gamma|)$; $\lambda/4$ matcher $Z_q = \sqrt{Z_0 Z_L}$.",
  r"Rectangular waveguide: NO TEM; dominant mode $\text{TE}_{10}$ with $f_c = c/(2a)$. Half-wave dipole $R_{\text{rad}} = 73\;\Omega$.",
 ])

# ============================ 6.3 Communication System ============================
S = [
 sec("Why modulate? Analog AM, DSB-SC, SSB and VSB", [
  r"Baseband voice ($300\text{–}3400\text{ Hz}$) cannot be radiated efficiently — a $\lambda/4$ antenna at $3\text{ kHz}$ would be $25\text{ km}$ tall! **Modulation** shifts the message $m(t)$ onto a high-frequency carrier $A_c\cos(2\pi f_c t)$, shrinking antennas to centimetres and allowing many stations to share the spectrum via FDM.",
  r"In **Standard AM (DSB-FC)**, $s(t) = A_c[1 + m\cos(\omega_m t)]\cos(\omega_c t)$ where modulation index $m = A_m/A_c$. Bandwidth is $2 f_m$. For $m \le 1$, a cheap **diode envelope detector** recovers $m(t)$; for $m > 1$ (**overmodulation**), envelope distortion ruins envelope detection. Total power and modulation efficiency (sideband power / total power) are:",
  r"$$P_t = P_c\left(1 + \frac{m^2}{2}\right), \qquad \eta = \frac{m^2}{2 + m^2} \tag{6.9}$$",
  r"Even at $m = 1$ ($100\%$ modulation), $P_t = 1.5 P_c$ and **two-thirds of power is wasted in the carrier** ($\eta_{\max} = 33.3\%$). **DSB-SC** suppresses the carrier ($\eta = 100\%$, BW $= 2f_m$, needs synchronous/Costas receiver). **SSB** transmits only one sideband (BW $= f_m$, generated via filter or phase-shift **Hilbert transform** $H(f) = -j\,\text{sgn}(f)$). **VSB** keeps one sideband plus a vestige of the other (used in analog TV).",
 ], diagram="6.3"),

 sec("Angle modulation: FM, PM and Carson's bandwidth rule", [
  r"In **Frequency Modulation (FM)**, instantaneous frequency deviates linearly with $m(t)$: $f_i(t) = f_c + k_f m(t)$ with peak deviation $\Delta f$ and modulation index $\beta = \Delta f / f_m$. Unlike AM, FM has **constant envelope** (allowing efficient non-linear Class C power amps and limiter noise suppression). **Narrowband FM** ($\beta \ll 1$) has BW $\approx 2f_m$; **Wideband FM** ($\beta > 1$) generates an infinite spectrum of Bessel sidebands whose $98\%$-power bandwidth is given by **Carson's rule**:",
  r"$$\text{BW}_{\text{FM}} = 2(\Delta f + f_m) = 2 f_m(\beta + 1) \tag{6.10}$$",
  r"FM trades wider bandwidth for superior **noise immunity** (especially at high baseband frequencies, where **pre-emphasis** at the transmitter and **de-emphasis** at the receiver flatten triangular FM noise).",
 ], table=tab("AM vs DSB-SC vs SSB vs FM", ["Scheme", "Bandwidth", "Power efficiency", "Demodulator"], [
   ["AM (DSB-FC)", "$2 f_m$", r"$\le 33.3\%$ (carrier wastes $\ge 67\%$)", "Simple envelope detector"],
   ["DSB-SC", "$2 f_m$", "100%", "Coherent / Costas loop"],
   ["SSB-SC", "$f_m$ (minimum)", "100%", "Coherent (Hilbert / filter)"],
   ["FM (Wideband)", r"$2(\Delta f + f_m)$", "Constant envelope (high SNR)", "Limiter + discriminator / PLL"],
 ])),

 sec("Superheterodyne receiver and noise figure", [
  r"Tuning high-Q RF filters across a wide band is impractical. Every radio/TV uses the **superheterodyne** architecture: an RF amp + mixer beats the incoming signal $f_s$ with a Local Oscillator $f_{\text{LO}}$ to shift every station onto one **fixed Intermediate Frequency** $f_{\text{IF}}$ (AM radio: $455\text{ kHz}$; FM radio: $10.7\text{ MHz}$), where sharp fixed IF filters give high selectivity. With high-side injection ($f_{\text{LO}} = f_s + f_{\text{IF}}$), an unwanted **image frequency** also mixes down to $f_{\text{IF}}$ and must be rejected by the front-end RF filter:",
  r"$$f_{\text{im}} = f_s + 2 f_{\text{IF}} \tag{6.11}$$",
  r"Every active receiver stage adds internal thermal noise, quantified by **Noise Figure** $F = \text{SNR}_{\text{in}}/\text{SNR}_{\text{out}} \ge 1$ ($\text{NF}_{\text{dB}} = 10\log_{10} F \ge 0\text{ dB}$). By **Friis's cascaded noise formula**, $F_{\text{tot}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \dots$, proving that the **first LNA stage** dominates the entire receiver's noise performance.",
 ]),
]

EX = [
 ex("AM power and efficiency calculation",
    r"An AM transmitter has unmodulated carrier power $P_c = 10\text{ kW}$ and is modulated to $m = 0.8$ ($80\%$). Find total transmitted power $P_t$, total sideband power, and efficiency $\eta$.",
    [r"$P_t = P_c(1 + m^2/2) = 10(1 + 0.64/2) = 10(1.32) = 13.2\text{ kW}$.",
     r"Total sideband power $= P_t - P_c = 3.2\text{ kW}$ ($1.6\text{ kW}$ per sideband).",
     r"Efficiency $\eta = \frac{0.64}{2 + 0.64} = \frac{0.64}{2.64} \approx 24.24\%$."],
    r"At $m=1$, $P_t = 1.5 P_c$ and $\eta = 33.3\%$ — memorize both benchmark numbers."),
 ex("Commercial FM bandwidth by Carson's rule",
    r"Commercial FM broadcast uses $\Delta f = 75\text{ kHz}$ and maximum audio frequency $f_m = 15\text{ kHz}$. Find modulation index $\beta$ and Carson bandwidth.",
    [r"$\beta = \frac{\Delta f}{f_m} = \frac{75}{15} = 5$.",
     r"$\text{BW} = 2(\Delta f + f_m) = 2(75 + 15) = 180\text{ kHz}$ (leaving $20\text{ kHz}$ guard band in a $200\text{ kHz}$ channel)."],
    "Carson's rule directly explains why FM stations are spaced every $200\text{ kHz}$."),
 ex("Superheterodyne image frequency",
    r"An AM superheterodyne receiver ($f_{\text{IF}} = 455\text{ kHz}$, high-side LO) is tuned to $f_s = 1000\text{ kHz}$. Find $f_{\text{LO}}$ and the image frequency $f_{\text{im}}$.",
    [r"$f_{\text{LO}} = f_s + f_{\text{IF}} = 1000 + 455 = 1455\text{ kHz}$.",
     r"$f_{\text{im}} = f_s + 2 f_{\text{IF}} = 1000 + 910 = 1910\text{ kHz}$."],
    "Image is always separated from the desired station by $2 f_{\text{IF}}$."),
]

replace(P, "6.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Claiming AM efficiency can reach 50% at $m=1$.** Max DSB-FC efficiency is $1/(2+1) = 33.3\%$.",
  r"**Forgetting the factor of 2 in Carson's rule** ($2(\Delta f + f_m)$, not $\Delta f + f_m$) or in **image frequency** ($f_s + 2f_{\text{IF}}$).",
  r"**Thinking later stages dominate receiver noise.** By Friis's formula, the **first stage (LNA)** noise figure $F_1$ dominates.",
 ],
 bigPicture=r"Analog communication translates baseband information onto RF carriers — trading bandwidth against power efficiency and noise immunity across AM, SSB, and FM — and recovers weak microvolt signals cleanly with the superheterodyne receiver.",
 keyPoints=[
  r"AM: $P_t = P_c(1 + m^2/2)$, $\eta = m^2/(2+m^2) \le 33.3\%$; $m > 1$ causes overmodulation distortion.",
  r"SSB uses minimum bandwidth ($f_m$) via Hilbert transform $H(f) = -j\,\text{sgn}(f)$.",
  r"FM Carson's rule: $\text{BW} = 2(\Delta f + f_m) = 2f_m(\beta+1)$; pre-emphasis/de-emphasis boosts high-frequency SNR.",
  r"Superheterodyne: $f_{\text{im}} = f_s + 2f_{\text{IF}}$; Noise Figure $F = \text{SNR}_{\text{in}}/\text{SNR}_{\text{out}}$ (first stage dominates).",
 ])
