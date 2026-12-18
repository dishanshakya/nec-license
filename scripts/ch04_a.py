import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch04.json"


def code(lang, caption, snippet):
    return {"language": lang, "caption": caption, "snippet": snippet.strip("\n")}


# ============================ 4.1 Control and central processing units ============================
S = [
 sec("The CPU datapath and the fetch–decode–execute cycle", [
  r"A processor executes a stored program by repeating one rhythm billions of times per second: **fetch** the next instruction from memory, **decode** its bit pattern to learn what operation and operands it specifies, and **execute** it inside the datapath. Five special registers coordinate this cycle: the **Program Counter (PC)** holds the address of the next instruction; the **Memory Address Register (MAR)** drives the address bus; the **Memory Buffer/Data Register (MBR/MDR)** holds data moving to or from RAM; the **Instruction Register (IR)** holds the fetched opcode; and the **Status/Flag Register (PSW)** records ALU outcomes (Zero, Carry, Sign, Overflow).",
  r"In register-transfer notation, a single instruction fetch unfolds as $\text{MAR} \leftarrow \text{PC}$, $\text{MDR} \leftarrow M[\text{MAR}]$, $\text{PC} \leftarrow \text{PC} + \Delta$, and $\text{IR} \leftarrow \text{MDR}$. Overall CPU execution time for a program with instruction count $\text{IC}$, average cycles per instruction $\text{CPI}$, and clock period $T_{\text{clk}} = 1/f_{\text{clk}}$ is the fundamental **Iron Law of Processor Performance**:",
  r"$$T_{\text{CPU}} = \text{IC} \times \text{CPI} \times T_{\text{clk}} = \frac{\text{IC} \times \text{CPI}}{f_{\text{clk}}} \tag{4.1}$$",
  r"Notice that improving *only* clock frequency does not guarantee a faster CPU if $\text{CPI}$ or $\text{IC}$ grows disproportionately.",
 ]),

 sec("Hardwired vs microprogrammed control units", [
  r"The **Control Unit (CU)** translates the opcode in `IR` and condition flags into the exact sequence of control signals (register enables, ALU select lines, bus muxes) needed in each clock cycle. Two classic architectures exist:",
  r"A **hardwired control unit** implements the control signals directly as a finite state machine built from combinational logic gates and decoders. Because signals pass through only a few gate delays, it is **very fast** and ideal for fixed-format RISC processors, but any change to the instruction set requires redesigning the hardware.",
  r"A **microprogrammed control unit** (invented by Maurice Wilkes) stores each instruction's control sequence as **microinstructions** inside a fast on-chip **Control Memory (ROM)**. A microprogram counter (`μPC`) steps through the micro-routine. It is slower than hardwired logic, but flexible and systematic — ideal for complex CISC instruction sets. Microinstructions are **horizontal** (wide word, one bit per control line, fast and parallel) or **vertical** (narrow encoded fields needing external decoders, compact but less parallel).",
 ], table=tab("Hardwired vs Microprogrammed Control", ["Feature", "Hardwired", "Microprogrammed"], [
   ["Implementation", "Combinational gates + FSM", "Control Memory (ROM) + sequencer"],
   ["Speed", "Fastest", "Slower (ROM lookup per cycle)"],
   ["Flexibility / bug fixes", "Difficult (hardware change)", "Easy (update microcode)"],
   ["Typical ISA", "RISC (ARM, MIPS, RISC-V)", "CISC (x86 complex ops)"],
 ])),

 sec("Instruction formats, addressing modes and RISC vs CISC", [
  r"Instructions differ in how many explicit operand addresses they carry: **3-address** (`ADD R1, R2, R3`, shortest programs, longest instructions), **2-address** (`ADD R1, R2`), **1-address** (accumulator machine: `ADD X` means `AC ← AC + M[X]`), and **0-address** (stack machine: `ADD` pops top two values and pushes their sum).",
  r"**Addressing modes** define how the CPU computes the **Effective Address (EA)** of an operand from the instruction's address field $A$. **Immediate** (`MOV R1, #5`) embeds the constant itself in the instruction (no memory fetch). **Direct** uses $\text{EA} = A$. **Register / Register Indirect** uses a register value directly or as a pointer ($\text{EA} = [R]$). **Indexed / Base-displacement** ($\text{EA} = [R] + A$) walks arrays and struct fields cleanly. **PC-relative** ($\text{EA} = \text{PC} + A$) encodes branch targets relative to the current instruction, enabling **position-independent (relocatable) code**.",
  r"**RISC** (Reduced Instruction Set Computer) favours fixed-length instructions, a **load/store architecture** (only `LOAD`/`STORE` touch memory; ALU ops work strictly on registers), large general-purpose register files, and hardwired single-cycle pipelined execution. **CISC** (Complex Instruction Set Computer) uses variable-length instructions, rich memory-to-memory addressing modes, and microprogrammed control to minimize code size.",
 ]),

 sec("Instruction pipelining and pipeline hazards", [
  r"An assembly line does not make one car faster from start to finish — it finishes a new car every minute by overlapping stages. **Instruction pipelining** splits execution into $k$ stages (classically 5: **IF** Fetch, **ID** Decode, **EX** Execute, **MEM** Memory, **WB** Write-Back) separated by pipeline registers. Executing $N$ independent instructions takes $k$ cycles for the first instruction and $1$ cycle for each of the remaining $N - 1$:",
  r"$$T_{\text{pipe}} = (k + N - 1)\,T_{\text{clk}}, \qquad S = \frac{kN}{k + N - 1} \xrightarrow{N \to \infty} k \tag{4.2}$$",
  r"Pipelining therefore improves **throughput**, *not* single-instruction latency (latch overhead slightly increases individual latency). Real programs cannot always sustain ideal speedup $k$ because of **pipeline hazards**, which insert stall bubbles ($\text{CPI}_{\text{eff}} = \text{CPI}_{\text{base}} + \text{stalls/instr}$):",
  r"**1. Structural hazards:** two stages need the same hardware resource in the same cycle (e.g., IF and MEM sharing one unified memory). Fix: split instruction and data caches (Harvard L1).",
  r"**2. Data hazards:** an instruction depends on a result still in flight — **RAW** (Read After Write, true dependency), **WAR** (anti-dependency), and **WAW** (output dependency). Fix: **operand forwarding (bypassing)** routes the ALU output straight back to the next EX input; a load-use RAW still requires a 1-cycle stall or compiler instruction scheduling.",
  r"**3. Control (branch) hazards:** the next PC is unknown until a branch resolves. Fix: **branch prediction** (static or dynamic 2-bit predictors), branch target buffers, or delayed branches.",
 ], diagram="4.1", table=tab("Pipeline hazards and standard remedies", ["Hazard", "Cause", "Hardware / Compiler Fix"], [
   ["Structural", "Hardware resource conflict", "Separate I-cache & D-cache; duplicate units"],
   ["Data (RAW)", "Reading a register before earlier write finishes", "Forwarding (bypassing); interlock stall; scheduling"],
   ["Control", "Conditional branch changes PC", "Branch prediction; delayed branch; early resolution"],
 ])),
]

