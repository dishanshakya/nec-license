import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace
P = "scripts/book/ch02.json"

# ============================ 2.1 Digital logic ============================
S = [
 sec("Analog vs digital, and why binary", [
  r"An **analog** signal can take any value in a range; a **digital** signal takes only a few discrete values, usually two: HIGH and LOW. Two levels are used because a transistor is most reliable as a switch that is fully ON or fully OFF — small noise cannot flip a bit as long as it stays within a *noise margin* of the nominal level. Digital systems therefore compute exactly, store without degradation, and are built from a handful of repeating cells (gates) that are easy to mass-produce.",
 ]),
 sec("Number systems and conversions", [
  r"A positional system of **base** (radix) $r$ writes a number as $\sum d_ir^i$. Binary ($r=2$), octal ($8$), decimal ($10$) and hexadecimal ($16$) are all used. Binary is what hardware stores; octal and hex are compact shorthands because $8=2^3$ and $16=2^4$ — group bits in threes or fours from the binary point.",
  r"**Decimal → binary (integer):** divide repeatedly by 2 and read the remainders bottom-up. **Fraction:** multiply repeatedly by 2 and read the carries top-down. **Binary → decimal:** sum the weights. For example $1101.101_2 = 8+4+0+1+0.5+0+0.125 = 13.625_{10}$, and in hex $1101\,.\,1010_2 = \text{D.A}_{16}$.",
  r"**Binary arithmetic.** Addition: $0+0=0$, $0+1=1$, $1+1=10$ (carry 1). Subtraction uses borrows, but hardware instead adds the *complement* (see 2.2).",
 ], table=tab("Equivalent representations", ["Decimal", "Binary", "Octal", "Hex", "BCD"], [
   ["5", "0101", "5", "5", "0101"],
   ["10", "1010", "12", "A", "0001 0000"],
   ["15", "1111", "17", "F", "0001 0101"],
   ["25", "11001", "31", "19", "0010 0101"],
 ])),
 sec("Binary codes", [
  r"**BCD (8421)** encodes each decimal digit in four bits; $0000$–$1001$ are valid and $1010$–$1111$ are invalid. BCD addition needs a correction: if a nibble sum exceeds 9 (or carries out), add $0110$. **Excess-3** is BCD plus 3; it is *self-complementing* (the 9's complement is found by inverting every bit) which simplifies subtraction. **Gray code** changes only one bit between successive values, which prevents glitches when a shaft encoder or K-map crosses a boundary:",
  r"$$G_n = B_n,\qquad G_i = B_{i+1}\oplus B_i \tag{2.1}$$",
  r"Converting back, $B_n = G_n$ and $B_i = B_{i+1}\oplus G_i$. **ASCII** is a 7-bit character code ('A' = $65_{10}$ = $41_{16}$). **Parity** adds one bit so the total number of 1s is even (even parity) or odd, detecting any single-bit error.",
 ], table=tab("Common codes", ["Code", "Weights", "Feature"], [
   ["BCD", "8-4-2-1", "Weighted; decimal-friendly"],
   ["Excess-3", "unweighted", "Self-complementing"],
   ["Gray", "unweighted", "One bit changes per step"],
   ["2421", "2-4-2-1", "Self-complementing, weighted"],
 ])),
 sec("Logic gates and Boolean algebra", [
  r"Gates implement Boolean functions. **AND** outputs 1 only if all inputs are 1; **OR** outputs 1 if any input is 1; **NOT** inverts. **NAND** and **NOR** are the complements of AND and OR. **XOR** outputs 1 when the inputs *differ* ($A\oplus B = A\bar B+\bar AB$) and **XNOR** when they are equal. NAND and NOR are **universal gates**: any circuit can be built from either alone.",
  r"Boolean algebra lets us simplify expressions: identity ($A+0=A$, $A\cdot1=A$), null ($A+1=1$, $A\cdot0=0$), idempotent ($A+A=A$), complement ($A+\bar A=1$, $A\bar A=0$), commutative, associative and distributive laws (including the unusual $A+BC=(A+B)(A+C)$), absorption ($A+AB=A$) and consensus ($AB+\bar AC+BC=AB+\bar AC$). The two **De Morgan** theorems underpin all NAND/NOR conversions:",
  r"$$\overline{A+B} = \bar A\cdot\bar B,\qquad \overline{A\cdot B} = \bar A+\bar B \tag{2.2}$$",
  r"The **duality principle** says: swap AND↔OR and 0↔1 in a valid identity to get another valid identity.",
 ], table=tab("Truth tables (2-input)", ["A", "B", "AND", "OR", "NAND", "NOR", "XOR", "XNOR"], [
   ["0", "0", "0", "0", "1", "1", "0", "1"],
   ["0", "1", "0", "1", "1", "0", "1", "0"],
   ["1", "0", "0", "1", "1", "0", "1", "0"],
   ["1", "1", "1", "1", "0", "0", "0", "1"],
 ])),
 sec("Canonical forms and Karnaugh maps", [
  r"Every function can be written in a **canonical** form. A *minterm* $m_i$ is an AND of every variable (true or complemented) that is 1 for exactly one input row; the **sum of minterms** (SOP) lists rows where $F=1$. A *maxterm* $M_i$ is an OR that is 0 for exactly one row; the **product of maxterms** (POS) lists rows where $F=0$. Note $M_i = \overline{m_i}$, so $\sum m(\ldots)$ and $\prod M(\text{remaining})$ describe the same function. A function of $n$ variables has $2^n$ rows and $2^{2^n}$ possible functions.",
  r"**Karnaugh maps** simplify by exploiting adjacency. Place minterms on a grid where adjacent cells (including wrap-around edges) differ by exactly one variable — which is why axes use *Gray* order $00,01,11,10$. Group 1s in rectangles of size $1,2,4,8,\dots$ (powers of two), as large as possible; each group drops the variables that change inside it. Overlapping is allowed; every 1 must be covered. **Don't-cares** ($X$) may be treated as 1 or 0, whichever gives a larger group. Groupings of 0s give the POS form.",
 ], diagram="kmap"),
 sec("Logic families and electrical specifications", [
  r"A **logic family** is a technology for building gates. **TTL** (BJT-based; $5\,\text{V}$; $V_{IH}\ge2.0$, $V_{IL}\le0.8$, $V_{OH}\ge2.4$, $V_{OL}\le0.4\,\text{V}$) is fast and robust but draws static current. **CMOS** (complementary MOSFETs) has near-zero static power, wide supply range and the best noise immunity. **ECL** never saturates its transistors, so it is the **fastest** but power-hungry. Noise margins measure tolerance to disturbance:",
  r"$$NM_H = V_{OH}-V_{IH},\qquad NM_L = V_{IL}-V_{OL} \tag{2.3}$$",
  r"**Fan-out** is the number of gate inputs one output can drive; **propagation delay** is the time from input change to output change; the **speed–power product** is a figure of merit. Output stages: *totem-pole* (active pull-up/pull-down), *open-collector/open-drain* (needs an external pull-up; allows wired-AND), and *tri-state* (adds a high-impedance state so many devices share a bus).",
 ], table=tab("Logic families", ["Family", "Speed", "Power", "Noise immunity", "Note"], [
   ["TTL", "Fast", "Medium", "Medium", "5 V; 74xx"],
   ["CMOS", "Medium-fast", "Lowest (static)", "Highest", "Wide $V_{DD}$"],
   ["ECL", "Fastest", "Highest", "Low", "Non-saturating"],
 ])),
]
EX = [
 ex("Base conversion", r"Convert $215_{10}$ to binary and hex; convert $1011.011_2$ to decimal.",
  [r"$215/2$: remainders $1,1,1,0,1,0,1,1$ (bottom-up $11010111_2$).", r"Group in fours: $1101\,0111 = \text{D7}_{16}$.", r"$1011.011_2 = 8+2+1+0.25+0.125 = 11.375_{10}$."],
  "Hex digits map to 4-bit groups; check by recombining."),
 ex("Simplify with Boolean algebra", r"Simplify $F = AB + A\bar B + \bar AB$.",
  [r"$AB + A\bar B = A(B+\bar B) = A$.", r"$F = A + \bar AB$.", r"Use $A+\bar AB = A+B$ (absorption variant), so $F = A+B$."],
  "Look for $X+\\bar XY = X+Y$ — a frequent exam shortcut."),
 ex("K-map minimisation", r"Minimise $F(A,B,C,D) = \sum m(0,1,4,5,10,11,14,15)$.",
  [r"Cells $0,1,4,5$ form a quad: $A=0$, $C=0$ constant → $\bar A\bar C$.", r"Cells $10,11,14,15$ form a quad: $A=1$, $C=1$ → $AC$.", r"$F = \bar A\bar C + AC$ (an XNOR of $A$ and $C$)."],
  "Quads eliminate two variables each."),
 ex("Gray code", r"Convert binary $1011$ to Gray and back.",
  [r"$G_3 = 1$; $G_2 = 1\oplus0 = 1$; $G_1 = 0\oplus1 = 1$; $G_0 = 1\oplus1 = 0$ → $1110$.", r"Back: $B_3=1$; $B_2 = 1\oplus1 = 0$; $B_1 = 0\oplus1 = 1$; $B_0 = 1\oplus0 = 1$ → $1011$ ✓."],
  "Only adjacent bits are XORed."),
]
replace(P, "2.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Gray code isn't weighted.** You can't just add bit weights; convert to binary first.",
  r"**K-map axes must be in Gray order.** Writing $00,01,10,11$ breaks adjacency.",
  r"**Treating NAND/NOR as associative.** $(A\text{ NAND }B)\text{ NAND }C \ne A\text{ NAND }(B\text{ NAND }C)$.",
 ],
 bigPicture=r"Digital electronics rests on the idea that if you only distinguish HIGH from LOW, you can build machines that compute without error. Boolean algebra is the mathematics of those two states, gates are its hardware, and Karnaugh maps are the pencil-and-paper tool for turning a truth table into the fewest gates. The choice of logic family (TTL, CMOS, ECL) then decides how fast, how hot and how noise-tolerant the result will be.",
 keyPoints=[
  r"Binary↔octal↔hex by grouping 3 or 4 bits; BCD invalid codes $1010$–$1111$; Excess-3 self-complementing.",
  r"Gray: $G_i = B_{i+1}\oplus B_i$; NAND/NOR are universal; XOR = 4 NANDs.",
  r"De Morgan: $\overline{A+B}=\bar A\bar B$, $\overline{AB}=\bar A+\bar B$.",
  r"K-map: group powers of 2, Gray-order axes, don't-cares optional.",
  r"CMOS lowest power & best noise immunity; ECL fastest; TTL $V_{IH}=2$, $V_{IL}=0.8$.",
 ])

