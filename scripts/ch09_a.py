import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch09.json"


# ============================ 9.1 Telecommunication and wireless communication ============================
S = [
 sec("Cellular concept, frequency reuse and co-channel interference", [
  r"Radio spectrum is scarce. Instead of blasting one giant high-power transmitter over an entire city, **cellular networks** carve coverage into hexagonal **cells** (macrocells $1\text{–}30\text{ km}$, microcells $0.1\text{–}1\text{ km}$, picocells/femtocells indoors) and **reuse the same frequencies** in cells separated by reuse distance $D$. Grouping $N$ cells into a **cluster** that uses the entire allocated spectrum once requires valid cluster sizes:",
  r"$$N = i^2 + ij + j^2 \in \{1, 3, 4, 7, 9, 12, \dots\}, \qquad \frac{D}{R} = \sqrt{3N} \tag{9.1}$$",
  r"Smaller $N$ increases network capacity, but pulls interfering co-channel cells closer. With $i_0 = 6$ first-tier co-channel interferers and path-loss exponent $n$ ($2$ in free space, $3\text{–}4$ in urban areas), the **Signal-to-Interference Ratio (SIR)** is:",
  r"$$\frac{S}{I} \approx \frac{(D/R)^n}{i_0} = \frac{(\sqrt{3N})^n}{i_0} \tag{9.2}$$",
  r"Capacity can be boosted further by **cell splitting** (shrinking radius $R$) and **cell sectoring** ($120^\circ$ directional antennas cut $i_0$ from $6$ down to $2$).",
 ], diagram="9.1"),

 sec("Radio propagation, path loss and fading (Rayleigh vs Rician)", [
  r"In free space, received signal power falls as the square of distance and frequency (**Free-Space Path Loss**): $\text{FSPL} = \left(\frac{4\pi d}{\lambda}\right)^2 = \left(\frac{4\pi d f}{c}\right)^2$. In real urban environments, buildings cause **reflection, diffraction, and scattering**, producing **large-scale shadowing** (log-normal) and **small-scale multipath fading**.",
  r"When there is **no direct Line-of-Sight (NLOS)** path and many scattered waves interfere, the received envelope follows a **Rayleigh distribution** ('Rayleigh = No direct Ray'). When a strong direct **Line-of-Sight (LOS)** component dominates over scattered paths (Rician factor $K > 0$), it follows a **Rician distribution** ('Rician = Rich LOS').",
 ]),

 sec("Handover (Handoff) and wireless generations (2G → 5G)", [
  r"As a mobile user crosses a cell boundary, **handover** transfers the call seamlessly. **Hard handover** (*break-before-make*, used in GSM/LTE) drops the old link before connecting to the new one; **Soft handover** (*make-before-break*, used in CDMA/WCDMA) maintains simultaneous links to two base stations during transition. Mobile generations evolved from **2G GSM** (FDMA/TDMA, 200 kHz channels, GMSK) → **3G UMTS/WCDMA** (CDMA) → **4G LTE** (OFDMA downlink, SC-FDMA uplink, all-IP) → **5G NR** (mmWave, Massive MIMO, ultra-low latency).",
 ]),
]