EX = [
 ex("5-stage pipeline time and speedup",
    r"A 5-stage pipeline has a clock period of $2\text{ ns}$. Compute the time to execute $N = 100$ independent instructions and the speedup over a non-pipelined processor whose instruction time is $5 \times 2 = 10\text{ ns}$.",
    [r"Pipelined cycles $= k + N - 1 = 5 + 100 - 1 = 104$ cycles.",
     r"Pipelined time $= 104 \times 2\text{ ns} = 208\text{ ns}$; non-pipelined time $= 100 \times 10\text{ ns} = 1000\text{ ns}$.",
     r"Speedup $S = 1000 / 208 \approx 4.81$ (approaches $k = 5$ as $N \to \infty$)."],
    "Only the first instruction pays the full $k$-cycle fill latency; the rest retire at 1 per cycle."),
 ex("CPU Iron Law with pipeline stalls",
    r"A $2\text{ GHz}$ processor runs $10^9$ instructions with $\text{CPI}_{\text{base}} = 1.0$. Branches are $20\%$ of instructions, and $25\%$ of branches are mispredicted with a $4$-cycle penalty. Find $\text{CPI}_{\text{eff}}$ and total execution time.",
    [r"Stalls per instruction $= 0.20 \times 0.25 \times 4 = 0.20$.",
     r"$\text{CPI}_{\text{eff}} = 1.0 + 0.20 = 1.20$.",
     r"$T_{\text{CPU}} = \frac{10^9 \times 1.20}{2 \times 10^9\text{ Hz}} = 0.60\text{ s}$."],
    "Always multiply branch fraction × misprediction rate × penalty to get average stalls per instruction."),
 ex("Identifying a RAW data hazard",
    r"In `ADD R1, R2, R3` followed immediately by `SUB R4, R1, R5`, name the hazard and explain how forwarding eliminates the stall.",
    [r"`SUB` reads `R1` in its EX stage before `ADD` has written `R1` in its WB stage → **RAW (Read After Write)** data hazard.",
     r"With EX-to-EX forwarding, `ADD`'s ALU result (sitting in the EX/MEM register) is routed straight into `SUB`'s ALU input, eliminating all stall cycles."],
    "ALU-to-ALU RAW is solved with zero stalls by forwarding; LOAD-to-ALU still needs 1 stall cycle."),
]

