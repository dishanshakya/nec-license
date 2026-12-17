import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace
P = "scripts/book/ch02.json"

# ============================ 2.4 Microprocessor ============================
S = [
 sec("What a microprocessor is", [
  r"A **microprocessor** is a CPU on one chip: it fetches instructions from memory, decodes them and executes them using an ALU, registers and control logic. It talks to memory and I/O over three buses: the **address bus** (CPU → memory, unidirectional; $n$ lines address $2^n$ locations), the **data bus** (bidirectional; width defines the word size) and the **control bus** (RD, WR, IO/M̄, ALE...). A microcomputer = microprocessor + memory + I/O.",
 ]),
 sec("The Intel 8085", [
  r"The **8085** is an 8-bit processor with a 16-bit address bus (so $2^{16} = 64\,\text{KB}$ of memory), $+5\,\text{V}$ supply, on-chip clock generator and a $3\,\text{MHz}$ typical clock. To save pins, the low address byte and data share pins **AD₇–AD₀**. During the first clock cycle (T₁) these lines carry $A_7$–$A_0$ while **ALE** (Address Latch Enable) is high; an external latch (74LS373) captures them and ALE falling separates address from data for the rest of the cycle.",
  r"**Registers.** Accumulator **A** (8-bit; most ALU results); general registers **B, C, D, E, H, L** (8-bit, pairable as BC, DE, HL; **HL** is the memory pointer *M*); **SP** (16-bit stack pointer); **PC** (16-bit program counter); temporary registers; instruction register. **Flags** (5): **S** sign, **Z** zero, **AC** auxiliary carry, **P** parity, **CY** carry. The flag register is part of the **PSW** (A + flags) saved by PUSH PSW.",
  r"**Stack.** A LIFO region in RAM addressed by SP, growing *downward*: `PUSH rp` stores the register pair and decrements SP by 2; `POP rp` reads and increments SP by 2. `CALL` pushes the return address; `RET` pops it.",
 ], diagram="bus8085"),
 sec("The Intel 8086", [
  r"The **8086** is a 16-bit processor with a 20-bit address bus ($2^{20} = 1\,\text{MB}$). It is split into two units that work in parallel: the **BIU** (Bus Interface Unit) fetches instructions into a **6-byte prefetch queue** (an instruction *pipeline*) and computes addresses; the **EU** (Execution Unit) decodes and executes from the queue. This overlap of fetch and execute is the main speed gain over the 8085.",
  r"**Segmentation.** A 16-bit register cannot span 1 MB, so memory is divided into 64 KB **segments** (Code, Data, Stack, Extra). A logical address is `segment:offset`, and the BIU forms the **physical address**:",
  r"$$\text{PA} = (\text{Segment}\times10\text{H}) + \text{Offset} \tag{2.9}$$",
  r"That is, shift the segment value left 4 bits (multiply by 16) and add the offset. Example: $\text{CS}=2000\text{H}$, $\text{IP}=0150\text{H}$ → $\text{PA} = 20000\text{H}+0150\text{H} = 20150\text{H}$. **Registers:** AX, BX, CX, DX (16-bit general, each split into high/low bytes); SP, BP (stack), SI, DI (index); CS, DS, SS, ES (segments); IP. **Flags:** 9 total — six status (CF, PF, AF, ZF, SF, OF) and three control (**TF** trap, **IF** interrupt, **DF** direction). Modes: *minimum* (single processor, generates control signals itself) and *maximum* (multiprocessor, uses the 8288 bus controller).",
 ], table=tab("8085 vs 8086", ["Feature", "8085", "8086"], [
   ["Data bus / word", "8-bit", "16-bit"],
   ["Address lines", "16 (64 KB)", "20 (1 MB)"],
   ["Pipeline", "None", "6-byte prefetch queue"],
   ["Memory model", "Flat", "Segmented"],
   ["Flags", "5 (S, Z, AC, P, CY)", "9 (6 status + TF, IF, DF)"],
   ["Multiplexed bus", "AD₀–AD₇", "AD₀–AD₁₅ (+ A₁₆–A₁₉)"],
 ])),
 sec("Instruction set and addressing modes", [
  r"An instruction has an **opcode** (what to do) and **operands** (what to do it on); the **addressing mode** says where the operand is. 8085 modes: **Immediate** (`MVI A, 32H`: data in the instruction), **Register** (`MOV A, B`), **Direct** (`LDA 2050H`: address in the instruction), **Register indirect** (`MOV A, M`: address in HL), and **Implied/implicit** (`CMA`, `RAL`: operand is the accumulator).",
  r"The 8086 adds richer modes: **register**, **immediate**, **direct** (`MOV AX,[1234H]`), **register indirect** (`[BX]`), **based** (`[BX+disp]`), **indexed** (`[SI+disp]`), **based-indexed** (`[BX+SI]`) and based-indexed with displacement. Instruction groups: data transfer (`MOV`, `PUSH`, `POP`, `XCHG`, `IN`, `OUT`), arithmetic (`ADD`, `SUB`, `INC`, `MUL`, `DIV`), logic (`AND`, `OR`, `XOR`, `NOT`, shifts/rotates), branch (`JMP`, `Jcc`, `CALL`, `RET`, `LOOP`) and string/processor-control operations.",
 ], code={"language": "asm", "caption": "8085: add two numbers in memory and store the sum", "snippet": "        LXI  H, 2050H   ; HL points to first number\n        MOV  A, M       ; A <- [2050H]\n        INX  H          ; HL = 2051H\n        ADD  M          ; A <- A + [2051H], flags updated\n        INX  H          ; HL = 2052H\n        MOV  M, A       ; store sum at 2052H\n        HLT"}),
 sec("Instruction cycle, machine cycles and timing", [
  r"Executing an instruction takes an **instruction cycle**, divided into **machine cycles** (opcode fetch, memory read, memory write, I/O read/write, interrupt acknowledge), each made of **T-states** (one clock period). The opcode fetch always takes 4 T-states in the 8085 (6 for some instructions); memory/I/O read-write cycles take 3. Execution time is therefore",
  r"$$t_{exec} = (\text{number of T-states})\times T_{clk} = \frac{\text{T-states}}{f_{clk}} \tag{2.10}$$",
  r"For example `MVI A,data` takes 7 T-states (4 fetch + 3 read); at $3\,\text{MHz}$ that is $7/3\,\mu\text{s} = 2.33\,\mu\text{s}$. A **memory-read** machine cycle puts the address on the bus (T₁ with ALE), activates $\overline{RD}$, and the data is sampled at the end of T₃.",
 ]),
]
EX = [
 ex("8086 physical address", r"Find the physical address for $\text{DS}=3A00\text{H}$, offset $0120\text{H}$, and for $\text{CS}=\text{FFFFH}$, $\text{IP}=0000\text{H}$.",
  [r"$3A00\text{H}\times10\text{H} = 3A000\text{H}$; $+0120\text{H} = 3A120\text{H}$.", r"$\text{FFFF0H}+0000 = \text{FFFF0H}$ — the **reset vector** where the 8086 starts."],
  "Shift the segment left by one hex digit, then add."),
 ex("Instruction timing", r"An 8085 at $2\,\text{MHz}$ executes `LDA addr` (13 T-states) and `ADD B` (4 T-states). Find total time.",
  [r"$T = 0.5\,\mu\text{s}$.", r"$(13+4)\times0.5 = 8.5\,\mu\text{s}$."],
  "Count T-states, then multiply by the clock period."),
 ex("Addressing modes", r"Name the mode: (a) `MVI B,05H` (b) `LDA 3000H` (c) `MOV A,M` (d) `CMA`.",
  [r"(a) immediate; (b) direct; (c) register indirect (HL points to the data); (d) implied."],
  "Where is the operand? In the instruction, a register, memory by address, or implied."),
 ex("Memory size", r"How much memory can a processor with 20 address lines and an 8-bit-wide memory address? How many address lines for 4 MB?",
  [r"$2^{20}=1\,\text{MB}$.", r"$4\,\text{MB}=2^{22}$ → 22 lines."],
  "$n$ lines address $2^n$ locations."),
]
replace(P, "2.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using $\text{Segment}+\text{Offset}$.** The segment is multiplied by 16 first.",
  r"**Thinking the 8085 has 8 flags.** It has 5; the 8086 has 9.",
  r"**Forgetting multiplexing.** AD₀–AD₇ carry address only while ALE is high.",
 ],
 bigPicture=r"A microprocessor is a clockwork of fetch, decode and execute. The 8085 shows the machine in its simplest form — registers, a flat 64 KB address space, a multiplexed bus — and the 8086 adds the two ideas that dominate later CPUs: pipelining (fetch the next instruction while executing the current one) and segmentation (reach more memory than a register can address).",
 keyPoints=[
  r"8085: 8-bit data, 16-bit address (64 KB), AD₀–AD₇ multiplexed, 5 flags (S, Z, AC, P, CY).",
  r"8086: 16-bit, 20-bit address (1 MB), BIU+EU, 6-byte queue, 9 flags (TF, IF, DF control).",
  r"$\text{PA}=\text{Segment}\times16+\text{Offset}$.",
  r"Modes: immediate, register, direct, register-indirect, implied; $t=\text{T-states}/f_{clk}$.",
 ])