EX = [
 ex("Cellular reuse distance and SIR",
    r"A cellular system uses cluster size $N = 7$, cell radius $R = 2\text{ km}$, path-loss exponent $n = 4$, and $i_0 = 6$ first-tier interferers. Find reuse distance $D$ and $S/I$ in dB.",
    [r"$D/R = \sqrt{3N} = \sqrt{21} \approx 4.583 \implies D = 4.583 \times 2 \approx 9.17\text{ km}$.",
     r"$S/I = \frac{(\sqrt{21})^4}{6} = \frac{21^2}{6} = \frac{441}{6} = 73.5$.",
     r"In dB: $10\log_{10}(73.5) \approx 18.66\text{ dB}$ (exceeds AMPS/GSM $18\text{ dB}$ threshold!)."],
    r"Cluster $N = 7$ is the classic textbook design because $S/I \approx 18.7\text{ dB}$ at $n = 4$."),
 ex("Valid vs invalid cluster sizes",
    r"Which of $N = 5, 7, 10, 12$ are valid hexagonal cellular cluster sizes?",
    [r"Check $N = i^2 + ij + j^2$ for non-negative integers $i, j$:",
     r"$7 = 2^2 + 2(1) + 1^2$ ✓; $12 = 2^2 + 2(2) + 2^2$ ✓.",
     r"$5$ and $10$ cannot be written in this form → **invalid**."],
    "Memorize the valid sequence: $1, 3, 4, 7, 9, 12, 13, 16, 19, 21$."),
 ex("FSPL scaling with distance and frequency",
    r"If both the link distance $d$ and carrier frequency $f$ are doubled, by how many dB does Free-Space Path Loss increase?",
    [r"$\text{FSPL} \propto (d\cdot f)^2$. Doubling both multiplies $df$ by $4$, so FSPL increases by $4^2 = 16\times$.",
     r"In dB: $10\log_{10}(16) \approx +12\text{ dB}$ ($+6\text{ dB}$ from doubling $d$, $+6\text{ dB}$ from doubling $f$)."],
    "Doubling either $d$ or $f$ alone adds $+6\text{ dB}$ to FSPL."),
]

replace(P, "9.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Mixing up Rayleigh (NLOS, no direct ray) and Rician (strong direct LOS, $K>0$).**",
  r"**Claiming GSM/LTE use soft handover.** Hard handover = break-before-make (GSM/LTE); Soft = make-before-break (CDMA).",
  r"**Picking invalid cluster sizes like $N = 5$ or $N = 6$.** Must satisfy $N = i^2 + ij + j^2$.",
 ],
 bigPicture=r"Cellular engineering multiplies limited radio spectrum across millions of subscribers by tiling space into frequency-reusing cells, taming multipath fading, and handing active calls smoothly across cell boundaries.",
 keyPoints=[
  r"Cluster size $N = i^2 + ij + j^2$ ($1,3,4,7,9,12,\dots$); $D/R = \sqrt{3N}$; $S/I \approx (\sqrt{3N})^n / i_0$.",
  r"$\text{FSPL} = (4\pi df/c)^2$; Rayleigh = NLOS; Rician = LOS ($K > 0$).",
  r"Hard handover = break-before-make (GSM/LTE); Soft handover = make-before-break (CDMA).",
 ])