replace(P, "4.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Claiming pipelining reduces individual instruction latency.** It increases *throughput*; single-instruction time stays $k\,T_{\text{clk}}$ (or slightly higher due to latch delay).",
  r"**Confusing direct and immediate addressing.** Immediate puts the *value* in the instruction; direct puts the *memory address* of the value.",
  r"**Forgetting that RISC is load/store.** ALU instructions in pure RISC never read or write RAM directly.",
 ],
 bigPicture=r"Every modern CPU balances three levers from the Iron Law — instruction count, CPI, and clock rate. Understanding how the datapath fetches and executes instructions, how the control unit choreographs signals, and how pipelining overlaps work (while taming hazards) explains why RISC pipelines dominate modern silicon.",
 keyPoints=[
  r"Iron Law: $T_{\text{CPU}} = \text{IC} \times \text{CPI} / f_{\text{clk}}$; Fetch uses PC → MAR → MDR → IR.",
  r"Hardwired CU = fast, fixed (RISC); Microprogrammed CU = ROM-based, flexible (CISC).",
  r"PC-relative addressing ($\text{EA} = \text{PC} + \text{offset}$) supports branches and relocatable code.",
  r"Pipeline time $= (k + N - 1)T_{\text{clk}}$, ideal speedup $\to k$ (improves throughput, not latency).",
  r"Hazards: Structural (split I/D cache), Data/RAW (forwarding/stall), Control (branch prediction).",
 ])

