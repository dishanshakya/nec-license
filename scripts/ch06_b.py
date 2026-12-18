import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch06.json"


# ============================ 6.4 Data communication and information theory ============================
S = [
 sec("Sampling, quantization, PCM and digital modulation", [
  r"Digital communication begins by converting an analog signal into bits via **PCM (Pulse Code Modulation)**: **Sampling** (discretize time), **Quantization** (discretize amplitude into $L = 2^n$ levels), and **Encoding** ($n$ bits/sample, giving bit rate $R_b = n f_s$). By the **Nyquist–Shannon sampling theorem**, exact reconstruction without **aliasing** requires:",
  r"$$f_s \ge 2 f_{\max} \qquad (\text{standard voice } f_{\max} = 4\text{ kHz} \implies f_s = 8\text{ kHz},\; n=8 \implies 64\text{ kbps}) \tag{6.12}$$",
  r"Uniform quantization of a full-scale sinusoid with $n$ bits produces a Signal-to-Quantization-Noise Ratio of:",
  r"$$\text{SQNR}_{\text{dB}} \approx 6.02\,n + 1.76\text{ dB} \tag{6.13}$$",
  r"Every extra bit adds **$\approx 6\text{ dB}$** of SQNR! Because speech has mostly low amplitudes, telecom uses **non-uniform companding** ($\mu$-law in North America/Japan, A-law in Europe/Nepal) to give fine steps near zero. **DPCM** and **Delta Modulation (DM)** encode only sample *differences* (DM uses 1 bit/sample at high $f_s$, suffering *slope overload* if step $\Delta$ is too small and *granular noise* if $\Delta$ is too large).",
 ], diagram="6.4"),

 sec("Baseband line coding, ISI and bandpass digital modulation", [
  r"Before bits hit a copper wire or radio wave, **line coding** maps `0`/`1` into voltage pulses: **Unipolar NRZ** (has DC component), **Polar NRZ/RZ**, **Manchester** (mid-bit transition gives built-in clock recovery at $2\times$ bandwidth, used in 10 Mbps Ethernet), and **AMI (Bipolar)** (alternates $+V/-V$ for `1`s to eliminate DC). When bandlimited pulses smear into neighbouring symbol slots, **Inter-Symbol Interference (ISI)** occurs; **Raised Cosine** pulse shaping achieves zero ISI at the sampling instants with bandwidth:",
  r"$$\text{BW} = \frac{R_b}{2}(1 + \alpha), \qquad 0 \le \alpha \le 1 \tag{6.14}$$",
  r"For RF channels, **digital carrier modulation** shifts amplitude, frequency, or phase: **ASK**, **FSK**, **BPSK** (antipodal $\pm 180^\circ$, best BER among binary schemes), **QPSK** (2 bits/symbol, halves bandwidth), and **M-QAM** ($\log_2 M$ bits/symbol, packing high spectral efficiency at higher SNR).",
 ]),

 sec("Information theory: entropy, source coding and Shannon capacity", [
  r"Claude Shannon quantified information mathematically. An event of probability $p_i$ carries **self-information** $I(x_i) = -\log_2 p_i$ bits (rarer events carry more surprise). The average information per symbol of a discrete source $X$ is its **Entropy**:",
  r"$$H(X) = -\sum_i p_i \log_2 p_i \;\text{ bits/symbol} \qquad (0 \le H(X) \le \log_2 M) \tag{6.14}$$",
  r"Entropy is maximized when all $M$ symbols are equiprobable ($p_i = 1/M$). **Source coding** (e.g., **Huffman coding**, an optimal prefix-free code assigning short codewords to frequent symbols) compresses average length $\bar{L}$ down toward $H(X)$ with coding efficiency $\eta = H(X)/\bar{L}$.",
  r"Across a noisy AWGN channel of bandwidth $B$ (Hz) and thermal noise $N = kTB$ ($k = 1.38\times 10^{-23}\text{ J/K}$), the **Shannon–Hartley theorem** sets the absolute ceiling on error-free data rate (capacity $C$):",
  r"$$C = B\log_2\!\left(1 + \frac{S}{N}\right)\;\text{bps} \tag{6.15}$$",
  r"Crucially, letting $B \to \infty$ does *not* make $C \to \infty$ because $N = kTB$ grows with $B$; instead $C$ saturates at the **Shannon limit** $C_\infty = 1.44\,S/(kT)$ (requiring $E_b/N_0 \ge -1.59\text{ dB}$). **Channel coding** (linear block codes, cyclic codes, convolutional/Viterbi, LDPC, Turbo) adds structured redundancy to approach $C$: a code of minimum Hamming distance $d_{\min}$ detects $d_{\min}-1$ errors and corrects $\lfloor (d_{\min}-1)/2 \rfloor$ errors.",
 ]),
]