# ============================ 9.2 Equalization and diversity techniques ============================
S = [
 sec("Multipath delay spread, coherence bandwidth and equalization", [
  r"When multipath echoes arrive spread over an **RMS delay spread $\sigma_\tau$**, the channel's **Coherence Bandwidth** is $B_c \approx \frac{1}{5\sigma_\tau}$. If signal bandwidth $B_s > B_c$ (equivalently symbol period $T_s < \sigma_\tau$), different frequencies fade independently (**frequency-selective fading**), smearing symbols into **Inter-Symbol Interference (ISI)**.",
  r"**Equalizers** undo channel distortion $H_c(f)$ at the receiver. A **Zero-Forcing (ZF)** linear equalizer simply inverts the channel ($H_{\text{ZF}}(f) = 1/H_c(f)$) — completely eliminating ISI, but catastrophically **amplifying noise** wherever $|H_c(f)|$ has a deep spectral null! An **MMSE (Minimum Mean Square Error)** equalizer trades tiny residual ISI to curb noise blow-up:",
  r"$$H_{\text{ZF}}(f) = \frac{1}{H_c(f)}, \qquad H_{\text{MMSE}}(f) = \frac{H_c^*(f)}{|H_c(f)|^2 + N_0/E_s} \tag{9.3}$$",
  r"A **Decision Feedback Equalizer (DFE)** cancels post-cursor ISI using past hard decisions *without* noise amplification. Adaptive equalizers track time-varying mobile channels using **LMS** ($O(N)$ complexity, slow convergence) or **RLS** ($O(N^2)$ complexity, fast convergence).",
 ]),

 sec("Diversity techniques and combining (SC, EGC, MRC)", [
  r"Equalization fights ISI; **diversity** fights deep fades by sending the same information over $M$ *independently fading* paths so the odds all $M$ fade simultaneously plummet exponentially ($p^M$). Diversity domains include **Space** (multiple antennas separated by $\ge \lambda/2$, MIMO), **Frequency** (different carriers separated by $> B_c$), **Time** (coding + **interleaving** spreads burst errors across time!), **Polarization**, and **Angle**.",
  r"At the receiver, three linear combiners merge the $M$ diversity branches, strictly ranked in SNR performance as **$\text{MRC} > \text{EGC} > \text{SC}$**: **Selection Combining (SC)** picks only the strongest branch; **Equal Gain Combining (EGC)** co-phases all branches and sums them equally; **Maximal Ratio Combining (MRC)** co-phases and weights each branch by its amplitude/SNR, achieving the exact sum of branch SNRs:",
  r"$$\text{SNR}_{\text{MRC}} = \sum_{i=1}^{M} \text{SNR}_i \tag{9.4}$$",
 ], table=tab("Diversity combining schemes compared", ["Combiner", "Weighting", "Output SNR", "Complexity"], [
   ["**SC** (Selection)", "Pick max branch only", r"$\max_i(\text{SNR}_i)$", "Lowest (1 RF chain)"],
   ["**EGC** (Equal Gain)", "Co-phase, unit weight", "Between SC and MRC", "Medium"],
   ["**MRC** (Maximal Ratio)", r"Co-phase + weight $\propto a_i$", r"**$\sum_{i=1}^M \text{SNR}_i$ (optimal)**", "Highest (needs CSI)"],
 ])),

 sec("RAKE receiver and OFDM", [
  r"Wideband CDMA turns multipath from foe into friend with a **RAKE receiver**: parallel correlator 'fingers' lock onto distinct delayed multipath echoes and merge them via MRC (**path diversity**). Modern 4G/5G/Wi-Fi bypasses complex time-domain equalizers altogether using **OFDM** — splitting a wideband frequency-selective channel into hundreds of narrow flat-fading orthogonal subcarriers separated by a **Cyclic Prefix** ($T_{\text{CP}} > \tau_{\max}$), reducing equalization to one complex division per subcarrier.",
 ]),
]

EX = [
 ex("Coherence bandwidth and fading type",
    r"An urban wireless channel has RMS delay spread $\sigma_\tau = 1\text{ }\mu\text{s}$. Estimate its coherence bandwidth $B_c$ and classify fading for (a) a $30\text{ kHz}$ voice signal and (b) a $2\text{ MHz}$ wideband signal.",
    [r"$B_c \approx \frac{1}{5\sigma_\tau} = \frac{1}{5 \times 10^{-6}} = 200\text{ kHz}$.",
     r"(a) $30\text{ kHz} < 200\text{ kHz}$ → **Flat fading** (no ISI).",
     r"(b) $2\text{ MHz} > 200\text{ kHz}$ → **Frequency-selective fading** (requires equalizer or OFDM)."],
    "Flat fading if $B_s < B_c$; frequency-selective fading if $B_s > B_c$."),
 ex("MRC vs SC output SNR",
    r"A 3-branch diversity receiver measures branch linear SNRs of $4$, $6$, and $10$. Compare output SNR under SC vs MRC.",
    [r"Selection Combining (SC): $\max(4, 6, 10) = 10$ ($10\text{ dB}$).",
     r"Maximal Ratio Combining (MRC): $4 + 6 + 10 = 20$ ($13.01\text{ dB}$ — double the SNR of SC!)."],
    "MRC sums linear SNRs (never sum dB values directly!)."),
 ex("Zero-Forcing vs MMSE at a spectral null",
    r"Why does MMSE outperform Zero-Forcing when a channel has $|H_c(f_0)| \approx 0$?",
    [r"At $|H_c(f_0)| \to 0$, $H_{\text{ZF}}(f_0) = 1/H_c(f_0) \to \infty$, amplifying receiver thermal noise massively.",
     r"In $H_{\text{MMSE}} = H_c^*/(|H_c|^2 + N_0/E_s)$, the noise term $N_0/E_s$ keeps the denominator strictly positive, preventing noise explosion."],
    "ZF kills ISI at all costs; MMSE balances ISI against noise enhancement."),
]