# ============================ 4.2 Computer arithmetic and memory system ============================
S = [
 sec("Two's complement arithmetic and signed overflow", [
  r"Signed integer hardware uses **two's complement** because it has a single zero and lets one binary adder perform both addition and subtraction ($A - B = A + \bar{B} + 1$). An $n$-bit two's complement word represents $[-2^{n-1},\; 2^{n-1}-1]$. Adding two numbers of *opposite* signs can never overflow; **signed overflow** occurs only when two numbers of the *same* sign produce a result of the *opposite* sign, detected in hardware by XORing the carry-in and carry-out of the sign bit (MSB):",
  r"$$V = C_{\text{in, MSB}} \oplus C_{\text{out, MSB}} \tag{4.3}$$",
  r"To widen a signed number (e.g., 8-bit to 16-bit), perform **sign extension** by replicating the MSB across the new upper bits (`11111011` = $-5$ stays $-5$ as `11111111 11111011`).",
 ]),

 sec("Booth's multiplication and restoring division", [
  r"Multiplying two unsigned $n$-bit numbers is simple shift-and-add, but signed two's complement numbers fail under naive shift-and-add. **Booth's algorithm** multiplies signed numbers uniformly by recoding runs of consecutive `1`s (e.g., $01110_2 = 2^4 - 2^1$) into just one subtraction at the start of the run and one addition at the end. Append an extra bit $Q_{-1} = 0$ to the right of multiplier $Q$, initialize accumulator $A = 0$, and repeat $n$ times:",
  r"Inspect the pair $(Q_0, Q_{-1})$: `01` → $A \leftarrow A + M$; `10` → $A \leftarrow A - M$; `00` or `11` → no ALU op. Then perform an **arithmetic right shift** (preserving the sign bit of $A$) on $(A, Q, Q_{-1})$. After $n$ cycles, the $2n$-bit signed product sits in $(A, Q)$.",
  r"In **restoring division** (dividend in $Q$, divisor in $M$, $A = 0$), each of the $n$ steps shifts $(A, Q)$ left by 1 bit and computes $A \leftarrow A - M$. If $A < 0$, set quotient bit $Q_0 = 0$ and **restore** $A \leftarrow A + M$; otherwise set $Q_0 = 1$. **Non-restoring division** avoids the restore addition by adding $M$ on the next step instead of subtracting.",
 ], table=tab("Booth's algorithm 2-bit action table", ["$(Q_0, Q_{-1})$", "Action on accumulator $A$", "Next step"], [
   ["`00`", "None (middle of zeros)", "Arithmetic right shift $(A, Q, Q_{-1})$"],
   ["`01`", r"$A \leftarrow A + M$ (end of 1-run)", r"Arithmetic right shift $(A, Q, Q_{-1})$"],
   ["`10`", r"$A \leftarrow A - M$ (start of 1-run)", r"Arithmetic right shift $(A, Q, Q_{-1})$"],
   ["`11`", "None (middle of ones)", "Arithmetic right shift $(A, Q, Q_{-1})$"],
 ])),

 sec("IEEE 754 floating-point representation", [
  r"Real numbers spanning astronomical and subatomic scales are stored in **IEEE 754** binary scientific notation: a sign bit $S$, a biased exponent $E$, and a normalized fraction (mantissa) $M$ with an **implicit leading `1.`** (hidden bit) for normal numbers:",
  r"$$(-1)^S \times (1.M)_2 \times 2^{E - \text{Bias}} \tag{4.4}$$",
  r"**Single precision (32-bit `float`):** 1 sign bit, 8 exponent bits ($\text{Bias} = 127$), 23 fraction bits. **Double precision (64-bit `double`):** 1 sign bit, 11 exponent bits ($\text{Bias} = 1023$), 52 fraction bits. Special encodings: $E = 0, M = 0$ is $\pm 0$; $E = 0, M \ne 0$ is subnormal; $E = \text{all 1s}, M = 0$ is $\pm\infty$; $E = \text{all 1s}, M \ne 0$ is `NaN`.",
 ]),

 sec("The memory hierarchy, SRAM vs DRAM and AMAT", [
  r"No single memory technology is simultaneously tiny-latency, huge-capacity, and cheap. Computers exploit the **principle of locality** — **temporal locality** (recently used items will be used again soon, e.g., loop variables) and **spatial locality** (nearby addresses will be used soon, e.g., array walks) — to build a pyramid: **Registers → L1/L2/L3 Cache (SRAM) → Main RAM (DRAM) → SSD/Disk**.",
  r"**SRAM** stores each bit in a 6-transistor (`6T`) bistable latch: blazingly fast and needs no refresh, but bulky and costly (used for caches). **DRAM** stores each bit as charge on a tiny capacitor behind 1 transistor (`1T1C`): dense and cheap, but leaky, so it requires periodic **refresh** every few milliseconds (used for main RAM). Cache performance is measured by **Average Memory Access Time (AMAT)**:",
  r"$$\text{AMAT} = T_{\text{hit}} + \text{MissRate} \times \text{MissPenalty} \tag{4.5}$$",
 ]),

 sec("Cache mapping, write policies and virtual memory (TLB)", [
  r"When the CPU issues a physical address, the cache hardware splits its bits into three fields: **Tag**, **Index**, and **Block Offset** ($\text{Offset} = \log_2(\text{BlockSize})$, $\text{Index} = \log_2(\text{Number of Sets})$). Three mapping schemes trade off hardware cost against conflict misses:",
  r"**Direct-mapped** ($1$-way): each memory block maps to exactly one line (`block mod lines`) — fast and cheap, but prone to conflict thrashing. **Fully associative** ($N$-way, $1$ set, $0$ index bits): a block can go anywhere — zero conflict misses, but requires parallel tag comparators on every line. **$k$-way set-associative**: compromises by grouping lines into sets of $k$ ways (using LRU/FIFO replacement within a set). On writes, **write-through** updates cache and RAM simultaneously (simple, high bus traffic), while **write-back** updates only the cache and sets a **dirty bit**, writing to RAM only when the line is evicted.",
  r"**Virtual memory** lets each process see a private, contiguous virtual address space larger than physical RAM by dividing memory into fixed **pages** (e.g., 4 KB) mapped through a **page table**. Because consulting a page table in RAM on every memory access would double latency, CPUs cache recent virtual-to-physical translations in a tiny, fully associative hardware cache called the **TLB (Translation Lookaside Buffer)**.",
 ], diagram="cache_addr", table=tab("Cache mapping comparison", ["Mapping", "Sets", "Index bits", "Comparators", "Conflict misses"], [
   ["Direct-mapped", "$L$ (lines)", r"$\log_2 L$", "1", "Highest"],
   ["$k$-way set-assoc.", "$L / k$", r"$\log_2(L/k)$", "$k$", "Low"],
   ["Fully associative", "$1$", "$0$", "$L$", "None (only capacity/compulsory)"],
 ])),
]

