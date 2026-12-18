import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch04.json"


def code(lang, caption, snippet):
    return {"language": lang, "caption": caption, "snippet": snippet.strip("\n")}


# ============================ 4.4 Hardware-Software design issues on embedded system ============================
S = [
 sec("Embedded system constraints and non-volatile firmware memory", [
  r"Unlike a general-purpose PC built to run arbitrary apps, an **embedded system** is a dedicated computing system woven into a larger product (pacemaker, anti-lock brakes, smart meter, telecom base station) to perform one reactive, often real-time job continuously under tight budgets of **power, cost, physical size, memory, and reliability**.",
  r"Because embedded devices must boot instantly when power is applied without a hard disk, firmware lives in **non-volatile memory**: **Mask ROM** (wired at factory, cheapest at massive volume, immutable), **OTP PROM** (one-time programmable via fuses), **EPROM** (UV-erasable through a quartz window), **EEPROM** (electrically byte-erasable, used for calibration parameters), and **Flash** (block-erasable EEPROM — **NOR Flash** supports direct Execute-In-Place `XIP`, whereas **NAND Flash** is denser and cheaper for bulk storage). Volatile working RAM is typically on-chip SRAM.",
 ]),

 sec("Hardware–software co-design and production economics", [
  r"Every embedded function can be implemented in **software** (running on a processor) or **hardware** (dedicated logic gates). **Hardware–software partitioning** decides where to draw that line: put compute-heavy inner loops (AES encryption, FFT, video encoding) in custom hardware for speed and low energy per op, and keep complex control logic, protocols, and UI in software for flexibility and fast updates.",
  r"The choice is governed as much by economics as by nanoseconds. Total manufacturing cost for $V$ units combines **NRE (Non-Recurring Engineering)** cost (one-time design, mask, and tooling cost) and **unit cost** (silicon, packaging, assembly per shipped board):",
  r"$$C_{\text{total}} = C_{\text{NRE}} + C_{\text{unit}} \times V, \qquad C_{\text{per-unit}} = \frac{C_{\text{NRE}}}{V} + C_{\text{unit}} \tag{4.7}$$",
  r"Software on a GPP/MCU or logic on an **FPGA** has *low NRE* and fast **time-to-market**, winning at low-to-medium volumes. A custom **ASIC** has huge NRE (millions of dollars for photolithography masks) but tiny unit cost, winning decisively above the break-even volume $V^*$.",
 ], diagram="nre_cost"),

 sec("The processor spectrum and FSMD hardware modeling", [
  r"Embedded designers choose across three processor tiers: **GPP (General-Purpose Processor / MCU)** — programmable, flexible, lowest NRE, moderate power/speed; **ASIP (Application-Specific Instruction-Set Processor)** — tailored ISA such as **DSPs** (with single-cycle multiply-accumulate `MAC` and Harvard buses) or network processors; and **SPP (Single-Purpose Processor / Custom ASIC accelerator)** — hardwired datapath + controller built for one exact algorithm, delivering the best speed and energy efficiency.",
  r"Any digital single-purpose processor is systematically modeled as an **FSMD (Finite State Machine with Datapath)**: a **Controller (FSM)** tracks the control states and issues select/enable signals, while a **Datapath** (registers, adders, comparators, multiplexers) holds data and returns status flags (`zero`, `lt`, `done`) to the FSM.",
 ], table=tab("Embedded processor technologies compared", ["Metric", "GPP / MCU", "ASIP / DSP", "Single-Purpose (ASIC)"], [
   ["Flexibility", "Highest (software)", "High (domain ISA)", "None (fixed hardware)"],
   ["NRE cost", "Lowest", "Medium", "Highest"],
   ["Unit cost (high vol.)", "Medium", "Medium", "Lowest"],
   ["Performance & Power", "Good", "Very good", "Best (optimal)"],
 ])),

 sec("Cross-compilers, abstraction levels and JTAG debugging", [
  r"An embedded microcontroller (say an ARM Cortex-M with 64 KB Flash) cannot host a compiler. Engineers therefore run a **cross-compiler** on a fast **host** PC (x86-64) that emits machine code for the **target** architecture, plus an **Instruction Set Simulator (ISS)** to test before silicon arrives. Hardware design refines cleanly across four abstraction levels: **Behavioral** (algorithmic C/SystemC) → **RTL** (register-transfer VHDL/Verilog) → **Gate** (logic netlist) → **Transistor/Layout** (SPICE/GDSII).",
  r"Debugging firmware on a sealed PCB with tiny BGA pins uses **JTAG (IEEE 1149.1)** — a 4-wire serial Test Access Port (`TCK`, `TMS`, `TDI`, `TDO`, plus optional `TRST`) that supports both **boundary scan** (testing solder joints between chips) and **on-chip debugging** (hardware breakpoints, single-stepping, and Flash programming). A **Watchdog Timer (WDT)** is an independent hardware countdown that resets the MCU if firmware ever freezes and stops kicking it.",
 ]),
]