replace(P, "9.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Adding dB values directly in MRC.** Convert each branch SNR from dB to linear, sum them, then convert back to dB.",
  r"**Confusing LMS ($O(N)$, slow) and RLS ($O(N^2)$, fast) adaptive equalizers.**",
  r"**Forgetting that interleaving provides TIME diversity** against burst fades.",
 ],
 bigPicture=r"Wireless channels twist and fade signals unpredictably: equalizers (ZF, MMSE, DFE) untangle inter-symbol interference, while diversity combiners (MRC > EGC > SC) and OFDM turn multipath from a liability into rock-solid reliability.",
 keyPoints=[
  r"$B_c \approx 1/(5\sigma_\tau)$; $B_s > B_c \implies$ frequency-selective fading (ISI).",
  r"ZF $= 1/H_c(f)$ (amplifies noise at nulls); MMSE $= H_c^*/(|H_c|^2 + N_0/E_s)$; DFE cancels post-cursor ISI.",
  r"Diversity ranking: $\text{MRC} > \text{EGC} > \text{SC}$; $\text{SNR}_{\text{MRC}} = \sum \text{SNR}_i$; Interleaving = time diversity.",
 ])

# ============================ 9.3 Switching systems and Traffic engineering ============================
S = [
 sec("Digital switching matrices: Space, Time and T-S-T exchanges", [
  r"A telephone exchange connects any of $N$ incoming lines to any of $N$ outgoing lines. A single-stage $N\times N$ crossbar requires $N^2$ crosspoints — infeasible for $N = 100{,}000$. **Multi-stage switching** slashes crosspoints while keeping blocking near zero (Clos theorem).",
  r"Modern digital PCM exchanges combine two primitives: a **Space (S) switch** routes samples between different physical highways within the *same* time slot, while a **Time (T) switch (Time-Slot Interchange, TSI)** writes incoming TDM samples into RAM and reads them out in a different time slot. Cascading them yields **T-S-T** or **S-T-S** networks; **T-S-T** dominates modern exchanges because RAM-based T-stages are far cheaper, denser, and easier to scale than crossbar S-stages.",
 ], diagram="tst_switch"),

 sec("Teletraffic engineering: Erlangs, CCS and Grade of Service", [
  r"Networks cannot afford a dedicated trunk for every subscriber simultaneously — they rely on statistical sharing. **Traffic Intensity ($A$)**, measured in dimensionless **Erlangs** (1 Erlang = one circuit occupied continuously for 1 hour = **36 CCS**, where $1\text{ CCS} = 100$ call-seconds/hr), equals call arrival rate $\lambda$ times mean holding time $h$ (in matching time units!):",
  r"$$A = \lambda \cdot h \;\text{ Erlangs}, \qquad 1\text{ Erlang} = 36\text{ CCS}, \qquad \text{GoS} = \frac{\text{Blocked Calls}}{\text{Total Offered Calls}} \tag{9.5}$$",
  r"Busy-Hour Call Attempts (BHCA) and **Grade of Service (GoS)** (blocking probability, typically $0.01$ or $1\%$ in PSTN) size the number of trunks $C$.",
 ]),

 sec("Erlang-B (Lost Calls Cleared) vs Erlang-C (Lost Calls Delayed)", [
  r"For Poisson call arrivals and exponential holding times across $C$ trunks carrying offered traffic $A$ Erlangs, two landmark formulas govern system dimensioning:",
  r"**Erlang-B (Blocked Calls Cleared — no waiting queue):** if all $C$ trunks are busy, a new call is immediately dropped/blocked (PSTN trunks, cellular voice channels):",
  r"$$B(C, A) = \frac{A^C / C!}{\sum_{k=0}^{C} A^k / k!} \tag{9.6}$$",
  r"**Erlang-C (Blocked Calls Delayed — infinite queue):** if all $C$ agents are busy, callers wait in a queue (call centers, customer support desks), requiring utilization $\rho = A/C < 1$ for queue stability. **Carried traffic** is $A_c = A(1 - B)$.",
 ], table=tab("Erlang-B vs Erlang-C traffic models", ["Model", "When all $C$ servers busy", "Typical application"], [
   ["**Erlang-B**", "Call is **Blocked / Dropped** (no queue)", "PSTN trunks, cellular channels"],
   ["**Erlang-C**", "Call is **Queued / Delayed** (waits)", "Call centers, help desks ($A < C$)"],
 ])),
]

