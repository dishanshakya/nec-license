import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch08.json"


# ============================ 8.1 Finite automata ============================
S = [
 sec("Deterministic vs Non-deterministic Finite Automata (DFA & NFA)", [
  r"A **Finite Automaton (FA)** is the simplest mathematical model of computation — a machine with fixed, finite memory (no stack, no external tape). Formally, a **DFA** is a 5-tuple $M = (Q, \Sigma, \delta, q_0, F)$ where $Q$ is a finite set of states, $\Sigma$ is the input alphabet, $q_0 \in Q$ is the start state, $F \subseteq Q$ are accepting states, and $\delta: Q \times \Sigma \to Q$ maps each `(state, symbol)` pair to **exactly one** next state.",
  r"An **NFA** relaxes $\delta$ to $Q \times (\Sigma \cup \{\varepsilon\}) \to 2^Q$, allowing multiple simultaneous branches, dead ends, or $\varepsilon$-moves without consuming input. Surprisingly, **NFAs and DFAs have identical computational power** — both recognize the exact class of **Regular Languages**! Via **Subset Construction**, any $n$-state NFA converts into an equivalent DFA with at most:",
  r"$$|Q_{\text{DFA}}| \le 2^{|Q_{\text{NFA}}|} \tag{8.1}$$",
  r"Every DFA has a **unique minimal DFA** (Myhill–Nerode theorem), found by partitioning states into equivalence classes.",
 ]),

 sec("Mealy vs Moore machines and regular expressions", [
  r"While DFAs only answer Yes/No, finite-state **transducers** emit an output string as they read input. A **Moore machine** associates its output strictly with the **current state** ($\lambda: Q \to \Delta$), so an input of length $n$ produces **$n + 1$ outputs** (one extra for the start state). A **Mealy machine** associates output with the **transition** (current state + input symbol, $\lambda: Q \times \Sigma \to \Delta$), producing **$n$ outputs** and generally requiring fewer states. Both are equivalent in power (ignoring the initial output).",
  r"**Kleene's Theorem** proves that **Regular Expressions** (built from $\emptyset, \varepsilon, a$, union `+`, concatenation, and Kleene star `*`), DFAs, NFAs, and Right/Left-Linear Regular Grammars all describe the exact same **Regular Languages**.",
 ], table=tab("Moore vs Mealy Finite State Machines", ["Property", "Moore Machine", "Mealy Machine"], [
   ["Output depends on", "Present state only", "Present state **and** input"],
   ["Output length for $n$-bit input", "**$n + 1$** (more outputs)", "$n$"],
   ["Response to input change", "Delayed by 1 clock cycle", "Immediate (same cycle)"],
   ["State count", "Usually more states", "Usually fewer states"],
 ])),

 sec("Closure properties and the Pumping Lemma for Regular Languages", [
  r"Regular languages are remarkably well-behaved: they are **closed under** union, intersection, complement, concatenation, Kleene star, reversal, and set difference. Because a finite automaton has only $p$ states, any accepted string of length $\ge p$ must revisit some state by the Pigeonhole Principle — forming a loop that can be repeated $0, 1, 2, \dots$ times. This gives the **Pumping Lemma**: for any regular language $L$, there exists $p \ge 1$ such that any $w \in L$ with $|w| \ge p$ splits as $w = xyz$ with:",
  r"$$|xy| \le p, \qquad |y| \ge 1, \qquad xy^i z \in L \quad \forall\, i \ge 0 \tag{8.2}$$",
  r"Crucially, the Pumping Lemma is used **only by contradiction to prove a language is NOT regular** (such as $L = \{a^n b^n \mid n \ge 0\}$, because finite memory cannot count arbitrary $n$); satisfying the lemma never proves regularity.",
 ]),
]