# ============================ 2.5 Microprocessor system ============================
S = [
 sec("Memory in a microprocessor system", [
  r"Memory is arranged as a hierarchy trading speed against cost and size: registers → cache (SRAM) → main memory (DRAM) → secondary storage. **ROM** (mask ROM, PROM, EPROM, EEPROM, **Flash**) is non-volatile and holds the boot program. **SRAM** (6 transistors per bit, flip-flop cell) is fast and needs no refresh, used for caches; **DRAM** (1 transistor + 1 capacitor per bit) is dense and cheap but must be **refreshed** every few milliseconds because the capacitor leaks.",
 ]),
 sec("Memory interfacing and address decoding", [
  r"A memory chip of $2^k$ locations has $k$ address pins; the remaining high-order address lines select *which chip* via a **decoder** driving the chip-select ($\overline{CS}$). **Full decoding** uses all unused address lines (each location has one unique address); **partial decoding** ignores some lines, which saves hardware but causes *foldback/mirror* addresses. Example: a $4\,\text{KB}$ ROM ($2^{12}$, $A_{11}$–$A_0$ direct) at $0000\text{H}$ uses $A_{15}$–$A_{12}$ in a decoder: $\overline{CS}$ is active when $A_{15}A_{14}A_{13}A_{12}=0000$. The next chip's range is $1000\text{H}$–$1\text{FFF}\text{H}$ and so on.",
  r"$$\text{Memory size}=2^{(\text{address lines})}\ \text{bytes},\quad\text{End address}=\text{Start}+\text{Size}-1 \tag{2.11}$$",
 ]),
 sec("I/O addressing: memory-mapped vs isolated", [
  r"**Isolated (I/O-mapped) I/O** uses a separate address space accessed by `IN` and `OUT` instructions and the control line IO/$\bar M$; 8085 has 8-bit port addresses so $256$ input and $256$ output ports. **Memory-mapped I/O** treats each port as a memory location, accessed with any memory instruction (`LDA`, `STA`, `MOV M,A`); it can use the full 16-bit address, so up to 64 K ports, but it consumes memory addresses.",
 ], table=tab("Memory-mapped vs I/O-mapped", ["Feature", "Memory-mapped", "I/O-mapped"], [
   ["Address space", "Shared with memory", "Separate"],
   ["Address width (8085)", "16-bit (64 K ports)", "8-bit (256 ports)"],
   ["Instructions", "Any memory instruction", "IN / OUT only"],
   ["Control line", "$\\overline{MEMR}/\\overline{MEMW}$", "$\\overline{IOR}/\\overline{IOW}$"],
   ["Flexibility", "High (ALU on ports)", "Limited (via accumulator)"],
 ])),
 sec("Parallel I/O: the 8255 PPI", [
  r"The **8255A** Programmable Peripheral Interface provides three 8-bit ports (A, B and C; C splits into two 4-bit halves) configured by a **control word**. Bit $D_7=1$ selects **I/O mode**; $D_7=0$ selects **Bit Set/Reset (BSR)** mode, which sets or clears a single bit of Port C. Modes: **Mode 0** simple I/O; **Mode 1** strobed I/O with handshake lines (ports A and B); **Mode 2** bidirectional strobed bus — available on **Port A only**. Control-word fields: $D_6D_5$ = Port A mode, $D_4$ = A direction (1 = input), $D_3$ = C-upper direction, $D_2$ = B mode, $D_1$ = B direction, $D_0$ = C-lower direction.",
  r"Example: configure A input, B output, C all output in mode 0: $D_7=1$, mode 00, $D_4=1$, $D_3=0$, $D_2=0$, $D_1=0$, $D_0=0$ → control word $10010000_2 = \text{90H}$.",
 ]),
 sec("Serial communication", [
  r"Serial links send one bit at a time, needing few wires. **Asynchronous** transfer (UART) frames each byte with a start bit (0), 5–8 data bits (LSB first), optional parity and 1–2 stop bits (1); no shared clock, so both ends must agree on the **baud rate**. **Synchronous** transfer sends a clock or sync pattern so frames can be continuous (higher efficiency). **RS-232** uses *negative* logic: Mark (1) = $-3$ to $-15\,\text{V}$, Space (0) = $+3$ to $+15\,\text{V}$, so a level shifter (MAX232) is needed for TTL. For the 8085, the **SOD/SID** pins and the 8251 USART provide serial I/O.",
  r"Board-level serial buses: **SPI** (4 wires — MOSI, MISO, SCLK, SS; full duplex, fast, one chip-select per slave); **I²C** (2 wires — SDA, SCL; addressed multi-master/multi-slave, open-drain with pull-ups, slower); **UART** (TX, RX asynchronous).",
 ], table=tab("Serial interfaces", ["Interface", "Wires", "Clock", "Speed", "Topology"], [
   ["UART/RS-232", "TX, RX, GND", "Asynchronous", "≤ ~115 kbps", "Point-to-point"],
   ["SPI", "MOSI, MISO, SCLK, SS", "Synchronous", "10+ Mbps", "Master + selected slave"],
   ["I²C", "SDA, SCL", "Synchronous", "0.1–3.4 Mbps", "Multi-drop, addressed"],
 ])),
 sec("Direct memory access (DMA)", [
  r"Moving large blocks through the CPU wastes cycles. A **DMA controller** (e.g. 8257/8237) lets a peripheral transfer data directly to memory. The controller sends **HOLD** to the CPU; the CPU finishes its current cycle, **tri-states** its address, data and control buses, and replies **HLDA**. The DMAC then drives the buses, performs transfers (burst, cycle-steal or transparent) and drops HOLD to return control. This frees the CPU for computation and gives the highest I/O throughput.",
 ]),
]
EX = [
 ex("Chip address range", r"A $2\,\text{KB}$ RAM is to start at $4000\text{H}$. Find its end address and the address lines used.",
  [r"$2\,\text{KB}=2^{11}$ → $A_{10}$–$A_0$ to the chip.", r"End $=4000\text{H}+07\text{FFH}=47\text{FFH}$.", r"$A_{15}$–$A_{11}$ decode $01000$ for $\overline{CS}$."],
  "Size $=2^k$ means $k$ low lines go to the chip."),
 ex("8255 control word", r"Port A mode 0 output, Port B mode 0 input, Port C upper input, lower output. Find the control word.",
  [r"$D_7=1$; $D_6D_5=00$; $D_4=0$ (A out); $D_3=1$ (C-upper in); $D_2=0$; $D_1=1$ (B in); $D_0=0$.", r"$1000\,1010_2=\text{8AH}$."],
  "Mode bits first, then directions: 1 = input."),
 ex("UART framing", r"A UART sends 8 data bits, no parity, 1 stop bit at 9600 baud. Find throughput.",
  [r"Frame $=1+8+1=10$ bits.", r"Bytes/s $=9600/10=960$ B/s (80% efficiency)."],
  "Overhead = start+stop bits."),
]
replace(P, "2.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Assuming isolated I/O has 64 K ports.** It has 256 (8-bit address).",
  r"**Thinking RS-232 is TTL-compatible.** It is bipolar and inverted; use a level shifter.",
  r"**Mode 2 on port B.** Only Port A supports it.",
 ],
 bigPicture=r"A CPU alone does nothing; the system is the CPU plus memory chips selected by address decoding, I/O devices reached either as memory or through ports, serial links for distance, and DMA for bulk transfers. Each topic answers the same question: how does the processor find, and talk to, the right device quickly?",
 keyPoints=[
  r"Memory $=2^{\text{lines}}$; chip select from high address lines via decoder.",
  r"Memory-mapped: 64 K ports, memory instructions; I/O-mapped: 256 ports, IN/OUT.",
  r"8255: $D_7=1$ I/O mode, $D_7=0$ BSR; Mode 2 only port A.",
  r"RS-232 negative logic ($-3$ to $-15$ V = 1); SPI 4 wires; I²C 2 wires.",
  r"DMA: HOLD/HLDA, CPU tri-states buses.",
 ])