EX = [
 ex("Traffic intensity in Erlangs and CCS",
    r"During the busy hour, an exchange receives $\lambda = 300$ calls/hour with an average holding time of $h = 3$ minutes. Find offered traffic $A$ in Erlangs and CCS.",
    [r"Convert holding time to hours: $h = 3 / 60 = 0.05\text{ hours}$.",
     r"$A = \lambda \cdot h = 300 \times 0.05 = 15\text{ Erlangs}$.",
     r"In CCS: $15 \times 36 = 540\text{ CCS}$."],
    r"Always match units of $\lambda$ and $h$ (calls/hr × hr, or calls/min × min)!"),
 ex("Erlang-B blocking probability for $C = 2$ trunks",
    r"A small office PBX has $C = 2$ outgoing trunks and offered traffic $A = 1$ Erlang. Compute the Erlang-B blocking probability $B(2, 1)$.",
    [r"Numerator: $A^2/2! = 1^2 / 2 = 0.5$.",
     r"Denominator: $1 + \frac{1^1}{1!} + \frac{1^2}{2!} = 1 + 1 + 0.5 = 2.5$.",
     r"$B(2, 1) = \frac{0.5}{2.5} = 0.20$ ($20\%$ of calls blocked)."],
    "Carried traffic $= A(1 - B) = 1(0.8) = 0.8$ Erlangs."),
 ex("Grade of Service from call counts",
    r"Out of $2{,}500$ calls offered in a busy hour, $50$ are blocked. Find GoS and carried calls.",
    [r"$\text{GoS} = \frac{50}{2500} = 0.02$ ($2\%$ blocking).",
     r"Carried calls $= 2500 - 50 = 2{,}450$ calls."],
    r"Lower GoS means *better* service (e.g., $\text{GoS} = 0.005$ beats $0.02$)."),
]

replace(P, "9.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Forgetting to convert holding time from minutes to hours** when $\lambda$ is in calls/hour.",
  r"**Swapping Erlang-B (Blocked/dropped) and Erlang-C (Call-center queued).**",
  r"**Thinking higher GoS means better quality.** GoS is *blocking probability*, so smaller GoS is better.",
 ],
 bigPicture=r"Telecom switching and traffic theory let exchanges serve hundreds of thousands of subscribers over a fraction of the trunks — using T-S-T digital matrices and Erlang's queueing formulas to guarantee low blocking during peak busy hours.",
 keyPoints=[
  r"T-S-T digital exchanges dominate over S-T-S because RAM-based Time stages are cheap and scalable.",
  r"$A = \lambda h$ Erlangs; $1\text{ Erlang} = 36\text{ CCS}$; $\text{GoS} = \text{Blocked}/\text{Offered}$.",
  r"Erlang-B = blocked/dropped (no queue); Erlang-C = queued/delayed (call centers).",
 ])