EX = [
 ex("Minimum DFA states for strings ending in a pattern",
    r"How many states does the minimal DFA over $\Sigma = \{0, 1\}$ need to accept all binary strings ending in `101`?",
    [r"Track the longest suffix matched so far: $q_0$ (nothing), $q_1$ (matched `1`), $q_2$ (matched `10`), $q_3$ (matched `101`, accepting).",
     r"Total states $= k + 1 = 3 + 1 = 4$ states."],
    "For 'strings ending in a fixed $k$-symbol pattern', the minimal DFA almost always has $k + 1$ states."),
 ex("Proving $L = \\{0^n 1^n\\}$ is not regular",
    r"Use the Pumping Lemma to show $L = \{0^n 1^n \mid n \ge 0\}$ is not regular.",
    [r"Assume $L$ is regular with pumping length $p$, and pick $w = 0^p 1^p \in L$.",
     r"Since $|xy| \le p$, the substring $y$ lies entirely within the leading $0$s ($y = 0^k, k \ge 1$).",
     r"Pump up ($i = 2$): $xy^2 z = 0^{p+k} 1^p \notin L$ — contradiction! Thus $L$ is not regular."],
    "Always pick $w$ so the first $p$ characters force $y$ into one single block that breaks balance when pumped."),
 ex("Moore vs Mealy output length",
    r"An 8-bit serial input is fed into a Moore machine and a Mealy machine. How many output bits does each emit?",
    [r"Moore emits an output on the initial state plus each of the 8 transitions → **$9$ output bits**.",
     r"Mealy emits one output per input transition → **$8$ output bits**."],
    "Memory hook: **Moore** has **MORE** outputs ($n + 1$)."),
]

replace(P, "8.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using the Pumping Lemma to 'prove' a language IS regular.** It is a one-way necessary condition — only proves *non-regularity*.",
  r"**Thinking NFAs recognize more languages than DFAs.** Every NFA converts to a DFA (at most $2^n$ states).",
  r"**Swapping Moore ($n+1$ outputs, state-only) and Mealy ($n$ outputs, state + input).**",
 ],
 bigPicture=r"Finite automata capture everything computable with constant memory — powering lexical analyzers (regexes), network protocol state machines, and hardware controllers — while the Pumping Lemma draws the exact boundary where finite memory runs out.",
 keyPoints=[
  r"DFA = $(Q, \Sigma, \delta, q_0, F)$; NFA $\equiv$ DFA in power ($|Q_{\text{DFA}}| \le 2^{|Q_{\text{NFA}}|}$).",
  r"Moore outputs depend on state ($n+1$ outputs); Mealy outputs depend on state + input ($n$ outputs).",
  r"Regular languages are closed under union, intersection, complement, concatenation, and star.",
  r"Pumping Lemma ($|xy| \le p, |y| \ge 1, xy^i z \in L$) only proves a language is NOT regular.",
 ])