EX = [
 ex("PCM bit rate and SQNR",
    r"An audio signal bandlimited to $5\text{ kHz}$ is sampled at $20\%$ above the Nyquist rate and quantized into $256$ levels. Find $f_s$, bit rate $R_b$, and SQNR in dB.",
    [r"Nyquist rate $= 2 f_{\max} = 10\text{ kHz}$; $f_s = 1.2 \times 10 = 12\text{ kHz}$.",
     r"$L = 256 = 2^8 \implies n = 8$ bits/sample → $R_b = n f_s = 8 \times 12{,}000 = 96\text{ kbps}$.",
     r"$\text{SQNR}_{\text{dB}} = 6.02(8) + 1.76 = 49.92\text{ dB}$."],
    r"Watch for 'above Nyquist' multipliers and $n = \log_2 L$."),
 ex("Source entropy calculation",
    r"A source emits 4 symbols with probabilities $\{1/2,\; 1/4,\; 1/8,\; 1/8\}$. Compute its entropy $H(X)$.",
    [r"$H(X) = -\left[\frac{1}{2}\log_2\frac{1}{2} + \frac{1}{4}\log_2\frac{1}{4} + 2\cdot\frac{1}{8}\log_2\frac{1}{8}\right]$.",
     r"$H(X) = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{2}{8}(3) = 0.5 + 0.5 + 0.75 = 1.75\text{ bits/symbol}$."],
    r"Dyadic probabilities ($2^{-k}$) give exact Huffman code lengths $k$, achieving $100\%$ coding efficiency!"),
 ex("Shannon–Hartley channel capacity",
    r"A standard telephone line has bandwidth $B = 3.1\text{ kHz}$ and $\text{SNR} = 30\text{ dB}$. Find the maximum error-free data rate $C$.",
    [r"Convert SNR from dB to linear ratio: $30\text{ dB} = 10^{30/10} = 1000$.",
     r"$C = 3100 \log_2(1 + 1000) \approx 3100 \times 9.967 \approx 30.9\text{ kbps}$."],
    r"Always convert $\text{SNR}_{\text{dB}}$ to linear $S/N = 10^{\text{dB}/10}$ before plugging into $\log_2(1 + S/N)$!"),
]

replace(P, "6.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Plugging $\text{SNR}_{\text{dB}}$ directly into $B\log_2(1 + S/N)$.** Always convert dB to linear ratio $10^{\text{dB}/10}$ first.",
  r"**Thinking infinite bandwidth yields infinite Shannon capacity.** Thermal noise $N = kTB$ rises with $B$, capping $C \to 1.44\,S/N_0$.",
  r"**Confusing Nyquist sampling rate ($2f_{\max}$) with Nyquist signaling rate ($2B$ symbols/s).**",
 ],
 bigPicture=r"Data communication and information theory reveal the fundamental laws of bits: Nyquist tells us how fast to sample, PCM quantifies quantization fidelity, Huffman coding squeezes out redundancy down to entropy $H(X)$, and Shannon's capacity formula sets the speed limit of any noisy channel.",
 keyPoints=[
  r"Nyquist $f_s \ge 2f_{\max}$; PCM $\text{SQNR}_{\text{dB}} \approx 6.02n + 1.76$ ($\approx 6\text{ dB}$/bit); Raised cosine $\text{BW} = \frac{R_b}{2}(1+\alpha)$.",
  r"Entropy $H(X) = -\sum p_i\log_2 p_i \le \log_2 M$; Huffman is optimal prefix-free source coding.",
  r"Shannon–Hartley: $C = B\log_2(1 + S/N)$ with $N = kTB$; infinite-BW limit $C_\infty = 1.44 S/(kT)$.",
 ])