EX = [
 ex("IEEE 754 single-precision encoding",
    r"Encode $-13.25_{10}$ in IEEE 754 single precision (32-bit).",
    [r"Sign bit $S = 1$ (negative). Convert magnitude: $13.25_{10} = 1101.01_2 = 1.10101_2 \times 2^3$.",
     r"Biased exponent $E = 3 + 127 = 130 = 10000010_2$.",
     r"Fraction $M$ (drop leading `1.` and pad to 23 bits): `10101000000000000000000`.",
     r"32-bit hex: `1 10000010 10101000...` = `0xC1540000`."],
    "Always normalize to `1.xxxx × 2^e`, add bias 127, and drop the hidden leading 1."),
 ex("Cache address bit split",
    r"A byte-addressable CPU has 32-bit addresses and a 64 KB, 4-way set-associative cache with 64-byte blocks. Find the Tag, Index, and Block Offset bit widths.",
    [r"Block offset $= \log_2(64) = 6$ bits.",
     r"Total cache lines $= 64\text{ KB} / 64\text{ B} = 1024$ lines; number of sets $= 1024 / 4 = 256$ sets.",
     r"Index $= \log_2(256) = 8$ bits; Tag $= 32 - 8 - 6 = 18$ bits."],
    "Divide total cache size by (block size × associativity) to get the number of sets."),
 ex("AMAT calculation",
    r"An L1 cache has $T_{\text{hit}} = 2\text{ ns}$, hit rate $95\%$, and miss penalty $80\text{ ns}$. Find AMAT.",
    [r"$\text{MissRate} = 1 - 0.95 = 0.05$.",
     r"$\text{AMAT} = 2 + 0.05 \times 80 = 2 + 4 = 6\text{ ns}$."],
    "Even a small 5% miss rate triples effective access time when RAM is 40× slower."),
 ex("Signed overflow check",
    r"Add two 4-bit signed numbers $+6$ (`0110`) and $+5$ (`0101`) and check $V = C_{\text{in, MSB}} \oplus C_{\text{out, MSB}}$.",
    [r"`0110 + 0101 = 1011` ($-5$ in 4-bit 2's complement — wrong sign!).",
     r"Carry into MSB (bit 3) is $C_{\text{in}} = 1$; carry out of MSB is $C_{\text{out}} = 0$.",
     r"$V = 1 \oplus 0 = 1$ → signed overflow detected."],
    r"For signed numbers, a carry-out alone is NOT overflow; $C_{\text{in, MSB}} \oplus C_{\text{out, MSB}}$ is."),
]