EX = [
 ex("Break-even production volume between FPGA and ASIC",
    r"An FPGA design has $C_{\text{NRE}} = \$10{,}000$ and $C_{\text{unit}} = \$30$. An ASIC design has $C_{\text{NRE}} = \$250{,}000$ and $C_{\text{unit}} = \$6$. Find the break-even volume $V^*$ where both cost the same.",
    [r"Set total costs equal: $10{,}000 + 30V^* = 250{,}000 + 6V^*$.",
     r"$24V^* = 240{,}000 \implies V^* = 10{,}000$ units.",
     r"Below $10{,}000$ units choose FPGA; above $10{,}000$ units choose ASIC."],
    "Always solve $V^* = (C_{\text{NRE,2}} - C_{\text{NRE,1}}) / (C_{\text{unit,1}} - C_{\text{unit,2}})$."),
 ex("Amortized per-unit cost",
    r"If a custom chip has $C_{\text{NRE}} = \$120{,}000$ and $C_{\text{unit}} = \$4$, compute the amortized per-unit cost at $V = 2{,}000$ vs $V = 60{,}000$ units.",
    [r"At $V = 2{,}000$: $C_{\text{per-unit}} = \frac{120{,}000}{2{,}000} + 4 = \$64$/unit.",
     r"At $V = 60{,}000$: $C_{\text{per-unit}} = \frac{120{,}000}{60{,}000} + 4 = \$6$/unit."],
    "High NRE dominates small batches but melts away at high production volume."),
 ex("Choosing NOR vs NAND Flash",
    r"Why does a microcontroller store its boot firmware in NOR Flash rather than NAND Flash?",
    [r"NOR Flash provides random-access byte/word reads, enabling **Execute-In-Place (XIP)** directly from Flash without copying to RAM.",
     r"NAND Flash is read/written in pages/blocks (higher density, lower cost/GB) and requires a controller to copy code into RAM first."],
    "NOR = XIP boot code; NAND = high-capacity mass storage (SD cards, SSDs)."),
]

replace(P, "4.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing NRE with unit cost.** NRE is paid *once* before production; unit cost multiplies by volume $V$.",
  r"**Mixing up host and target in cross-compilation.** The cross-compiler *runs* on the host (PC) and *generates binaries* for the target (MCU).",
  r"**Reversing the hardware abstraction order.** Refinement goes top-down: Behavioral → RTL → Gate → Transistor.",
 ],
 bigPicture=r"Embedded design is an engineering balancing act across silicon, code, and economics: choosing where to split hardware vs software, matching NRE against production volume, modeling custom accelerators as FSMDs, and verifying real hardware with cross-compilers, JTAG, and watchdog timers.",
 keyPoints=[
  r"$C_{\text{total}} = C_{\text{NRE}} + C_{\text{unit}}V$; low NRE/high unit = FPGA/GPP, high NRE/low unit = ASIC.",
  r"Processor spectrum: GPP/MCU (flexible) → ASIP/DSP (MAC, Harvard) → SPP/ASIC (fastest, lowest energy).",
  r"FSMD = Controller (FSM) + Datapath (registers/ALU); abstraction order: Behavioral → RTL → Gate → Transistor.",
  r"JTAG = IEEE 1149.1 (boundary scan + on-chip debug); Watchdog Timer auto-resets hung firmware.",
 ])