# ============================ 6.5 Signal and system ============================
S = [
 sec("Signal classification, singularity functions and LTI systems", [
  r"Signals are classified by symmetry (any signal splits into even $x_e(t) = \frac{x(t)+x(-t)}{2}$ and odd $x_o(t) = \frac{x(t)-x(-t)}{2}$ parts), periodicity, and energy/power. An **energy signal** has finite total energy $0 < E = \int |x(t)|^2 dt < \infty$ and zero average power ($P = 0$, e.g., a pulse or decaying exponential). A **power signal** has finite average power $0 < P < \infty$ and infinite energy (e.g., periodic sinusoids, DC). A signal **cannot** be both, and unbounded ramps like $t\,u(t)$ are neither.",
  r"The **Dirac delta (unit impulse)** $\delta(t)$ is defined by unit area $\int_{-\infty}^\infty \delta(t)\,dt = 1$ and the **sifting property** $\int_{-\infty}^\infty x(t)\delta(t - t_0)\,dt = x(t_0)$. Its integral is the unit step $u(t)$.",
  r"A system is **Linear** (superposition holds) and **Time-Invariant** (shifting input shifts output identically) — an **LTI system** — and is *completely* characterized by its **impulse response** $h(t)$. For any input $x(t)$, the output is the **convolution** $y(t) = (x * h)(t) = \int_{-\infty}^\infty x(\tau)h(t-\tau)\,d\tau$. Two crucial LTI tests:",
  r"$$\text{Causal} \iff h(t) = 0 \text{ for } t < 0, \qquad \text{BIBO Stable} \iff \int_{-\infty}^{\infty} |h(t)|\,dt < \infty \tag{6.16}$$",
 ]),

 sec("Fourier Series, Fourier Transform, PSD and Laplace Transform", [
  r"Why do engineers transform signals into frequency? Because complex exponentials $e^{st}$ are **eigenfunctions of LTI systems** — complicated time-domain convolution becomes simple frequency-domain multiplication:",
  r"$$y(t) = x(t) * h(t) \;\longleftrightarrow\; Y(f) = X(f)\cdot H(f) \tag{6.17}$$",
  r"Notice the crisp **time–frequency duality**: *periodic* in time (Fourier Series) $\leftrightarrow$ *discrete* in frequency; *discrete* in time (DTFT) $\leftrightarrow$ *periodic* in frequency (period $2\pi$); *both discrete and periodic* $\leftrightarrow$ DFT. By **Parseval's theorem**, energy/power is conserved across time and frequency. By the **Wiener–Khinchin theorem**, the **Power Spectral Density (PSD)** $S_x(f)$ is the Fourier transform of the autocorrelation function $R_x(\tau)$.",
 ], table=tab("The Four Fourier Transforms by Time/Frequency Structure", ["Transform", "Time domain", "Frequency domain"], [
   ["CTFS (Fourier Series)", "Continuous, Periodic", "Discrete, Aperiodic"],
   ["CTFT (Fourier Transform)", "Continuous, Aperiodic", "Continuous, Aperiodic"],
   ["DTFT", "Discrete, Aperiodic", r"Continuous, Periodic ($2\pi$)"],
   ["DFT / FFT", "Discrete, Periodic ($N$)", "Discrete, Periodic ($N$)"],
 ])),

 sec("Laplace transform, ROC and s-plane stability", [
  r"The Fourier transform fails to converge for growing signals like $e^{2t}u(t)$ and ignores initial conditions. The **Laplace Transform** $X(s) = \int x(t)e^{-st}\,dt$ generalizes Fourier onto the full complex $s$-plane ($s = \sigma + j\Omega$) together with its **Region of Convergence (ROC)** — the strip of $\sigma$ values where the integral converges.",
  r"Because ROCs cannot contain poles, a **causal** continuous LTI system has a right-sided ROC ($\text{Re}(s) > \sigma_{\max}$). It is **BIBO stable** if and only if its ROC includes the $j\Omega$ axis — equivalently, **all poles lie strictly in the Left Half-Plane** ($\text{Re}(s) < 0$). Initial and final values follow from $\lim_{t\to 0^+} x(t) = \lim_{s\to\infty} sX(s)$ and $\lim_{t\to\infty} x(t) = \lim_{s\to 0} sX(s)$ (when all poles of $sX(s)$ are in LHP).",
 ], diagram="s_to_z"),
]