replace(P, "4.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using carry-out alone to detect signed overflow.** Carry-out signals *unsigned* overflow; signed overflow requires $C_{\text{in, MSB}} \oplus C_{\text{out, MSB}}$.",
  r"**Forgetting to drop the hidden `1.` in IEEE 754 mantissa** or using bias $128$ instead of $127$.",
  r"**Confusing lines with sets in set-associative caches.** Index bits come from $\log_2(\text{sets})$, not $\log_2(\text{lines})$.",
 ],
 bigPicture=r"Arithmetic units give CPUs the ability to crunch signed integers and vast floating-point numbers in silicon, while the memory hierarchy — SRAM caches, DRAM main memory, and TLB-accelerated virtual memory — bridges the massive speed gap between a GHz processor core and slow bulk storage.",
 keyPoints=[
  r"2's complement range $[-2^{n-1}, 2^{n-1}-1]$; signed overflow $V = C_{\text{in, MSB}} \oplus C_{\text{out, MSB}}$.",
  r"Booth's scan: `01` $\to +M$, `10` $\to -M$, `00`/`11` $\to$ shift only (arithmetic right shift).",
  r"IEEE 754: $(-1)^S (1.M)\times 2^{E-\text{Bias}}$ (bias $127$ single, $1023$ double).",
  r"SRAM (`6T`, fast, no refresh) for cache; DRAM (`1T1C`, dense, refreshed) for RAM; $\text{AMAT} = T_{\text{hit}} + m\cdot T_{\text{miss}}$.",
  r"Address = Tag + Index + Offset; write-back uses a dirty bit; TLB caches page-table translations.",
 ])