# ============================ 8.2 Context free language ============================
S = [
 sec("Context-Free Grammars (CFG), parse trees and Chomsky Normal Form", [
  r"Finite automata cannot match nested parentheses or check $a^n b^n$ because they cannot count unboundedly. **Context-Free Grammars (CFGs)** $G = (V, T, P, S)$ solve this with recursive productions $A \to \alpha$ (where $A \in V$ is a single non-terminal) — the exact foundation of programming-language parsers.",
  r"A grammar is **ambiguous** if some string has two distinct **parse trees** (or two leftmost derivations) — resolved in compilers by encoding operator precedence and associativity into grammar levels. To simplify parsing algorithms (like CYK), every CFG (without $\varepsilon$) can be converted to **Chomsky Normal Form (CNF)** where every production has only two shapes:",
  r"$$A \to BC \quad \text{or} \quad A \to a \qquad (B, C \in V,\; a \in T) \tag{8.3}$$",
  r"In CNF, every parse tree is a full binary tree, so deriving any string of length $n \ge 1$ takes **exactly $2n - 1$ derivation steps** ($n - 1$ binary expansions + $n$ terminal steps). **Greibach Normal Form (GNF)** has productions $A \to a\alpha$ (leading terminal followed by variables).",
 ]),

 sec("Pushdown Automata (PDA) and DPDA vs NPDA", [
  r"Adding a single **unbounded LIFO stack** to a finite automaton creates a **Pushdown Automaton**: $\text{PDA} = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ (acceptance by final state or empty stack are equivalent). With a stack, the machine pushes each `a` and pops on each `b`, easily recognizing $a^n b^n$ and balanced brackets.",
  r"Crucial exam distinction: unlike finite automata (where $\text{DFA} = \text{NFA}$), **Non-deterministic PDAs are strictly more powerful than Deterministic PDAs** ($\text{DPDA} \subsetneq \text{NPDA}$). For example, even-length palindromes $\{ww^R\}$ require guessing the midpoint non-deterministically, so only an **NPDA** recognizes all Context-Free Languages.",
 ]),

 sec("Chomsky Hierarchy and CFL closure properties", [
  r"Noam Chomsky classified formal languages into four nested tiers by grammar restriction and machine power:",
  r"$$\text{Type 3 (Regular)} \subset \text{Type 2 (CFL)} \subset \text{Type 1 (CSL)} \subset \text{Type 0 (RE)} \tag{8.4}$$",
  r"Unlike Regular languages, **CFLs are closed under** union, concatenation, and Kleene star, **but are NOT closed under intersection or complement**! (Proof: $L_1 = \{a^n b^n c^m\}$ and $L_2 = \{a^m b^n c^n\}$ are both CFLs, yet $L_1 \cap L_2 = \{a^n b^n c^n\}$ is NOT context-free, as one stack cannot compare three counts simultaneously.) However, the intersection of a CFL with a *Regular* language is always a CFL.",
 ], diagram="chomsky", table=tab("Closure properties: Regular vs CFL", ["Operation", "Regular (Type 3)", "CFL (Type 2)"], [
   ["Union, Concatenation, Star", "Closed", "Closed"],
   ["Intersection", "Closed", "**NOT closed**"],
   ["Complement", "Closed", "**NOT closed**"],
   ["Intersection with Regular", "Closed", "Closed"],
 ])),
]

EX = [
 ex("CNF derivation step count",
    r"A CFG is in Chomsky Normal Form. How many derivation steps are required to generate a string of length $n = 6$?",
    [r"In CNF, $n - 1$ rules of the form $A \to BC$ expand $1$ variable into $n$ variables, and $n$ rules $A \to a$ convert each variable into a terminal.",
     r"Total steps $= 2n - 1 = 2(6) - 1 = 11$ steps."],
    r"CNF derivation length for string length $n \ge 1$ is ALWAYS $2n - 1$."),
 ex("Why $a^n b^n c^n$ is not context-free",
    r"Explain intuitively why a PDA accepts $\{a^n b^n\}$ but cannot accept $\{a^n b^n c^n\}$.",
    [r"For $a^n b^n$, the PDA pushes $n$ symbols while reading `a`s and pops them while reading `b`s.",
     r"Once the `b`s are matched, the stack is **empty** — the count $n$ has been destroyed, leaving no memory to verify $n$ copies of `c` (a second stack, which equals a Turing Machine, is required)."],
    "One stack = 2 matching counts ($a^n b^n$); two stacks = Turing Machine ($a^n b^n c^n$)."),
 ex("Ambiguous grammar check",
    r"Show that $E \to E + E \mid E * E \mid \text{id}$ is ambiguous on `id + id * id`.",
    [r"Parse tree 1 groups `(id + id) * id` (expanding `+` at root).",
     r"Parse tree 2 groups `id + (id * id)` (expanding `*` at root).",
     r"Two distinct parse trees for one string $\implies$ the grammar is **ambiguous**."],
    "Fix ambiguity by layering `E -> E + T | T`, `T -> T * F | F` to enforce `*` higher precedence than `+`."),
]