EX = [
 ex("Impulse sifting integral",
    r"Evaluate $\int_{-\infty}^{\infty} (t^2 + 3t + 1)\,\delta(t - 2)\,dt$.",
    [r"By the sifting property, substitute $t = 2$ into $x(t) = t^2 + 3t + 1$.",
     r"Result $= 2^2 + 3(2) + 1 = 4 + 6 + 1 = 11$."],
    "Always verify that the impulse location $t_0$ lies *inside* the integration limits; if outside, the integral is $0$."),
 ex("BIBO stability and causality check",
    r"Check causality and BIBO stability for (a) $h_1(t) = e^{-2t}u(t)$ and (b) $h_2(t) = e^{2t}u(t)$.",
    [r"(a) $h_1(t) = 0$ for $t < 0$ → **causal**. $\int_0^\infty e^{-2t}\,dt = \frac{1}{2} < \infty$ (pole at $s = -2$ in LHP) → **BIBO stable**.",
     r"(b) $h_2(t)$ is causal, but $\int_0^\infty e^{2t}\,dt = \infty$ (pole at $s = +2$ in RHP) → **unstable**."],
    r"For causal systems, check that every pole has $\text{Re}(s) < 0$."),
 ex("Energy vs power classification",
    r"Classify $x_1(t) = e^{-3t}u(t)$, $x_2(t) = 4\cos(10t)$, and $x_3(t) = t\,u(t)$.",
    [r"$x_1(t)$: $E = \int_0^\infty e^{-6t}\,dt = 1/6 < \infty, P = 0$ → **Energy signal**.",
     r"$x_2(t)$: periodic, $P = A^2/2 = 4^2/2 = 8\text{ W}, E = \infty$ → **Power signal**.",
     r"$x_3(t)$: both $E = \infty$ and $P = \infty$ → **Neither**."],
    r"A sinusoid $A\cos(\omega t)$ always has average power $A^2/2$."),
]

replace(P, "6.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Saying a signal can be both energy and power.** Finite $E$ forces $P = 0$; finite non-zero $P$ forces $E = \infty$.",
  r"**Applying the sifting property when $t_0$ lies outside the integral bounds.** If $t_0 \notin [a, b]$, the integral is $0$.",
  r"**Confusing ROC of causal vs anti-causal Laplace transforms.** Causal = right-sided ROC ($\text{Re}(s) > \sigma_{\max}$).",
 ],
 bigPicture=r"Signals and Systems gives electrical and electronics engineers a universal language: represent any LTI system by its impulse response $h(t)$, turn convolution into multiplication via Fourier and Laplace transforms, and read stability straight off the pole locations.",
 keyPoints=[
  r"LTI output $y = x * h \leftrightarrow Y(f) = X(f)H(f)$; causal $\iff h(t)=0\,(t<0)$; stable $\iff \int|h(t)|dt<\infty$.",
  r"Sifting: $\int x(t)\delta(t-t_0)\,dt = x(t_0)$; Wiener–Khinchin: $S_x(f) = \mathcal{F}\{R_x(\tau)\}$.",
  r"Duality: discrete in one domain $\leftrightarrow$ periodic in the other; causal Laplace stability $\iff$ all poles in LHP.",
 ])