# ============================ 4.3 Input-Output organization and multiprocessor ============================
S = [
 sec("I/O transfer modes: programmed I/O, interrupts and DMA", [
  r"Peripherals (disks, NICs, keyboards) are orders of magnitude slower than CPUs and have different data formats, so they connect through **I/O interfaces** (mapped either in **memory-mapped I/O**, sharing RAM's address space and instructions, or **isolated/port-mapped I/O**, using dedicated `IN`/`OUT` instructions). Three mechanisms move data between I/O and memory:",
  r"**1. Programmed I/O (Polling):** the CPU spins in a tight loop checking the device's status flag until ready, then copies one word. Simple, but wastes nearly $100\%$ of CPU cycles waiting.",
  r"**2. Interrupt-driven I/O:** the CPU runs other work; when the device is ready, it asserts an **IRQ** line. The CPU saves its state, runs an **Interrupt Service Routine (ISR)** to transfer the word, and resumes. Great for low-rate events (keyboards, timers), but still interrupts the CPU on *every word* during high-speed disk transfers.",
  r"**3. Direct Memory Access (DMA):** a dedicated **DMA controller** takes ownership of the system bus (via `HOLD`/`HLDA` bus arbitration) and streams an entire block directly between the I/O device and RAM. The CPU only spends a few instructions programming the DMA (start address, word count, direction) and receives a single interrupt when the whole block finishes. DMA transfers occur in **burst mode** (holds bus until done), **cycle stealing** (steals one bus cycle at a time), or **transparent mode** (uses only cycles when CPU isn't on the bus).",
 ], diagram="dma_io", table=tab("I/O transfer modes compared", ["Mode", "CPU involvement", "Hardware cost", "Best suited for"], [
   ["Programmed I/O (Polling)", "100% busy waiting", "Lowest", "Tiny microcontrollers, ultra-short waits"],
   ["Interrupt-driven I/O", "Per word / event (ISR)", "Medium", "Keyboards, UART, moderate-rate sensors"],
   ["DMA", "Setup + completion IRQ only", "Highest (DMA ctrl)", "Disk, NIC, audio/video bulk streams"],
 ])),

 sec("Parallel computing and Flynn's taxonomy", [
  r"When single-core frequency scaling hit power and thermal walls, performance moved to parallelism. **Flynn's taxonomy** classifies computer architectures by the number of simultaneous **Instruction** streams and **Data** streams:",
  r"**SISD** (Single Instruction, Single Data): classical uniprocessor executing one instruction on one datum at a time. **SIMD** (Single Instruction, Multiple Data): one control unit broadcasts the same instruction to many ALUs operating on different data lanes — the model behind **vector processors**, CPU AVX/NEON extensions, and **GPUs**. **MISD** (Multiple Instruction, Single Data): rare; used in fault-tolerant redundant flight computers (triple modular redundancy). **MIMD** (Multiple Instruction, Multiple Data): independent cores executing independent programs on independent data — every modern **multicore CPU** and server cluster.",
 ]),

 sec("SMP vs NUMA and interconnection networks", [
  r"Shared-memory MIMD systems fall into two organizations. In **SMP (Symmetric Multiprocessing)** / **UMA** (Uniform Memory Access), all processors share one centralized memory pool with equal latency over a common bus or switch — easy to program, but bus contention limits scalability beyond a handful of cores. In **NUMA (Non-Uniform Memory Access)**, each processor socket has fast *local* RAM while still able to access *remote* RAM across an interconnect at higher latency — scaling cleanly to hundreds of cores.",
  r"Connecting $N$ processors to $N$ memory modules requires an **interconnection network** trading off cost against bandwidth. A **shared bus** is $O(1)$ cost but serializes all traffic. A full **crossbar switch** allows all $N$ non-conflicting pairs to communicate simultaneously with zero blocking, at quadratic switch cost. Multistage networks like the **Omega network** use $\log_2 N$ stages of $2\times 2$ switches to achieve a logarithmic cost compromise:",
  r"$$\text{Crossbar switches} = N^2, \qquad \text{Omega } (2\times 2)\text{ switches} = \frac{N}{2}\log_2 N \tag{4.6}$$",
 ]),

 sec("The cache coherence problem and the MESI protocol", [
  r"In a multicore SMP system, each core has its own private L1/L2 cache. Suppose Core 0 and Core 1 both read address `X = 5` into their caches, and Core 0 then updates `X = 9` in its write-back cache. If Core 1 reads `X` again, it sees the **stale** value `5` — this is the **cache coherence problem**.",
  r"Bus-based multiprocessors solve this with **snooping protocols**: every cache controller watches ('snoops') the shared bus for read/write broadcasts. The industry-standard **MESI** write-invalidate protocol tags every cache line with one of four states:",
  r"**M (Modified):** dirty and present *only* in this cache (RAM is stale; must supply data or write back if another core reads it). **E (Exclusive):** clean (matches RAM) and present *only* in this cache — crucially, a subsequent write by this core transitions **E → M silently** without any bus invalidation traffic! **S (Shared):** clean and potentially present in multiple caches; writing requires broadcasting an invalidation so other copies become **I (Invalid)** (line not valid in this cache).",
 ], table=tab("MESI cache coherence states", ["State", "Valid?", "Clean / Dirty?", "In other caches?", "On local write"], [
   ["**M** (Modified)", "Yes", "Dirty (RAM stale)", "No (unique)", "Write silently (stay M)"],
   ["**E** (Exclusive)", "Yes", "Clean (matches RAM)", "No (unique)", "Write silently (**E → M**, no bus traffic)"],
   ["**S** (Shared)", "Yes", "Clean (matches RAM)", "Maybe", "Broadcast Invalidate → **M**"],
   ["**I** (Invalid)", "No", "—", "—", "Read-for-Ownership miss → **M**"],
 ])),
]

