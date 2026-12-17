import json
from pathlib import Path

LATEX_FORMULAS = {
    "1.1": [
        r"Ohm's Law & Power: $V = I R, \quad P = V I = I^2 R = \frac{V^2}{R}$",
        r"Voltage & Current Divider: $V_1 = V \frac{R_1}{R_1 + R_2}, \quad I_1 = I \frac{R_2}{R_1 + R_2}$",
        r"Delta to Star ($\Delta \to Y$): $R_a = \frac{R_{ab} R_{ca}}{R_{ab} + R_{bc} + R_{ca}}$",
        r"Star to Delta ($Y \to \Delta$): $R_{ab} = R_a + R_b + \frac{R_a R_b}{R_c}, \quad R_\Delta = 3 R_Y\text{ (equal }R\text{)}$",
    ],
    "1.2": [
        r"Max Power Transfer (DC): $P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}$ at $R_L = R_{\text{th}}$ ($\eta = 50\%$)",
        r"Resonant Frequency: $f_0 = \frac{1}{2\pi\sqrt{LC}}$",
        r"Series RLC Quality Factor: $Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{f_0}{\text{BW}}$",
        r"AC Power Triangle: $S = VI\text{ (VA)}, \quad P = VI\cos\phi\text{ (W)}, \quad Q = VI\sin\phi\text{ (VAR)}, \quad S^2 = P^2 + Q^2$",
    ],
    "1.3": [
        r"Sine Wave: $V_{\text{rms}} = \frac{V_m}{\sqrt{2}} \approx 0.707\,V_m, \quad V_{\text{avg}} = \frac{2 V_m}{\pi} \approx 0.637\,V_m$",
        r"Form & Peak Factors: $\text{FF} = \frac{V_{\text{rms}}}{V_{\text{avg}}} = 1.11, \quad \text{PF} = \frac{V_m}{V_{\text{rms}}} = \sqrt{2} \approx 1.414$",
        r"3-Phase Relations: Star ($Y$): $V_L = \sqrt{3}\,V_{\text{ph}},\ I_L = I_{\text{ph}}$  |  Delta ($\Delta$): $V_L = V_{\text{ph}},\ I_L = \sqrt{3}\,I_{\text{ph}}$",
        r"3-Phase Power ($Y$ or $\Delta$): $P = \sqrt{3}\,V_L I_L \cos\phi = 3 V_{\text{ph}} I_{\text{ph}} \cos\phi$",
    ],
    "1.4": [
        r"BJT Currents: $I_E = I_B + I_C, \quad I_C = \beta I_B, \quad \alpha = \frac{\beta}{\beta + 1}$",
        r"Rectifier Ripple Factor ($\gamma$): Half-Wave $= 1.21$  |  Full-Wave $= 0.482$",
        r"MOSFET Saturation Current: $I_D = \frac{1}{2} k_n (V_{GS} - V_T)^2$",
        r"CMOS Dynamic Power: $P_{\text{dyn}} = C_L V_{DD}^2 f$",
    ],
    "1.5": [
        r"Barkhausen Criterion: $|A\beta| = 1 \quad \text{and} \quad \angle(A\beta) = 0^\circ \text{ or } 360^\circ$",
        r"RC Phase-Shift Oscillator: $f = \frac{1}{2\pi R C \sqrt{6}} \quad (|A| \ge 29)$",
        r"Wien Bridge Oscillator: $f = \frac{1}{2\pi R C} \quad (|A| \ge 3)$",
        r"LC Oscillators: Hartley $f = \frac{1}{2\pi\sqrt{(L_1 + L_2)C}}$  |  Colpitts $f = \frac{1}{2\pi\sqrt{L\,\frac{C_1 C_2}{C_1 + C_2}}}$",
    ],
    "1.6": [
        r"Op-Amp Gain: Inverting $A_v = -\frac{R_f}{R_{\text{in}}}$  |  Non-Inverting $A_v = 1 + \frac{R_f}{R_{\text{in}}}$",
        r"CMRR: $\text{CMRR} = \frac{A_d}{A_{cm}}, \quad \text{CMRR}_{\text{dB}} = 20\log_{10}\!\left(\frac{A_d}{A_{cm}}\right)$",
        r"Slew Rate: $\text{SR} = \left.\frac{dV_{\text{out}}}{dt}\right|_{\max} = 2\pi f_{\max} V_{\text{peak}} \;\; (\text{V}/\mu\text{s})$",
        r"Op-Amp Calculus: Integrator $V_{\text{out}} = -\frac{1}{RC}\int V_{\text{in}}\,dt$  |  Differentiator $V_{\text{out}} = -RC\frac{dV_{\text{in}}}{dt}$",
    ],
    "2.1": [
        r"De Morgan's Laws: $\overline{A + B} = \bar{A}\cdot\bar{B}, \quad \overline{A \cdot B} = \bar{A} + \bar{B}$",
        r"Binary $\leftrightarrow$ Gray: $G_n = B_n,\; G_i = B_{i+1} \oplus B_i$  |  $B_n = G_n,\; B_i = B_{i+1} \oplus G_i$",
        r"TTL (5 V) Levels: $V_{IH} \ge 2.0\text{ V},\; V_{IL} \le 0.8\text{ V},\; V_{OH} \ge 2.4\text{ V},\; V_{OL} \le 0.4\text{ V}$ ($\text{NM} = 0.4\text{ V}$)",
    ],
    "2.2": [
        r"Half Adder: $S = A \oplus B, \quad C = A \cdot B$",
        r"Full Adder: $S = A \oplus B \oplus C_{\text{in}}, \quad C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$",
        r"Carry Look-Ahead (CLA): $G_i = A_i B_i, \quad P_i = A_i \oplus B_i, \quad C_{i+1} = G_i + P_i C_i$",
        r"$n$-bit 2's Complement Range: $[-2^{n-1},\; 2^{n-1} - 1]$ (8-bit: $-128$ to $+127$)",
    ],
    "2.3": [
        r"Flip-Flop Next State: JK: $Q^+ = J\bar{Q} + \bar{K}Q$  |  SR: $Q^+ = S + \bar{R}Q\;(SR=0)$  |  D: $Q^+ = D$  |  T: $Q^+ = T \oplus Q$",
        r"MOD-$N$ Counter: needs $n$ flip-flops where $2^{n-1} < N \le 2^n$ (e.g., MOD-10 needs $n = 4$)",
        r"Counter Output Frequency: $f_{\text{out}} = \frac{f_{\text{clk}}}{N}$",
        r"Max Clock Frequency: Ripple $f_{\max} = \frac{1}{n\,t_{pd}}$  |  Synchronous $f_{\max} = \frac{1}{t_{pd} + t_{\text{gate}}}$",
    ],
    "2.4": [
        r"Addressable Memory: $2^{\text{address lines}}\text{ bytes}$ — 8085: $2^{16} = 64\text{ KB}$, 8086: $2^{20} = 1\text{ MB}$",
        r"8086 Physical Address: $\text{PA} = (\text{Segment} \times 10\text{H}) + \text{Offset} = 16 \times \text{Segment} + \text{Offset}$",
        r"Flags: 8085 (5): $S, Z, AC, P, CY$  |  8086 Control Flags (3): $TF, IF, DF$",
    ],
    "2.5": [
        r"8085 Interfacing: Memory-Mapped $= 64\text{ KB}$ (16-bit)  |  I/O-Mapped $= 256\text{ ports}$ (8-bit)",
        r"RS-232 Voltage Levels: Logic '1' (Mark) $= -3\text{ V to }-15\text{ V}$  |  Logic '0' (Space) $= +3\text{ V to }+15\text{ V}$",
        r"Serial Buses: SPI $= 4\text{ wires}$ (MOSI, MISO, SCLK, SS)  |  I$^2$C $= 2\text{ wires}$ (SDA, SCL with pull-ups)",
        r"8255 Control Word: $D_7 = 1 \implies \text{I/O mode}$  |  $D_7 = 0 \implies \text{BSR mode (Port C)}$",
    ],
    "2.6": [
        r"8085 Hardware Vector ($\text{RST}\times 8$): $\text{TRAP}(4.5)=\text{0024H},\; \text{RST5.5}=\text{002CH},\; \text{RST6.5}=\text{0034H},\; \text{RST7.5}=\text{003CH}$",
        r"8085 Software $\text{RST } n$ Vector: $n \times 8\text{ (Hex)}$ ($\text{RST 0}=\text{0000H} \dots \text{RST 7}=\text{0038H}$)",
        r"8086 IVT Address: $\text{INT } n \to n \times 4$ (Total IVT $= 256 \times 4 = 1024\text{ B} = 1\text{ KB}$)",
    ],
    "3.1": [
        r"Bitwise Shifts (unsigned): $x \ll n = x \cdot 2^n, \quad x \gg n = \lfloor x / 2^n \rfloor$",
        r'ANSI C89: $32\text{ keywords}$  |  $\text{sizeof}(\text{"abc"}) = \text{strlen}(\text{"abc"}) + 1 = 4$',
        r"1D Array Element Address: $\text{Addr}(A[i]) = \text{Base}(A) + i \times \text{sizeof}(\text{type})$",
    ],
    "3.2": [
        r"Pointer Arithmetic: $\text{ptr} + n \implies \text{byte addr} = \text{ptr} + n \times \text{sizeof}(*\text{ptr})$",
        r"Aggregate Sizes: $\text{sizeof}(\text{union}) = \max_i(\text{sizeof}(m_i)), \quad \text{sizeof}(\text{struct}) \ge \sum_i \text{sizeof}(m_i)$",
        r"Arrow Operator: $\text{p->member} \iff (*\text{p}).\text{member}$",
    ],
    "3.3": [
        r"Default Member Access: $\text{class} \to \text{private}$  |  $\text{struct} \to \text{public}$",
        r"Dynamic Array Lifecycle: `T* p = new T[n]; ... delete[] p;`",
    ],
    "3.4": [
        r"Non-Overloadable C++ Operators: `::`, `.`, `.*`, `?:`, `sizeof`",
    ],
    "3.5": [
        r"Pure Virtual Function: `virtual void f() = 0;` (makes class abstract)",
        r"Constructor / Destructor Order: Construction $\text{Base} \to \text{Derived}$; Destruction $\text{Derived} \to \text{Base}$",
    ],
    "3.6": [
        r"Template Syntax: `template <typename T>` $\iff$ `template <class T>`",
        r"STL Architecture: $\text{STL} = \text{Containers} + \text{Iterators} + \text{Algorithms}$",
    ],
    "4.1": [
        r"$k$-Stage Pipeline Time ($N$ instructions): $T = (k + N - 1)\,T_{\text{clk}}$",
        r"Ideal Pipeline Speedup: $S = \frac{kN}{k + N - 1} \xrightarrow{N \to \infty} k$",
        r"CPU Execution Time: $T_{\text{CPU}} = \text{IC} \times \text{CPI} \times T_{\text{clk}} = \frac{\text{IC} \times \text{CPI}}{f_{\text{clk}}}$",
    ],
    "4.2": [
        r"IEEE 754 Floating Point: $(-1)^S \times (1.M) \times 2^{E - \text{Bias}}$ ($\text{Bias} = 127\text{ single},\; 1023\text{ double}$)",
        r"Average Memory Access Time: $\text{AMAT} = T_{\text{cache}} + \text{MissRate} \times \text{MissPenalty}$",
        r"2's Complement Range ($n$-bit): $[-2^{n-1},\; 2^{n-1} - 1]$",
        r"Cache Address Split: $\text{Address Bits} = \text{Tag} + \text{Index} + \text{Block Offset}$",
    ],
    "4.3": [
        r"Crossbar Switch Count ($N \times N$): $N^2\text{ switches}$",
        r"MESI Coherence States: $\text{M (Modified)},\; \text{E (Exclusive)},\; \text{S (Shared)},\; \text{I (Invalid)}$",
    ],
    "4.4": [
        r"Total Production Cost: $C_{\text{total}} = C_{\text{NRE}} + C_{\text{unit}} \times V$",
        r"JTAG Standard: IEEE 1149.1 (Boundary Scan & On-Chip Debug)",
    ],
    "4.5": [
        r"RMS Schedulability Bound: $U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le n\!\left(2^{1/n} - 1\right) \xrightarrow{n\to\infty} \ln 2 \approx 0.693$",
        r"EDF Schedulability Bound: $U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le 1.0\;(100\%)$",
        r"Closed-Loop Transfer Function: $T(s) = \frac{G(s)}{1 + G(s)H(s)}, \quad e(t) = r(t) - y(t)$",
    ],
    "4.6": [
        r"VHDL Assignments: Signal `sig <= expr;` (deferred)  |  Variable `var := expr;` (immediate)",
        r"IC Integration Scale: $\text{SSI }(<10) < \text{MSI }(10\text{–}100) < \text{LSI }(100\text{–}10\text{k}) < \text{VLSI }(>10\text{k gates})$",
    ],
    "5.1": [
        r"Mesh Topology Links ($n$ nodes): $L = \frac{n(n - 1)}{2}$",
        r"Ethernet Cable Limits: 10Base5 $= 500\text{ m}$  |  10Base2 $= 185\text{ m}$  |  10BaseT $= 100\text{ m}$ (UTP)",
    ],
    "5.2": [
        r"Hamming Code Redundant Bits ($r$): $2^r \ge m + r + 1$ ($m =$ data bits)",
        r"ALOHA Max Throughput: Pure $S_{\max} = \frac{1}{2e} \approx 18.4\%$  |  Slotted $S_{\max} = \frac{1}{e} \approx 36.8\%$",
        r"Sliding Window ($k$-bit seq): GBN $W_s \le 2^k - 1$  |  SR $W_s = W_r \le 2^{k-1}$",
    ],
    "5.3": [
        r"Usable Hosts per Subnet: $2^h - 2$ ($h = 32 - \text{prefix length}$)",
        r"RIP Hop Limit: $\text{Max valid hops} = 15$ ($16 = \infty$ unreachable)",
        r"IP Headers: IPv4 $= 20\text{–}60\text{ B}$ (32-bit)  |  IPv6 $= 40\text{ B fixed}$ (128-bit)",
    ],
    "5.4": [
        r"TCP Effective Window: $W_{\text{eff}} = \min(\text{cwnd},\; \text{rwnd})$",
        r"Transport Headers & Ports: TCP $= 20\text{–}60\text{ B}$, UDP $= 8\text{ B fixed}$, Ports $= 0\text{–}65535$ ($2^{16}$)",
    ],
    "5.5": [
        r"Well-Known Ports: FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, HTTP 80, POP3 110, IMAP 143, SNMP 161/162, HTTPS 443",
        r"DNS FQDN Limit: $\le 255\text{ chars}$ total ($\le 63\text{ chars}$ per label)",
    ],
    "5.6": [
        r"Symmetric Ciphers: DES $= 64\text{-bit block, }56\text{-bit key}$  |  AES $= 128\text{-bit block, }128/192/256\text{-bit key}$",
        r"RSA Algorithm: $n = pq,\; \phi(n) = (p-1)(q-1),\; ed \equiv 1 \pmod{\phi(n)},\; C = M^e \bmod n,\; M = C^d \bmod n$",
    ],
    "6.1": [
        r"Maxwell / Constitutive: $\mathbf{D} = \varepsilon\mathbf{E}, \quad \mathbf{E} = -\nabla V, \quad \nabla\cdot\mathbf{D} = \rho_v, \quad \nabla\cdot\mathbf{B} = 0$",
        r"Energy Densities: $w_e = \frac{1}{2}\varepsilon E^2, \quad w_m = \frac{1}{2}\mu H^2$",
        r"Lorentz Force: $\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$",
        r"Free-Space Constants: $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}, \quad \mu_0 = 4\pi \times 10^{-7}\text{ H/m}$",
    ],
    "6.2": [
        r"Wave Speed & Impedance: $c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} = 3\times 10^8\text{ m/s}, \quad \eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 120\pi \approx 377\;\Omega$",
        r"Skin Depth: $\delta = \frac{1}{\sqrt{\pi f \mu \sigma}}$",
        r"VSWR & Brewster Angle: $\text{SWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|}, \quad \tan\theta_B = \sqrt{\frac{\varepsilon_2}{\varepsilon_1}}$",
        r"Rectangular Waveguide $\text{TE}_{10}$ Cutoff: $f_c = \frac{c}{2a}, \quad \lambda_c = 2a$",
    ],
    "6.3": [
        r"AM (DSB-FC) Power & Efficiency: $P_t = P_c\!\left(1 + \frac{m^2}{2}\right), \quad \eta = \frac{m^2}{2 + m^2}$",
        r"FM Carson's Rule: $\text{BW} = 2(\Delta f + f_m) = 2 f_m(\beta + 1), \quad \beta = \frac{\Delta f}{f_m}$",
        r"Noise Figure: $F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}}, \quad \text{NF}_{\text{dB}} = 10\log_{10}(F) \ge 0\text{ dB}$",
    ],
    "6.4": [
        r"Nyquist & PCM SQNR: $f_s \ge 2 f_{\max}, \quad \text{SQNR}_{\text{dB}} \approx 6.02\,n + 1.76\text{ dB}$",
        r"Shannon-Hartley & Thermal Noise: $C = B\log_2\!\left(1 + \frac{S}{N}\right)\text{ bps}, \quad N = kTB\;(k = 1.38\times 10^{-23}\text{ J/K})$",
        r"Source Entropy: $H(X) = -\sum_i p_i \log_2(p_i)\;\text{ bits/symbol}$",
        r"Raised Cosine Bandwidth: $\text{BW} = \frac{R_b}{2}(1 + \alpha), \quad 0 \le \alpha \le 1$",
    ],
    "6.5": [
        r"Causality & BIBO Stability: $h(t) = 0\text{ for }t < 0, \quad \int_{-\infty}^{\infty} |h(t)|\,dt < \infty$",
        r"Convolution Theorem: $x(t) * h(t) \longleftrightarrow X(f)\cdot H(f)$",
        r"Impulse Sifting Property: $\int_{-\infty}^{\infty} x(t)\,\delta(t - t_0)\,dt = x(t_0)$",
        r"Wiener-Khinchin Theorem: $S_x(f) = \mathcal{F}\{R_x(\tau)\}\;\;[\text{W/Hz}]$",
    ],
    "6.6": [
        r"Causal + Stable Discrete LTI: all poles satisfy $|p_k| < 1$ (inside unit circle)",
        r"Transform Complexity: DFT $= O(N^2)$  |  Radix-2 FFT $= O(N\log_2 N)$",
        r"Linear Convolution Length: $L + M - 1$ (zero-pad to $N \ge L + M - 1$)",
        r"Bilinear Transform: $s = \frac{2}{T}\frac{1 - z^{-1}}{1 + z^{-1}}, \quad \Omega = \frac{2}{T}\tan\!\left(\frac{\omega}{2}\right)$",
    ],
    "7.1": [
        r"Circular Queue: Full when $(\text{rear} + 1) \bmod N = \text{front}$; Empty when $\text{front} = -1$",
        r"Binary Tree Max Nodes: Height $h \implies 2^{h+1} - 1$; Level $\ell \implies 2^\ell$",
        r"AVL Balance Factor: $\text{BF} = h(\text{Left}) - h(\text{Right}) \in \{-1, 0, +1\}$",
        r"Tree Complexity: BST Avg $O(\log n)$, Worst $O(n)$  |  AVL Worst $O(\log n)$",
    ],
    "7.2": [
        r"Sorting Bounds: Comparison lower bound $= \Omega(n\log n)$  |  Radix Sort $= O(d(n + k))$",
        r"Searching: Linear $O(n)$  |  Binary $O(\log_2 n)$  |  Hashing Avg $O(1)$",
        r"0-Indexed Binary Heap: $\text{Parent} = \lfloor (i-1)/2 \rfloor,\; \text{Left} = 2i + 1,\; \text{Right} = 2i + 2$",
        r"Graph Basics: MST edges $|E| = V - 1$  |  BFS/DFS (adj list) $= O(V + E)$",
    ],
    "7.3": [
        r"Normalization Hierarchy: $\text{1NF} \supset \text{2NF} \supset \text{3NF} \supset \text{BCNF}$",
        r"BCNF Condition: For every non-trivial FD $X \to Y$, $X$ is a super key",
        r"3NF Condition: For every non-trivial FD $X \to Y$, $X$ is a super key OR $Y$ is a prime attribute",
    ],
    "7.4": [
        r"Conflicting Operations ($T_i \ne T_j$ on same $X$): R–W, W–R, W–W (R–R never conflicts)",
        r"Wait-Die Rule ($\text{TS}(T_i) < \text{TS}(T_j)$): Older waits, younger aborts (dies)",
        r"WAL Rule: Flush log record to stable storage BEFORE writing dirty page to disk",
    ],
    "7.5": [
        r"Turnaround Time: $\text{TAT} = \text{CT} - \text{AT}$",
        r"Waiting & Response Time: $\text{WT} = \text{TAT} - \text{BT}, \quad \text{RT} = t_{\text{first CPU}} - \text{AT}$",
        r"Banker's Need Matrix: $\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]$",
    ],
    "7.6": [
        r"TLB Effective Access Time: $\text{EAT} = h(t_{\text{TLB}} + t_{\text{mem}}) + (1 - h)(t_{\text{TLB}} + 2t_{\text{mem}})$",
        r"Demand Paging EAT: $\text{EAT} = (1 - p)\,t_{\text{mem}} + p\,t_{\text{fault}}$ ($p =$ page fault rate)",
        r"Paging Split: $\text{Page No.} = \lfloor \text{addr}/\text{PageSize} \rfloor, \quad \text{Offset} = \text{addr} \bmod \text{PageSize}$",
        r"Page Table Entries: $\text{PTEs} = \frac{\text{Virtual Address Space}}{\text{Page Size}}$",
    ],
    "8.1": [
        r"DFA 5-Tuple: $M = (Q, \Sigma, \delta, q_0, F)$ with $\delta: Q \times \Sigma \to Q$",
        r"NFA $\to$ DFA State Bound: $|Q_{\text{DFA}}| \le 2^{|Q_{\text{NFA}}|}$",
        r"Pumping Lemma: $w = xyz$ with $|xy| \le p,\; |y| \ge 1,\; xy^i z \in L\;\; \forall\, i \ge 0$",
    ],
    "8.2": [
        r"CFG & PDA: $G = (V, T, P, S)$  |  $\text{PDA} = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$",
        r"Chomsky Normal Form (CNF): $A \to BC \;\text{ or }\; A \to a \quad (B, C \in V,\; a \in T)$",
        r"Chomsky Hierarchy: $\text{Type 3 (Regular)} \subset \text{Type 2 (CFL)} \subset \text{Type 1 (CSL)} \subset \text{Type 0 (RE)}$",
    ],
    "8.3": [
        r"Turing Machine 7-Tuple: $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{acc}}, q_{\text{rej}}),\; \delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$",
        r"Complexity Classes: $\text{P} \subseteq \text{NP}, \quad \text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$",
        r"Decidability Theorem: $L$ is Decidable $\iff$ both $L$ and $\bar{L}$ are Recursively Enumerable (RE)",
    ],
    "8.4": [
        r"Frame Buffer Size: $\text{Bytes} = \frac{\text{Width} \times \text{Height} \times \text{Color Depth (bits)}}{8}$",
        r"DDA Line: $\text{steps} = \max(|\Delta x|, |\Delta y|), \quad x_{\text{inc}} = \frac{\Delta x}{\text{steps}},\; y_{\text{inc}} = \frac{\Delta y}{\text{steps}}$",
        r"Bresenham ($0 < m < 1$): $p_0 = 2\Delta y - \Delta x$; if $p_k < 0$, $p_{k+1} = p_k + 2\Delta y$, else $p_k + 2\Delta y - 2\Delta x$",
        r"Midpoint Circle: $p_0 = 1 - r$ (integer)  |  8-way symmetry: $(\pm x, \pm y),\; (\pm y, \pm x)$",
    ],
    "8.5": [
        r"2D CCW Rotation: $x' = x\cos\theta - y\sin\theta, \quad y' = x\sin\theta + y\cos\theta$",
        r"Pivot Rotation: $P' = T(x_p, y_p)\,R(\theta)\,T(-x_p, -y_p)\,P$",
        r"2D Shear: X-shear $x' = x + sh_x y,\; y' = y$  |  Y-shear $x' = x,\; y' = y + sh_y x$",
        r"Cohen-Sutherland (TBRL): Accept if $(C_1 \lor C_2) = 0$; Reject if $(C_1 \land C_2) \ne 0$",
    ],
    "8.6": [
        r"3D Homogeneous Matrix: $4 \times 4$ acting on $[x,\; y,\; z,\; 1]^T$",
        r"Perspective Projection ($z = d$): $x_p = x\frac{d}{z}, \quad y_p = y\frac{d}{z}$",
        r"3D Reflection Diagonals: $XY:(1,1,-1,1),\; YZ:(-1,1,1,1),\; ZX:(1,-1,1,1)$",
        r"Z-Buffer Test: Update pixel if $z_{\text{new}} < z_{\text{buf}}[x][y]$ (closer to viewer)",
    ],
    "9.1": [
        r"Free-Space Path Loss: $\text{FSPL} = \left(\frac{4\pi d}{\lambda}\right)^2 = \left(\frac{4\pi d f}{c}\right)^2$",
        r"Cellular Cluster Size: $N = i^2 + ij + j^2 \quad (N = 1, 3, 4, 7, 9, 12, \dots)$",
        r"Co-Channel Reuse Ratio: $\frac{D}{R} = \sqrt{3N}$ ($D =$ reuse distance, $R =$ cell radius)",
    ],
    "9.2": [
        r"Zero-Forcing Equalizer: $H_{\text{ZF}}(f) = \frac{1}{H_c(f)}$",
        r"Maximal Ratio Combining (MRC): $\text{SNR}_{\text{MRC}} = \sum_{i=1}^{M} \text{SNR}_i$",
        r"Coherence Bandwidth: $B_c \approx \frac{1}{5\,\sigma_\tau}$ ($\sigma_\tau =$ RMS delay spread)",
    ],
    "9.3": [
        r"Traffic Intensity (Erlangs): $A = \lambda \cdot h$ ($\lambda =$ arrival rate, $h =$ mean holding time)",
        r"Grade of Service: $\text{GoS} = \frac{\text{Blocked Calls}}{\text{Total Offered Calls}}$",
        r"Traffic Units: $1\text{ Erlang} = 36\text{ CCS}$ ($1\text{ CCS} = 100\text{ call-seconds/hr}$)",
    ],
    "9.4": [
        r"ISDN BRI: $2B + D = 2(64) + 16 = 144\text{ kbps}$ (Line rate $= 192\text{ kbps}$)",
        r"ISDN PRI: E1 $= 30B + D = 2.048\text{ Mbps}$  |  T1 $= 23B + D = 1.544\text{ Mbps}$",
        r"Spread Spectrum Processing Gain: $\text{PG} = \frac{W_{\text{ss}}}{R_b} = \frac{T_b}{T_c}$",
    ],
    "9.5": [
        r"IPv4 Header Length: $\text{Bytes} = \text{IHL} \times 4$ ($\min = 20\text{ B},\; \max = 60\text{ B}$)",
        r"MPLS Shim Header: $32\text{ bits} = 20\text{-bit Label} + 3\text{-bit TC} + 1\text{-bit S} + 8\text{-bit TTL}$",
    ],
    "9.6": [
        r"ITU-T G.114 VoIP One-Way Delay: $< 150\text{ ms}$ preferred (acceptable up to $400\text{ ms}$)",
        r"DSL Spectrum: POTS Voice $= 0\text{–}4\text{ kHz}$  |  ADSL Data $\approx 25\text{ kHz–}1.1\text{ MHz}$ ($2.2\text{ MHz}$ ADSL2+)",
    ],
    "10.1": [
        r"ISO A-Series Aspect Ratio: $1 : \sqrt{2} \approx 1 : 1.414$",
        r"Representative Fraction: $\text{RF} = \frac{\text{Length on Drawing}}{\text{Actual Length}}$",
        r"Isometric Scale: $\sqrt{\frac{2}{3}} \approx 0.816$ ($81.6\%$ of true length; axes at $120^\circ$)",
    ],
    "10.2": [
        r"Compound Interest: $F = P(1 + i)^n$",
        r"Net Present Value: $\text{NPV} = \sum_{t=1}^{n} \frac{CF_t}{(1 + i)^t} - C_0 \quad (\text{Accept if NPV} > 0)$",
        r"Straight-Line Depreciation: $D = \frac{P - S}{N}$",
        r"SOYD Depreciation (year $t$): $D_t = \frac{N - t + 1}{N(N+1)/2}\,(P - S)$",
    ],
    "10.3": [
        r"PERT Estimates: $t_e = \frac{t_o + 4t_m + t_p}{6}, \quad \sigma = \frac{t_p - t_o}{6}$",
        r"Total Float: $\text{TF} = \text{LS} - \text{ES} = \text{LF} - \text{EF}$ ($= 0$ on Critical Path)",
        r"Earned Value Indices: $\text{SPI} = \frac{\text{EV}}{\text{PV}}, \quad \text{CPI} = \frac{\text{EV}}{\text{AC}}$ ($> 1$ favorable)",
        r"Crashing Cost Slope: $\text{Slope} = \frac{C_{\text{crash}} - C_{\text{normal}}}{T_{\text{normal}} - T_{\text{crash}}}$",
    ],
    "10.4": [
        r"Contract Securities: Bid Bond $= 2\text{–}3\%$  |  Performance Bond $= 5\%$ of contract price",
        r"Liquidated Damages (LD): $0.05\%$ of contract value per day of delay ($\max 10\%$)",
    ],
    "10.5": [
        r"Nepal Companies Act: Private Ltd $= 1\text{–}101$ shareholders  |  Public Ltd $\ge 7$ (no upper limit)",
        r"NEA: Established $2024\text{ BS (1968 AD)}$; Executive Committee $= 25\text{ members}$",
        r"OHS Hierarchy: $\text{Elimination} \to \text{Substitution} \to \text{Engineering} \to \text{Administrative} \to \text{PPE}$",
    ],
    "10.6": [
        r"NEC Act Dates: Act $2055\text{ BS (1999 AD)}$, effective $2056\text{-}06\text{-}01$; 1st Amendment effective $2079\text{-}06\text{-}04$",
        r"Experience & Term: Chair $\ge 15\text{ yrs}$, Vice-Chair/Registrar $\ge 10\text{ yrs}$, Provincial/Nominated $\ge 7\text{ yrs}$; Term $= 4\text{ yrs}$; Min Women $= 4$",
        r"Penalties (Sec 30): Unregistered practice $\le \text{Rs. }10{,}000$ or $3\text{ mo}$ jail (or both); Other violations $\le \text{Rs. }25{,}000$",
        r"Statutory Limits: Meetings $\ge 4/\text{yr}$, Quorum $> 50\%$, Exam $\ge 2/\text{yr}$, Removal $= \frac{2}{3}\text{ majority}$, Re-register $\ge 1\text{ yr}$, Appeal $= 35\text{ days}$ (High Court), New Council $= 3\text{ mo}$",
    ],
}

def main():
    path = Path("public/study/syllabus.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    updated = 0
    for ch in data:
        for sub in ch["subtopics"]:
            sid = sub["id"]
            if sid in LATEX_FORMULAS:
                sub["formulas"] = LATEX_FORMULAS[sid]
                updated += 1
                for f in sub["formulas"]:
                    assert f.count("$") % 2 == 0, f"Unbalanced $ in {sid}: {f}"
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Updated {updated} subtopics with LaTeX formulas.")

if __name__ == "__main__":
    main()