# ============================ 2.2 Combinational ============================
S = [
 sec("Combinational vs sequential circuits", [
  r"In a **combinational** circuit the output depends *only* on the present inputs — there is no memory. In a **sequential** circuit (next section) the output also depends on past inputs, stored in flip-flops. Design of a combinational circuit follows a fixed recipe: write the truth table, derive the simplified Boolean expression (K-map), draw gates. The blocks below are the standard building blocks.",
 ]),
 sec("Adders", [
  r"A **half adder** adds two bits: sum $S = A\oplus B$, carry $C = AB$. It cannot accept a carry-in, so it is only suitable for the least significant bit. A **full adder** adds $A$, $B$ and $C_{in}$:",
  r"$$S = A\oplus B\oplus C_{in},\qquad C_{out} = AB + C_{in}(A\oplus B) \tag{2.4}$$",
  r"It can be built from two half adders and an OR gate (the first half adder forms $A\oplus B$ and $AB$; the second adds $C_{in}$; the two carries are ORed). Cascading $n$ full adders gives a **ripple-carry adder**, where each stage waits for the carry of the previous one: delay grows as $n\,t_{pd}$ — slow for wide words.",
  r"**Carry look-ahead (CLA)** computes all carries in parallel using two signals per bit: *generate* $G_i = A_iB_i$ (this bit makes a carry regardless) and *propagate* $P_i = A_i\oplus B_i$ (this bit passes an incoming carry on). Then",
  r"$$C_{i+1} = G_i + P_iC_i,\quad C_1 = G_0+P_0C_0,\quad C_2 = G_1+P_1G_0+P_1P_0C_0 \tag{2.5}$$",
  r"All carries are two-gate-level functions of the inputs, so delay is nearly independent of $n$ — at the cost of more hardware.",
 ], diagram="2.2"),
 sec("Signed numbers and subtraction", [
  r"Computers store negative numbers in **two's complement**: invert all bits and add 1. For an $n$-bit word the range is",
  r"$$-2^{n-1}\ \text{to}\ +2^{n-1}-1 \qquad(\text{8-bit: } -128\text{ to }+127) \tag{2.6}$$",
  r"Compare the formats: *sign-magnitude* has two zeros and needs separate logic; *1's complement* also has two zeros; *2's complement* has a single zero and lets one adder handle both addition and subtraction — to compute $A - B$, add $A + \bar B + 1$ (XOR gates controlled by a SUB line invert $B$ and feed the +1 into $C_{in}$).",
  r"**Overflow** occurs when the true result does not fit. For *unsigned* numbers it equals the carry out of the MSB. For *signed* numbers adding two numbers of the same sign and getting the opposite sign signals overflow, detected as",
  r"$$V = C_{in(MSB)}\oplus C_{out(MSB)} \tag{2.7}$$",
 ], table=tab("4-bit signed representations", ["Value", "Sign-magnitude", "1's complement", "2's complement"], [
   ["+5", "0101", "0101", "0101"],
   ["−5", "1101", "1010", "1011"],
   ["0", "0000 / 1000", "0000 / 1111", "0000"],
   ["Range", "−7 to +7", "−7 to +7", "−8 to +7"],
 ])),
 sec("Multiplexers and demultiplexers", [
  r"A **multiplexer (MUX)** is a data selector: $2^n$ inputs, $n$ select lines, one output. The select code decides which input reaches the output (a 4:1 MUX has $Y = \bar S_1\bar S_0I_0 + \bar S_1S_0I_1 + S_1\bar S_0I_2 + S_1S_0I_3$). A **demultiplexer (DEMUX)** does the reverse: one input is routed to one of $2^n$ outputs. A MUX is also a *universal logic block*: a $2^n:1$ MUX can implement **any function of $n+1$ variables** — use $n$ variables as selects and connect the data inputs to $0$, $1$, the last variable, or its complement.",
 ], diagram="mux"),
 sec("Decoders and encoders", [
  r"A **decoder** converts an $n$-bit code into one of $2^n$ lines (exactly one output active): each output is a minterm of the inputs, so any function is realised by ORing the right outputs. Typical chips: 2-to-4, 3-to-8 (74138, active-low outputs with enables), BCD-to-7-segment. An **encoder** does the opposite; a plain encoder fails if two inputs are active simultaneously, so a **priority encoder** outputs the code of the highest-priority active input (and a valid flag) — used in interrupt controllers. A **comparator** produces $A>B$, $A=B$, $A<B$; a **parity generator/checker** is a tree of XOR gates.",
 ], table=tab("Combinational building blocks", ["Block", "Inputs", "Outputs", "Use"], [
   ["Half adder", "2", "2 (S, C)", "LSB addition"],
   ["Full adder", "3", "2", "Multi-bit addition"],
   ["MUX $2^n$:1", "$2^n$ + $n$ select", "1", "Data selection, logic"],
   ["Decoder $n$:$2^n$", "$n$", "$2^n$", "Address decoding"],
   ["Priority encoder", "$2^n$", "$n$ + valid", "Interrupt priority"],
 ])),
]
EX = [
 ex("Ripple vs look-ahead delay", r"A 16-bit ripple adder has $t_{pd}=10\,\text{ns}$ per full adder carry. Estimate delay and compare with CLA of delay $4t_{pd}$.",
  [r"Ripple: $16\times10 = 160\,\text{ns}$.", r"CLA: $\approx4\times10 = 40\,\text{ns}$ (4× faster)."],
  "CLA trades area for speed."),
 ex("Two's complement subtraction", r"Compute $13 - 6$ in 8-bit two's complement.",
  [r"$6 = 00000110$; invert: $11111001$; +1: $11111010$ ($-6$).", r"$13 = 00001101$; add: $00001101 + 11111010 = 1\,00000111$.", r"Discard the carry out: $00000111 = 7$ ✓. No overflow (signs differ)."],
  "Carry-out is ignored in 2's complement subtraction."),
 ex("Signed overflow", r"Add $+100$ and $+50$ in 8-bit signed arithmetic.",
  [r"$01100100 + 00110010 = 10010110$.", r"Result MSB $=1$ but both inputs positive → overflow ($150 > 127$).", r"$C_{in(MSB)} = 1$, $C_{out(MSB)} = 0$, so $V = 1$ ✓."],
  "Same-sign inputs, different-sign output = overflow."),
 ex("MUX as a logic gate", r"Implement $F(A,B,C) = \sum m(1,2,6,7)$ with a $4:1$ MUX.",
  [r"Use $A,B$ as selects; list data input for each $AB$ combination as a function of $C$.", r"$AB=00$: $m1$ ($C=1$) → $I_0 = C$; $AB=01$: $m2$ ($C=0$) → $I_1=\bar C$; $AB=10$: none → $I_2 = 0$; $AB=11$: $m6, m7$ → $I_3 = 1$."],
  "A $4:1$ MUX covers any 3-variable function."),
]
replace(P, "2.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Discarding the carry in unsigned overflow.** For unsigned numbers, carry out *is* the overflow; for signed it is not.",
  r"**Thinking CLA removes all delay.** It reduces dependence on $n$ but wide adders use blocks of 4 bits.",
  r"**Mixing minterm and maxterm indices.** $F=\sum m(\ldots) = \prod M(\text{complementary set})$.",
 ],
 bigPicture=r"Combinational circuits are the 'arithmetic and routing' of a digital system: adders compute, multiplexers choose, decoders select an address, encoders compress. The conceptual leap is that subtraction, comparison and even arbitrary logic can all reuse the same few blocks — two's complement lets an adder subtract, and a multiplexer can pretend to be any truth table.",
 keyPoints=[
  r"Full adder $S=A\oplus B\oplus C_{in}$ = 2 half adders + OR; ripple delay $n\,t_{pd}$; CLA uses $G=AB$, $P=A\oplus B$.",
  r"2's complement: invert + 1; range $-2^{n-1}$ to $2^{n-1}-1$; subtract = add 2's complement.",
  r"Signed overflow $V=C_{in}\oplus C_{out}$ at the MSB; unsigned overflow = carry out.",
  r"$2^n$:1 MUX realises any $(n+1)$-variable function; decoder outputs are minterms.",
 ])