# ============================ 4.5 Real-Time operating and control system ============================
S = [
 sec("Determinism, hard vs soft RTOS, processes and threads", [
  r"A common misconception is that a **Real-Time Operating System (RTOS)** is simply a 'very fast OS.' In reality, real-time means **deterministic**: a correct result delivered *late* is a **failure**. An RTOS guarantees bounded, predictable **interrupt latency** and **context-switch time** so critical tasks always meet their deadlines.",
  r"**Hard real-time** systems (airbag deployment, pacemaker, flight control) suffer catastrophic failure if *even one* deadline is missed. **Soft real-time** systems (audio/video streaming, VoIP) merely degrade in quality on occasional misses. **Firm real-time** systems discard late results as useless without catastrophe (e.g., dropped video frames).",
  r"A **process** owns an isolated virtual address space and OS resources (heavyweight context switch); **threads** within a process share code, heap, and open files while keeping private stacks and registers (lightweight switch, preferred in embedded RTOSes like FreeRTOS/VxWorks). **Device drivers** encapsulate hardware register access behind a uniform OS interface.",
 ]),

 sec("Real-time scheduling: Rate Monotonic (RMS) vs Earliest Deadline First (EDF)", [
  r"Consider $n$ periodic, independent, preemptive tasks where task $i$ has worst-case execution time $C_i$ and period (equal to deadline) $T_i$. Total CPU **utilization** is $U = \sum_{i=1}^{n} C_i/T_i$.",
  r"**Rate Monotonic Scheduling (RMS)** is the optimal **fixed-priority** preemptive algorithm: assign higher priority to the task with the **shorter period** (higher frequency). Liu and Layland proved that a task set is guaranteed schedulable under RMS if:",
  r"$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le n\left(2^{1/n} - 1\right) \xrightarrow{n \to \infty} \ln 2 \approx 0.693 \tag{4.8}$$",
  r"(Key values: $100\%$ for $n=1$, $82.8\%$ for $n=2$, $78.0\%$ for $n=3$, $69.3\%$ as $n \to \infty$.) Note that this bound is *sufficient*, not necessary — a harmonic task set (periods are multiples of each other) can still schedule up to $100\%$.",
  r"**Earliest Deadline First (EDF)** is the optimal **dynamic-priority** algorithm: at every instant, run the ready task whose *absolute deadline is closest*. EDF achieves full $100\%$ CPU utilization:",
  r"$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le 1.0 \quad (100\%) \tag{4.9}$$",
  r"EDF beats RMS in utilization, but RMS is simpler to implement and degrades more predictably under transient overload (only low-priority tasks miss deadlines, whereas EDF can suffer a domino effect).",
 ], table=tab("RMS vs EDF real-time scheduling", ["Property", "Rate Monotonic (RMS)", "Earliest Deadline First (EDF)"], [
   ["Priority type", "Static (fixed by period $T_i$)", "Dynamic (closest absolute deadline)"],
   ["Guaranteed utilization bound", r"$n(2^{1/n}-1) \to 69.3\%$", r"$100\%$ ($U \le 1.0$)"],
   ["Runtime overhead", "Very low", "Higher (deadline queue updates)"],
   ["Overload behaviour", "Predictable (lowest-priority misses)", "Unpredictable (domino misses)"],
 ])),

 sec("Synchronization, priority inversion and priority inheritance", [
  r"Shared resources (SPI bus, global buffers) are protected with **mutexes** (mutual exclusion locks with ownership) or **semaphores** (signaling/counting). However, combining priority preemption with locks creates a subtle, famous hazard (which reset NASA's Mars Pathfinder in 1997): **unbounded priority inversion**.",
  r"Priority inversion involves **three** tasks: **Low ($L$)** acquires mutex $M$; **High ($H$)** wakes up, preempts $L$, and blocks waiting for $M$; then **Medium ($M_{\text{task}}$)** wakes up and preempts $L$ indefinitely — so $H$ is stuck waiting behind $M_{\text{task}}$! Two standard RTOS fixes exist: **Priority Inheritance Protocol (PIP)** temporarily boosts $L$'s priority to $H$'s level while $L$ holds $M$ (preventing $M_{\text{task}}$ from preempting $L$); **Priority Ceiling Protocol (PCP)** assigns each mutex a ceiling equal to the highest priority of any task that ever uses it, preventing both priority inversion and deadlock.",
 ]),

 sec("Open-loop vs closed-loop control, sensors and actuators", [
  r"Embedded RTOSes frequently drive physical plants (motors, ovens, drones). An **open-loop** controller applies a pre-computed command without measuring the output (cheap, always stable, but cannot reject disturbances — e.g., a basic toaster). A **closed-loop (feedback)** controller measures the output $y(t)$ with a **sensor**, computes the error $e(t) = r(t) - y(t)$ against the setpoint $r(t)$, and drives an **actuator** via a controller $G(s)$ (most commonly **PID**: Proportional reacts to present error, Integral eliminates steady-state error, Derivative damps overshoot).",
  r"For forward path $G(s)$ and feedback sensor $H(s)$, the closed-loop transfer function is:",
  r"$$T(s) = \frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)} \tag{4.10}$$",
  r"The **characteristic equation** $1 + G(s)H(s) = 0$ governs stability: a continuous system is BIBO stable if and only if all closed-loop poles lie strictly in the **left half of the $s$-plane** ($\text{Re}(s) < 0$).",
 ], diagram="4.5"),
]