EX = [
 ex("Crossbar vs Omega network switch count",
    r"Compare the number of switches required to connect $N = 16$ processors to $16$ memory banks using a full crossbar vs an Omega network.",
    [r"Full crossbar: $N^2 = 16^2 = 256$ crosspoint switches.",
     r"Omega network: $\frac{N}{2}\log_2 N = \frac{16}{2} \times 4 = 8 \times 4 = 32$ ($2\times 2$ switch boxes across $4$ stages)."],
    r"Omega cuts quadratic $O(N^2)$ hardware down to $O(N\log N)$ at the expense of possible internal blocking."),
 ex("Tracing MESI state transitions",
    r"Line `X` is invalid in both Core 0 and Core 1. Trace the MESI states of Core 0 and Core 1 through: (1) Core 0 reads `X`, (2) Core 1 reads `X`, (3) Core 0 writes `X`.",
    [r"(1) Core 0 reads `X` (no other core has it) → Core 0 enters **E**, Core 1 stays **I**.",
     r"(2) Core 1 reads `X` (Core 0 snoops the read) → both Core 0 and Core 1 enter **S**.",
     r"(3) Core 0 writes `X` → Core 0 broadcasts Invalidate and enters **M**; Core 1 transitions **S → I**."],
    "Remember: first lonely reader gets **E**; a second reader drops both to **S**; any writer forces everyone else to **I**."),
 ex("DMA CPU overhead savings",
    r"A disk transfers $4\text{ KB}$ ($1024$ 32-bit words). Interrupt-driven I/O takes $50$ CPU cycles per word; DMA takes $200$ cycles for setup and $100$ cycles for the completion interrupt. Compute the CPU cycles saved by DMA.",
    [r"Interrupt-driven I/O: $1024 \times 50 = 51{,}200$ CPU cycles.",
     r"DMA: $200 + 100 = 300$ CPU cycles.",
     r"Cycles saved: $51{,}200 - 300 = 50{,}900$ cycles ($>99.4\%$ CPU overhead eliminated)."],
    "DMA's advantage grows linearly with block size."),
]

replace(P, "4.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Thinking DMA needs the CPU for each word.** The CPU only configures start address/count and handles the final completion interrupt.",
  r"**Classifying GPUs as MIMD instead of SIMD.** GPUs execute lockstep warps/wavefronts (SIMD/SIMT); multicore CPUs are MIMD.",
  r"**Forgetting why state E exists in MESI.** Without E, a core reading and then immediately writing a private variable would waste a bus invalidation transaction.",
 ],
 bigPicture=r"Fast CPUs starve without fast I/O and scalable multiprocessing. DMA frees the CPU from byte-shuffling, Flynn's taxonomy frames how parallel silicon is organized, interconnection networks balance cost against contention, and MESI snooping keeps private multicore caches telling the same truth.",
 keyPoints=[
  r"I/O: Polling (CPU spins), Interrupts (ISR per word), DMA (bulk transfer via HOLD/HLDA, CPU only on setup + end).",
  r"Flynn: SISD (single core), SIMD (GPU/vector), MISD (redundant fault-tolerant), MIMD (multicore SMP/NUMA).",
  r"Interconnects: Crossbar $= N^2$ switches; Omega $= \frac{N}{2}\log_2 N$ ($2\times 2$ switches).",
  r"MESI states: Modified, Exclusive (silent E→M on write), Shared, Invalid.",
 ])