# ============================ 2.3 Sequential ============================
S = [
 sec("Memory in logic: latches and flip-flops", [
  r"A combinational circuit forgets; a **bistable** element remembers. Cross-coupling two NOR (or NAND) gates gives the **SR latch**: it has two stable states, set ($Q=1$) and reset ($Q=0$). A latch is *level-sensitive* — it follows its inputs the whole time the enable is high. A **flip-flop** is *edge-triggered*: it samples its inputs only at the clock's rising (or falling) edge, so outputs change at well-defined moments, which makes large synchronous systems predictable. Timing parameters: *setup time* (data stable before the edge), *hold time* (data stable after it) and *propagation delay* (clock to $Q$).",
 ], diagram="2.3"),
 sec("The four flip-flops", [
  r"**SR**: $S=1$ sets, $R=1$ resets, $S=R=0$ holds, $S=R=1$ is **forbidden**. **JK**: like SR but $J=K=1$ **toggles**: $Q^+ = J\bar Q + \bar KQ$. **D** (data/delay): $Q^+ = D$ — copies the input at the clock edge; the basic register cell. **T** (toggle): $Q^+ = T\oplus Q$; toggles when $T=1$ — the counter cell. Conversions: a JK becomes a T by tying $J=K=T$, and a D by $J=D$, $K=\bar D$.",
 ], table=tab("Flip-flop characteristic tables", ["Type", "Inputs", "Next state $Q^+$", "Special case"], [
   ["SR", "S, R", "$S+\\bar RQ$ (with $SR=0$)", "$S=R=1$ invalid"],
   ["JK", "J, K", "$J\\bar Q+\\bar KQ$", "$J=K=1$ toggles"],
   ["D", "D", "$D$", "Delay / register"],
   ["T", "T", "$T\\oplus Q$", "Counter cell"],
 ])),
 sec("Race-around and master-slave", [
  r"With a level-triggered JK and $J=K=1$, the output toggles repeatedly while the clock is high if the pulse is longer than the propagation delay — the **race-around condition** — and the output is unpredictable. Cures: **edge triggering**, or a **master–slave** pair of latches where the master captures during clock-high and the slave updates only on clock-low (so input and output are never transparent together).",
 ]),
 sec("Registers and shift registers", [
  r"A **register** is a group of D flip-flops sharing a clock; an $n$-bit register stores an $n$-bit word. A **shift register** connects the output of each stage to the input of the next, so each clock moves the stored bits one place. Four types by data entry/exit: SISO, SIPO (serial → parallel conversion), PISO (parallel → serial, used for transmitters), PIPO. Shifting left multiplies a binary number by 2, shifting right divides by 2.",
  r"**Ring counter**: the last output is fed back to the first input; a single 1 circulates, so $n$ flip-flops give MOD-$n$. **Johnson (twisted-ring) counter**: the *inverted* last output is fed back, giving MOD-$2n$ with only $n$ flip-flops, and each state differs from the next in one bit.",
 ]),
 sec("Counters", [
  r"A **counter** is a register that steps through a sequence on each clock pulse. A **MOD-$N$** counter has $N$ states and needs $n$ flip-flops with $2^{n-1}<N\le2^n$. Its output frequency is",
  r"$$f_{out} = \frac{f_{clk}}{N} \tag{2.8}$$",
  r"**Asynchronous (ripple) counters** clock each stage from the previous stage's output, so the delays accumulate: the maximum clock frequency is limited to $f_{max}\approx1/(n\,t_{pd})$ and transient wrong states (glitches) appear. **Synchronous counters** clock all flip-flops together and use combinational logic for each stage's $J,K$ inputs, so $f_{max}\approx1/(t_{pd}+t_{gate})$ independent of $n$ — faster and glitch-free but needing more gates. To obtain a **MOD-$N$** count from a binary counter that naturally counts to $2^n$, detect state $N$ and use it to clear the counter (an asynchronous reset); a decade (MOD-10) counter needs four flip-flops.",
 ], table=tab("Asynchronous vs synchronous counters", ["Property", "Asynchronous (ripple)", "Synchronous"], [
   ["Clocking", "Cascaded", "Common clock"],
   ["Speed", "Slow ($n\\,t_{pd}$)", "Fast (independent of $n$)"],
   ["Hardware", "Minimal", "Extra gates"],
   ["Glitches", "Yes", "No"],
 ])),
 sec("Finite state machines: Moore and Mealy", [
  r"A synchronous sequential circuit is a **finite state machine (FSM)**: flip-flops hold the state, combinational logic computes the next state from state and input. In a **Moore** machine the output depends only on the *state*; in a **Mealy** machine it depends on the state *and* the current input. Mealy machines typically need fewer states and react one cycle sooner (outputs are on transitions), but outputs can glitch with the inputs; Moore outputs are clean because they change only with the clock.",
  r"**Design procedure.** (1) State diagram; (2) state table; (3) state reduction; (4) state assignment (binary or one-hot); (5) choose flip-flops and derive next-state/output equations from excitation tables; (6) draw the circuit. For $N$ states you need $\lceil\log_2N\rceil$ flip-flops (binary encoding).",
 ]),
]
EX = [
 ex("Counter design size", r"How many flip-flops make a MOD-12 counter, and what is the output frequency from a $6\,\text{kHz}$ clock?",
  [r"$2^3=8<12\le2^4=16$ → 4 flip-flops.", r"$f_{out}=6000/12 = 500\,\text{Hz}$."],
  "Unused states (12–15) are cleared by a reset gate."),
 ex("JK flip-flop trace", r"A JK flip-flop starts with $Q=0$. Inputs at successive clock edges: $(J,K)=(1,0),(0,0),(1,1),(0,1)$. Find $Q$.",
  [r"$(1,0)$: set → $Q=1$.", r"$(0,0)$: hold → $Q=1$.", r"$(1,1)$: toggle → $Q=0$.", r"$(0,1)$: reset → $Q=0$."],
  "Memorise: 00 hold, 01 reset, 10 set, 11 toggle."),
 ex("Ripple counter speed", r"A 4-bit ripple counter uses flip-flops with $t_{pd}=20\,\text{ns}$. Find the maximum clock frequency; compare with a synchronous counter with $t_{pd}=20\,\text{ns}$, one AND gate delay $10\,\text{ns}$.",
  [r"Ripple: $f_{max} = 1/(4\times20\,\text{ns}) = 12.5\,\text{MHz}$.", r"Synchronous: $f_{max} = 1/(20+10\,\text{ns}) = 33.3\,\text{MHz}$."],
  "Synchronous design scales to wide counters."),
 ex("Ring vs Johnson", r"For 4 flip-flops, give the sequence lengths and the Johnson counter states starting from $0000$.",
  [r"Ring: MOD-4. Johnson: MOD-8.", r"Johnson: $0000\to1000\to1100\to1110\to1111\to0111\to0011\to0001\to0000$."],
  "Johnson doubles the count with the same hardware."),
]
replace(P, "2.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using SR with $S=R=1$.** It is forbidden (undefined); JK was invented to remove it.",
  r"**Confusing latch and flip-flop.** Latches are level-sensitive; flip-flops are edge-triggered.",
  r"**Mixing up ring and Johnson modulus.** Ring $=n$, Johnson $=2n$.",
 ],
 bigPicture=r"Adding memory to logic turns a calculator into a computer. A flip-flop remembers one bit between clock ticks; strings of them form registers, shift registers and counters, and wired together with combinational logic they become state machines — the model for every controller, protocol and CPU control unit.",
 keyPoints=[
  r"SR forbidden at $S=R=1$; JK toggles at $1,1$; D copies; T toggles; $Q^+_{JK}=J\bar Q+\bar KQ$.",
  r"Race-around cured by edge-triggering or master–slave.",
  r"MOD-$N$ needs $n$ flip-flops with $2^{n-1}<N\le2^n$; $f_{out}=f_{clk}/N$.",
  r"Ring MOD-$n$, Johnson MOD-$2n$; ripple $f_{max}=1/(n\,t_{pd})$.",
  r"Moore output depends on state only; Mealy on state and input.",
 ])