replace(P, "8.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Claiming CFLs are closed under intersection and complement.** Regular languages are; CFLs are NOT.",
  r"**Assuming DPDA = NPDA.** Unlike DFA = NFA, deterministic PDAs recognize only a strict subset of CFLs.",
  r"**Forgetting the CNF step count formula $2n - 1$.**",
 ],
 bigPicture=r"Context-free grammars and pushdown automata add a stack to finite state machines — unlocking nested syntax, programming-language parsers, and the middle tier of the Chomsky Hierarchy.",
 keyPoints=[
  r"CFG $= (V, T, P, S)$; CNF rules: $A \to BC$ or $A \to a$ (deriving length $n$ takes $2n-1$ steps).",
  r"PDA adds a stack; $\text{DPDA} \subsetneq \text{NPDA}$ (only NPDA captures all CFLs).",
  r"Chomsky Hierarchy: Type 3 (FA) $\subset$ Type 2 (PDA) $\subset$ Type 1 (LBA) $\subset$ Type 0 (TM).",
  r"CFLs are closed under union/concat/star, NOT closed under intersection or complement.",
 ])

# ============================ 8.3 Turing machine ============================
S = [
 sec("The Turing Machine model and Church–Turing Thesis", [
  r"Alan Turing defined the ultimate general-purpose computing machine in 1936: a finite-state controller with a read/write head moving Left (`L`) or Right (`R`) along an **infinite tape** (7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{acc}}, q_{\text{rej}})$ with $\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$). Any variant — multi-tape TM, two-way infinite tape, non-deterministic TM, or a 2-stack PDA — computes the **exact same class of languages** (variants only speed up runtime, never expand computability).",
  r"The **Church–Turing Thesis** states that *any* intuitive algorithm computable by any physical computer (Python, C++, ARM CPU, lambda calculus) can be simulated by a Turing Machine. A **Universal Turing Machine (UTM)** takes the encoding $\langle M, w \rangle$ of any TM and its input and simulates it — the theoretical blueprint of the stored-program computer.",
 ]),

 sec("Decidability, Recursively Enumerable languages and the Halting Problem", [
  r"A Turing Machine on input $w$ has three possible outcomes: **accept**, **reject**, or **loop forever**. A language $L$ is **Decidable (Recursive)** if a TM halts on *every* input (always answering Yes or No). $L$ is **Recursively Enumerable (RE / Turing-Recognizable / Semi-decidable)** if a TM halts and accepts every $w \in L$, but may loop forever when $w \notin L$. A landmark theorem links them:",
  r"$$L \text{ is Decidable} \iff L \text{ is RE} \;\land\; \bar{L} \text{ is RE} \tag{8.5}$$",
  r"**The Halting Problem ($H_{\text{TM}}$):** 'Given program $M$ and input $w$, does $M$ eventually halt on $w$?' Turing proved via diagonalization that $H_{\text{TM}}$ is **Undecidable** (it is RE — just simulate $M$ on $w$ and accept if it halts — so its complement $\overline{H_{\text{TM}}}$ is **not even RE**!). By **Rice's Theorem**, *every* non-trivial semantic property of a program's language (emptiness, equivalence, regularity) is undecidable.",
 ]),

 sec("Time complexity classes: P, NP, NP-Hard and NP-Complete", [
  r"Among decidable problems, **complexity theory** separates tractable from intractable ones by polynomial time $O(n^k)$:",
  r"**P:** problems *solvable* in deterministic polynomial time (sorting, shortest path, MST, linear programming). **NP (Non-deterministic Polynomial time — NOT 'Non-Polynomial'!):** decision problems whose 'Yes' answer can be *verified* in polynomial time given a certificate (or solved in poly-time by a non-deterministic TM). Clearly $\text{P} \subseteq \text{NP}$ (whether $\text{P} = \text{NP}$ is computer science's $1\text{ million}$ open problem). A problem is **NP-Hard** if every problem in NP reduces to it in polynomial time; it is **NP-Complete** if it is both in **NP and NP-Hard** (the hardest problems in NP: **SAT** — first proven by Cook–Levin theorem, 3-SAT, Clique, Vertex Cover, Hamiltonian Cycle, Travelling Salesman decision).",
 ], table=tab("Complexity & Decidability summary", ["Class", "Meaning", "Classic examples"], [
   ["**P**", "Solvable in deterministic poly-time", "Sorting, Dijkstra, Prim/Kruskal, BFS/DFS"],
   ["**NP**", "Verifiable in deterministic poly-time", "All of P, plus SAT, TSP, Factoring"],
   ["**NP-Complete**", r"$\text{NP} \cap \text{NP-Hard}$ (hardest in NP)", "SAT, 3-SAT, Clique, Vertex Cover, Subset Sum"],
   ["**Undecidable**", "No algorithm halts on all inputs", "Halting Problem, Post Correspondence Problem (PCP)"],
 ])),
]