EX = [
 ex("RMS and EDF schedulability test",
    r"Two periodic tasks have $(C_1, T_1) = (2, 5)$ and $(C_2, T_2) = (3, 10)$. Check schedulability under both RMS and EDF.",
    [r"Compute total utilization: $U = \frac{2}{5} + \frac{3}{10} = 0.40 + 0.30 = 0.70$ ($70\%$).",
     r"RMS bound for $n = 2$: $2(2^{1/2} - 1) = 2(0.414) = 0.828$ ($82.8\%$). Since $0.70 \le 0.828$, guaranteed schedulable under RMS!",
     r"EDF bound: $1.00$. Since $0.70 \le 1.00$, schedulable under EDF as well."],
    "For $n=2$, memorize $0.828$; for $n=3$, $0.780$; for large $n$, $0.693$."),
 ex("When EDF succeeds but RMS bound fails",
    r"Three tasks have $U_1 = 0.30$, $U_2 = 0.30$, $U_3 = 0.25$. Compare RMS bound vs EDF.",
    [r"Total utilization $U = 0.30 + 0.30 + 0.25 = 0.85$.",
     r"RMS Liu–Layland bound for $n = 3$ is $3(2^{1/3}-1) \approx 0.780$. Since $0.85 > 0.780$, RMS cannot guarantee schedulability from the utilization test alone.",
     r"Since $0.85 \le 1.00$, **EDF** guarantees every deadline is met."],
    r"Between $69.3\%$ and $100\%$, EDF guarantees schedulability whereas RMS needs exact response-time analysis."),
 ex("Closed-loop gain with negative feedback",
    r"A plant has $G(s) = 100$ and unity negative feedback $H(s) = 1$. Find the closed-loop gain and steady-state error for a unit step input.",
    [r"Closed-loop gain $T = \frac{G}{1 + GH} = \frac{100}{1 + 100} = \frac{100}{101} \approx 0.9901$.",
     r"Steady-state error $e_{ss} = 1 - T = \frac{1}{101} \approx 0.99\%$ (an Integral term drives $e_{ss} \to 0$)."],
    "Negative feedback trades high open-loop gain for precision, disturbance rejection, and reduced sensitivity."),
]

replace(P, "4.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Defining RTOS as 'fastest throughput OS'.** Real-time means *predictable, bounded latency* to meet deadlines.",
  r"**Thinking priority inversion only needs 2 tasks.** It requires **3** priorities: High waiting on Low's lock while Medium preempts Low.",
  r"**Using $1 - GH$ instead of $1 + GH$** in the denominator of a *negative* feedback transfer function.",
 ],
 bigPicture=r"Real-time operating systems turn unpredictable general-purpose execution into clockwork: RMS and EDF mathematically prove deadlines will hold, priority inheritance neutralizes lock-induced stalls, and closed-loop feedback control keeps physical machines locked onto their targets.",
 keyPoints=[
  r"RTOS = deterministic deadlines (Hard: catastrophic miss; Soft: degraded quality).",
  r"RMS (fixed priority, shorter period wins): $U \le n(2^{1/n}-1) \to 69.3\%$; EDF (dynamic closest deadline): $U \le 100\%$.",
  r"Priority inversion (H blocked on L, M preempts L) is fixed by Priority Inheritance or Priority Ceiling.",
  r"Negative feedback: $T(s) = \frac{G(s)}{1+G(s)H(s)}$; PID = Proportional + Integral (zero $e_{ss}$) + Derivative (damping).",
 ])