# ============================ 6.6 Digital Signal Processing ============================
S = [
 sec("Z-transform, ROC and discrete-time stability", [
  r"The **Z-transform** is the discrete-time counterpart of the Laplace transform, mapping a sequence $x[n]$ to the complex $z$-plane via $z = r e^{j\omega}$:",
  r"$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n} \tag{6.18}$$",
  r"Under $z = e^{sT}$, the Left Half $s$-plane maps **strictly inside the unit circle** ($|z| < 1$), and the $j\Omega$ frequency axis wraps onto the **unit circle** ($|z| = 1$, where $X(e^{j\omega})$ is the DTFT). Therefore, a **causal** discrete LTI system (whose ROC extends *outward* from its outermost pole, $|z| > r_{\max}$) is **BIBO stable** if and only if **all poles lie strictly inside the unit circle** ($|p_k| < 1$, so the ROC includes $|z| = 1$).",
 ]),

 sec("DFT, Radix-2 FFT and linear vs circular convolution", [
  r"Computers evaluate the **Discrete Fourier Transform (DFT)** on $N$ samples: $X[k] = \sum_{n=0}^{N-1} x[n]\,W_N^{kn}$ where twiddle factor $W_N = e^{-j2\pi/N}$. Direct evaluation takes $N^2$ complex multiplications — **$O(N^2)$**. The **Cooley–Tukey Radix-2 FFT** exploits symmetry and periodicity of $W_N$ via divide-and-conquer butterfly stages, slashing complexity to **$O(N\log_2 N)$** ($\frac{N}{2}\log_2 N$ complex multiplications).",
  r"Multiplying two $N$-point DFTs computes **circular convolution** of length $N$. To obtain true **linear convolution** of sequences of lengths $L$ and $M$ (whose exact length is $L + M - 1$) using FFTs without time-domain aliasing, **zero-pad** both sequences to $N \ge L + M - 1$.",
 ]),

 sec("Digital filters: FIR vs IIR and analog-to-digital design", [
  r"Digital filters fall into two families. **FIR (Finite Impulse Response)** filters are non-recursive ($y[n] = \sum_{k=0}^{M} b_k x[n-k]$, all poles at $z = 0$): they are **always BIBO stable** and achieve **exact linear phase** (constant group delay, zero phase distortion) whenever coefficients are symmetric/antisymmetric, though they require higher filter order $M$ for sharp cutoffs. **IIR (Infinite Impulse Response)** filters use feedback ($y[n] = \sum b_k x[n-k] - \sum a_k y[n-k]$): they achieve sharp cutoffs with low order, but can become unstable if poles drift outside $|z|=1$ and cannot have exact linear phase.",
  r"Two classic methods convert analog prototypes $H_a(s)$ (Butterworth = maximally flat; Chebyshev = sharper roll-off with ripple) into digital IIR filters $H(z)$: **Impulse Invariance** samples $h_a(t)$ directly — simple, but suffers **aliasing**, making it unsuitable for high-pass or band-stop filters. The **Bilinear Transform** maps the entire $j\Omega$ axis uniquely onto $|z|=1$ with **zero aliasing**, at the cost of nonlinear **frequency warping** (corrected by pre-warping critical frequencies):",
  r"$$s = \frac{2}{T}\frac{1 - z^{-1}}{1 + z^{-1}}, \qquad \Omega = \frac{2}{T}\tan\!\left(\frac{\omega}{2}\right) \tag{6.19}$$",
 ], diagram="6.6", table=tab("FIR vs IIR digital filters", ["Property", "FIR", "IIR"], [
   ["Feedback / Poles", "Non-recursive (poles only at $z=0$)", "Recursive (feedback poles anywhere)"],
   ["BIBO Stability", "**Always guaranteed**", "Must verify all $|p_k| < 1$"],
   ["Exact linear phase?", "**Yes** (symmetric coefficients)", "No (nonlinear phase)"],
   ["Filter order for sharp cutoff", "High (more MACs)", "Low (efficient)"],
 ])),
]