EX = [
 ex("Applying the Decidable = RE ∩ co-RE theorem",
    r"We know the Halting Problem $H_{\text{TM}}$ is RE but undecidable. What can you conclude about its complement $\overline{H_{\text{TM}}}$?",
    [r"Suppose $\overline{H_{\text{TM}}}$ were RE.",
     r"Then both $H_{\text{TM}}$ and $\overline{H_{\text{TM}}}$ would be RE, which by Equation (8.5) forces $H_{\text{TM}}$ to be **Decidable** — contradiction!",
     r"Therefore $\overline{H_{\text{TM}}}$ is **NOT Recursively Enumerable**."],
    "An undecidable RE language NEVER has an RE complement."),
 ex("NP-Hard vs NP-Complete distinction",
    r"Can an undecidable problem (like the Halting Problem) be NP-Hard? Can it be NP-Complete?",
    [r"Every NP problem reduces to $H_{\text{TM}}$, so $H_{\text{TM}}$ IS **NP-Hard**.",
     r"However, $H_{\text{TM}}$ is not even decidable, let alone in NP, so it is **NOT NP-Complete** ($\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$)."],
    "NP-Hard problems don't even have to be in NP (or decidable); NP-Complete MUST be inside NP."),
 ex("What if one NP-Complete problem is solved in polynomial time?",
    r"Suppose someone discovers an $O(n^3)$ deterministic algorithm for 3-SAT. What is the immediate consequence?",
    [r"Since 3-SAT is NP-Complete, every problem in NP reduces to 3-SAT in polynomial time.",
     r"Composing the poly-time reduction with the $O(n^3)$ solver solves EVERY NP problem in polynomial time $\implies$ **$\text{P} = \text{NP}$**."],
    "All NP-Complete problems stand or fall together."),
]

replace(P, "8.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Expanding NP as 'Not Polynomial'.** NP stands for **Non-deterministic Polynomial** time, and $\text{P} \subseteq \text{NP}$.",
  r"**Thinking a multi-tape or non-deterministic TM can solve the Halting Problem.** All TM variants recognize the exact same class of languages.",
  r"**Confusing Decidable (always halts) with Recursively Enumerable (halts on Yes, may loop on No).**",
 ],
 bigPicture=r"Turing Machines define the absolute boundary of what computers can ever compute — proving that problems like the Halting Problem are mathematically impossible, while P vs NP draws the boundary of what is efficiently solvable.",
 keyPoints=[
  r"TM 7-tuple; multi-tape and non-deterministic TMs have identical power to single-tape deterministic TM.",
  r"$L$ is Decidable $\iff$ both $L$ and $\bar{L}$ are RE; Halting Problem is RE but undecidable ($\overline{H_{\text{TM}}}$ is not RE).",
  r"$\text{P} \subseteq \text{NP}$; $\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$; SAT was the first NP-Complete problem (Cook–Levin).",
 ])