# ============================ 4.6 Hardware description language and IC technology ============================
S = [
 sec("VHDL structure and concurrent vs sequential semantics", [
  r"Designing a chip with millions of gates by hand-drawing schematics is impossible. **Hardware Description Languages (HDLs)** — principally **VHDL** (case-insensitive, strongly typed, Ada-inspired) and **Verilog** (case-sensitive, C-like) — let engineers describe digital hardware in text, simulate it, and **synthesize** it directly into gates or FPGA bitstreams.",
  r"Every VHDL design has two core halves: the **`entity`** declares the external interface (module name and `in`/`out`/`inout`/`buffer` ports), and the **`architecture`** defines the internal behaviour or structure. Unlike C, where statements run one after another, statements directly inside an `architecture` are **concurrent** — they model parallel wires and gates all reacting simultaneously. Inside a **`process(sensitivity_list)`**, statements execute **sequentially** in order, triggered whenever any signal in the sensitivity list changes.",
 ], code=code("vhdl", "VHDL synchronous D flip-flop with asynchronous reset", """
entity dff_async is
    port (clk, rst, d : in std_logic; q : out std_logic);
end entity;

architecture rtl of dff_async is
begin
    process(clk, rst)
    begin
        if rst = '1' then
            q <= '0';                 -- asynchronous reset
        elsif rising_edge(clk) then
            q <= d;                   -- positive-edge triggered register
        end if;
    end process;
end architecture;
""")),

 sec("Signals vs variables and avoiding unintended latches", [
  r"One of the most important (and most tested) HDL distinctions is **signal** vs **variable** assignment in VHDL (and non-blocking `<=` vs blocking `=` in Verilog):",
  r"A **signal** (`sig <= expr;`) represents a physical wire or register; inside a `process`, its new value is *scheduled* and takes effect only when the `process` suspends (at the end of the delta cycle). A **variable** (`var := expr;`, local to a `process`) updates *immediately*, just like a software variable.",
  r"**Unintended latch inference:** in a combinational `process` (no clock edge), if an `if` statement lacks an `else` or a `case` lacks `when others`, hardware must *remember* the previous output value when the condition is false — so the synthesizer inserts an unwanted **level-sensitive latch**, causing timing glitches. Fix: assign default values to every output at the top of the process or cover all branches.",
 ], table=tab("VHDL Signal vs Variable", ["Feature", "Signal (`<=`)", "Variable (`:=`)"], [
   ["Where declared", "`architecture` / `entity`", "Inside `process` / function only"],
   ["Update timing", "Deferred (after process suspends)", "Immediate (next line sees new value)"],
   ["Hardware meaning", "Physical wire or flip-flop", "Temporary intermediate logic"],
   ["Verilog analogue", "Non-blocking (`<=`)", "Blocking (`=`)"],
 ])),

 sec("Timing closure and pipelined HDL modeling", [
  r"In any synchronous digital circuit, data launched from one flip-flop must travel through combinational logic and arrive at the next flip-flop before the next clock edge by at least the **setup time** $t_{\text{su}}$. Thus the maximum safe clock frequency is bounded by the **critical (longest) combinational path**:",
  r"$$T_{\text{clk, min}} = t_{\text{cq}} + t_{\text{comb, max}} + t_{\text{su}}, \qquad f_{\max} = \frac{1}{t_{\text{cq}} + t_{\text{comb, max}} + t_{\text{su}}} \tag{4.11}$$",
  r"Inserting a pipeline register midway through a long combinational cloud halves $t_{\text{comb, max}}$ and nearly doubles $f_{\max}$ at the cost of one extra cycle of latency. **Hold time** ($t_h$) requires $t_{\text{cq}} + t_{\text{comb, min}} \ge t_h$ and is independent of clock frequency.",
 ]),

 sec("IC integration scales, CMOS fabrication and FPGA vs ASIC", [
  r"Integrated circuits scaled exponentially under **Moore's Law** across five classic integration eras: **SSI** ($<10$ gates, basic 74xx gates), **MSI** ($10\text{–}100$, adders/MUXes/decoders), **LSI** ($100\text{–}10\text{k}$, early 8-bit CPUs), **VLSI** ($10\text{k–}1\text{M}$), and **ULSI** ($>1\text{M}$ gates, modern SoCs). Nearly all modern digital ICs use **CMOS** fabrication (photolithography, oxidation, ion implantation, etching, metallization) because complementary PMOS pull-up and NMOS pull-down networks draw almost zero static current.",
  r"To turn synthesized RTL into working silicon, engineers pick either an **FPGA (Field-Programmable Gate Array)** — a prefabricated sea of **Configurable Logic Blocks (CLBs)** containing **$n$-input Look-Up Tables (LUTs)** (an $n$-input LUT implements *any* Boolean function of $n$ variables via a $2^n$-bit SRAM truth table) paired with D flip-flops and programmable routing — or an **ASIC (Application-Specific IC)** (Full-Custom, Standard-Cell, or Gate-Array), which hardwires the gates permanently on silicon for maximum clock speed, smallest die area, and lowest power at high volume.",
 ], table=tab("FPGA vs ASIC", ["Property", "FPGA", "ASIC (Standard-Cell / Full-Custom)"], [
   ["Logic fabric", "SRAM LUTs + D-FFs + programmable routing", "Fixed standard-cell CMOS gates"],
   ["Reprogrammable?", "Yes (in the field)", "No (fixed at foundry)"],
   ["Time-to-market / NRE", "Days / very low NRE", "Months–year / very high NRE"],
   ["Speed, power, unit cost", "Moderate speed, higher power/unit cost", "Fastest, lowest power, cheapest at volume"],
 ])),
]