# ============================ 2.6 Interrupts ============================
S = [
 sec("Polling versus interrupts", [
  r"A processor can learn that a device needs service in two ways. **Polling**: it repeatedly checks the device status — simple, but it wastes time and may respond late. **Interrupts**: the device raises a signal and the CPU, after finishing the current instruction, suspends the main program, saves the return address (PC pushed on the stack), jumps to an **Interrupt Service Routine (ISR)**, and later resumes with `RET`/`IRET`. This is how a processor serves keyboards, timers and sensors efficiently — like answering a doorbell instead of checking the door every minute.",
 ]),
 sec("Classification of interrupts", [
  r"By **source**: *hardware* (external pins) and *software* (instructions such as `RST n`, `INT n`). By **maskability**: *maskable* (can be disabled by the programmer, `EI`/`DI`) and *non-maskable* (cannot be disabled — used for power-fail and critical faults). By **vectoring**: *vectored* (the CPU jumps to a fixed address) and *non-vectored* (the device supplies the address). By **triggering**: *edge* or *level*.",
 ]),
 sec("8085 interrupts", [
  r"The 8085 has five hardware interrupts plus eight software restarts. **TRAP** is the only **non-maskable**, highest-priority interrupt, both edge- *and* level-sensitive. **RST 7.5** (rising-edge, latched), **RST 6.5** and **RST 5.5** (level-sensitive) are maskable and vectored, controlled by `SIM`/`RIM`. **INTR** is maskable, level-sensitive and *non-vectored*: it expects the device to place an instruction (usually `RST n` or `CALL`) on the data bus during the INTA cycle. All maskable interrupts need `EI` (enable interrupts) and are disabled automatically on reset.",
  r"The vector address for a **hardware** interrupt is derived by treating it as $\text{RST}\ n.5$: multiply the interrupt number by 8 and convert to hex. For a **software** instruction `RST n`, the vector is $n\times8$:",
  r"$$\text{TRAP}=4.5\times8=\text{0024H},\ \ \text{RST 5.5}=002\text{CH},\ \ \text{RST 6.5}=0034\text{H},\ \ \text{RST 7.5}=003\text{CH};\quad \text{RST }n\to n\times8 \tag{2.12}$$",
 ], table=tab("8085 interrupt summary", ["Interrupt", "Priority", "Vector", "Trigger", "Maskable"], [
   ["TRAP", "1 (highest)", "0024H", "Edge + level", "No"],
   ["RST 7.5", "2", "003CH", "Rising edge", "Yes"],
   ["RST 6.5", "3", "0034H", "Level", "Yes"],
   ["RST 5.5", "4", "002CH", "Level", "Yes"],
   ["INTR", "5 (lowest)", "Supplied by device", "Level", "Yes"],
 ])),
 sec("8086 interrupts", [
  r"The 8086 has 256 interrupt types ($0$–$255$). The **Interrupt Vector Table (IVT)** occupies the first $1\,\text{KB}$ of memory ($00000\text{H}$–$003\text{FFH}$): each entry is 4 bytes (a 16-bit IP followed by a 16-bit CS), so the entry for `INT n` is at address",
  r"$$\text{IVT address}=n\times4 \tag{2.13}$$",
  r"On an interrupt the 8086 pushes the **flags**, clears IF and TF, pushes CS and IP, loads the new CS:IP from the IVT and runs the ISR; `IRET` pops IP, CS and flags. Types 0–4 are dedicated: **0** divide error, **1** single-step (TF), **2** **NMI** (non-maskable hardware), **3** breakpoint, **4** overflow (`INTO`). Types 5–31 are reserved; 32–255 are user-defined. Hardware inputs: **NMI** (edge-triggered, non-maskable) and **INTR** (level-triggered, maskable by IF, type number supplied by an 8259A PIC). The 8259A **Programmable Interrupt Controller** adds 8 prioritised interrupt lines (cascadable to 64) and supplies the vector number during INTA.",
 ]),
 sec("ISR lifecycle", [
  r"The sequence is: (1) an interrupt request arrives; (2) the CPU finishes the current instruction; (3) it acknowledges (INTA, if INTR); (4) it saves the context (PC, and flags in 8086); (5) it jumps to the vector; (6) the ISR saves any registers it uses (`PUSH`), services the device, restores registers (`POP`), re-enables interrupts (`EI`) and returns (`RET` in the 8085, `IRET` in the 8086). **Latency** is the delay between request and the first ISR instruction; nested interrupts are possible if the ISR re-enables interrupts.",
 ], code={"language": "asm", "caption": "8085 ISR skeleton for RST 5.5 (vector 002CH)", "snippet": "        ORG  002CH\n        JMP  ISR55          ; vector slot holds only a jump\n\n        ORG  2100H\nISR55:  PUSH PSW            ; save context\n        PUSH H\n        ; ... service device ...\n        POP  H\n        POP  PSW\n        EI                  ; re-enable (disabled automatically on entry)\n        RET"}),
]
EX = [
 ex("8085 vector addresses", r"Find vector addresses for `RST 3` and for hardware `RST 6.5`.",
  [r"$3\times8=24=18\text{H}$ → `RST 3` at $0018\text{H}$.", r"$6.5\times8=52=34\text{H}$ → $0034\text{H}$."],
  "Multiply by 8 and write in hex."),
 ex("8086 IVT lookup", r"Where is the ISR pointer for `INT 21H`? If memory at $00084\text{H}$–$00087\text{H}$ holds $10,\,00,\,20,\,30$ (hex), what is the ISR address?",
  [r"$21\text{H}\times4=84\text{H}$ → address $00084\text{H}$.", r"IP $=0010\text{H}$ (low byte first), CS $=3020\text{H}$.", r"Physical $=30200\text{H}+0010\text{H}=30210\text{H}$."],
  "IVT entry = IP (2 bytes) then CS (2 bytes), little-endian."),
 ex("Priority resolution", r"RST 5.5 and RST 7.5 arrive together while interrupts are enabled. Which is served first?",
  [r"RST 7.5 has higher priority than 5.5 → served first; RST 5.5 waits unless unmasked after."],
  "Priority order TRAP > 7.5 > 6.5 > 5.5 > INTR."),
]
replace(P, "2.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Believing TRAP can be masked.** It is the only non-maskable 8085 interrupt (and both edge- and level-triggered).",
  r"**Mixing IVT order.** Each 8086 entry is IP first, then CS.",
  r"**Treating INTR as vectored.** In the 8085, INTR is non-vectored; the device supplies the opcode.",
 ],
 bigPicture=r"Interrupts let the hardware tap the CPU on the shoulder instead of the CPU repeatedly asking 'anything yet?'. The CPU saves where it was, runs a small service routine located through a vector, and returns as if nothing happened. The 8085's five fixed-priority inputs and the 8086's 256-entry table are two implementations of the same idea.",
 keyPoints=[
  r"8085 priority: TRAP > RST7.5 > 6.5 > 5.5 > INTR; vectors $0024,\,003C,\,0034,\,002C$.",
  r"`RST n` vector $=n\times8$; TRAP is non-maskable.",
  r"8086 IVT: 256 types × 4 bytes at $0000$–$03FF$; entry at $n\times4$; NMI = INT 2.",
  r"8086 interrupt pushes flags, CS, IP; `IRET` restores them.",
 ])