EX = [
 ex("Z-transform stability check",
    r"Determine whether the causal system $H(z) = \frac{1}{1 - 0.5 z^{-1} - 0.5 z^{-2}}$ is BIBO stable.",
    [r"Factor denominator: $1 - 0.5 z^{-1} - 0.5 z^{-2} = (1 - z^{-1})(1 + 0.5 z^{-1})$.",
     r"Poles are at $z = 1$ and $z = -0.5$.",
     r"Because the pole at $z = 1$ lies *on* the unit circle ($|p| = 1$, not strictly $< 1$), the system is **marginally stable / NOT BIBO stable**."],
    "BIBO stability requires strictly $|p_k| < 1$ — a pole on $|z| = 1$ fails."),
 ex("FFT speedup over direct DFT",
    r"Compare complex multiplications for $N = 1024$ using direct DFT vs Radix-2 FFT.",
    [r"Direct DFT: $N^2 = 1024^2 = 1{,}048{,}576$ multiplications.",
     r"Radix-2 FFT: $\frac{N}{2}\log_2 N = 512 \times 10 = 5{,}120$ multiplications — over **$200\times$ faster**!"],
    r"Always recall $\frac{N}{2}\log_2 N$ complex multiplications for Radix-2 FFT."),
 ex("Zero-padding for FFT linear convolution",
    r"You want to linearly convolve a length-50 signal with a length-21 FIR filter using a Radix-2 FFT. What minimum FFT size $N$ is required?",
    [r"Linear convolution length $= L + M - 1 = 50 + 21 - 1 = 70$.",
     r"Next power of two $\ge 70$ is **$N = 128$**."],
    "Zero-pad both sequences to at least $L + M - 1$ (and next $2^k$ for Radix-2 FFT)."),
]

replace(P, "6.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using Impulse Invariance for High-Pass or Band-Stop IIR filters.** Aliasing corrupts them — use the **Bilinear Transform**.",
  r"**Forgetting to zero-pad to $L + M - 1$** when multiplying DFTs to perform linear convolution.",
  r"**Thinking a causal IIR filter can have exact linear phase.** Only symmetric/antisymmetric FIR filters achieve exact linear phase.",
 ],
 bigPicture=r"DSP brings signal processing into software and silicon: the Z-transform tests discrete stability inside the unit circle, the FFT makes real-time spectral analysis possible in $O(N\log N)$, and FIR/IIR filter design shapes spectra with surgical precision.",
 keyPoints=[
  r"Causal discrete LTI is BIBO stable $\iff$ all poles satisfy $|p_k| < 1$ (inside unit circle).",
  r"DFT $= O(N^2)$; Radix-2 FFT $= O(N\log_2 N)$ ($\frac{N}{2}\log_2 N$ complex muls); zero-pad to $N \ge L + M - 1$.",
  r"FIR: always stable, exact linear phase, high order; IIR: low order, feedback, check $|p_k| < 1$.",
  r"Impulse Invariance $\to$ aliasing; Bilinear Transform $s = \frac{2}{T}\frac{1-z^{-1}}{1+z^{-1}} \to$ no aliasing, frequency warping $\Omega = \frac{2}{T}\tan(\omega/2)$.",
 ])