EX = [
 ex("Maximum clock frequency from timing parameters",
    r"A synchronous pipeline stage has flip-flop clock-to-Q delay $t_{\text{cq}} = 1.2\text{ ns}$, worst-case combinational delay $t_{\text{comb}} = 6.3\text{ ns}$, and setup time $t_{\text{su}} = 0.5\text{ ns}$. Find $T_{\text{clk, min}}$ and $f_{\max}$.",
    [r"$T_{\text{clk, min}} = t_{\text{cq}} + t_{\text{comb}} + t_{\text{su}} = 1.2 + 6.3 + 0.5 = 8.0\text{ ns}$.",
     r"$f_{\max} = \frac{1}{8.0 \times 10^{-9}\text{ s}} = 125\text{ MHz}$."],
    r"Hold time $t_h$ does NOT enter $f_{\max}$; lowering the clock never fixes a hold-time violation!"),
 ex("Signal vs variable trace in VHDL",
    r"Inside a VHDL process with initial `a = 2`, `b = 5`: if `a` and `b` are **signals**, what are their values after `a <= b; b <= a;` finishes? What if they are **variables** with `a := b; b := a;`?",
    [r"With **signals** (`<=`): both right-hand sides read the *old* values (`b = 5`, `a = 2`), and updates commit when the process suspends → `a = 5, b = 2` (clean **swap**!).",
     r"With **variables** (`:=`): `a := b` immediately overwrites `a` with `5`; then `b := a` copies `5` into `b` → `a = 5, b = 5` (no swap)."],
    "Deferred signal updates (`<=`) let registers swap cleanly on the same clock edge without a temporary variable."),
 ex("FPGA LUT capacity",
    r"How many SRAM bits does a single 4-input LUT contain, and how many distinct Boolean functions of 4 variables can it implement?",
    [r"A 4-input truth table has $2^4 = 16$ rows, so the LUT holds **$16$ SRAM configuration bits**.",
     r"Each of the 16 bits can be 0 or 1 independently, so it can implement all $2^{16} = 65{,}536$ possible 4-variable Boolean functions."],
    "An $n$-input LUT = $2^n$-bit SRAM storing the entire truth table."),
]

replace(P, "4.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Leaving out an `else` in a combinational VHDL `process`.** This infers an unintended latch instead of pure combinational logic.",
  r"**Confusing VHDL case sensitivity with Verilog.** VHDL is **case-insensitive** (`CLK == clk`); Verilog is **case-sensitive**.",
  r"**Including hold time $t_h$ in the $f_{\max}$ formula.** Only $t_{\text{cq}} + t_{\text{comb}} + t_{\text{su}}$ (plus clock skew) sets $f_{\max}$.",
 ],
 bigPicture=r"HDLs let engineers describe parallel silicon in readable code, verify timing before spending a rupee on fabrication, and target either instant, reprogrammable FPGA LUTs or ultra-efficient custom CMOS ASICs.",
 keyPoints=[
  r"VHDL: `entity` (ports) + `architecture` (concurrent outside `process`, sequential inside `process`); case-insensitive.",
  r"Signal (`<=`) updates deferred; Variable (`:=`) updates immediately; incomplete `if`/`case` infers a latch.",
  r"$f_{\max} = \frac{1}{t_{\text{cq}} + t_{\text{comb}} + t_{\text{su}}}$; pipelining shortens $t_{\text{comb}}$ to raise $f_{\max}$.",
  r"IC scales: SSI ($<10$), MSI ($10\text{–}100$), LSI ($100\text{–}10\text{k}$), VLSI ($>10\text{k}$); FPGA uses $n$-input LUTs ($2^n$ SRAM bits) + D-FFs.",
 ])
