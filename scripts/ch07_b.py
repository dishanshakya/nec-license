import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch07.json"


# ============================ 7.4 Transaction processing, concurrency control and crash recovery ============================
S = [
 sec("ACID properties, transaction states and conflict serializability", [
  r"A **transaction** is a logical unit of database work (such as transferring Rs. 5,000 from Account A to Account B) that must satisfy the four **ACID** properties: **Atomicity** (all-or-nothing — handled by the Recovery Manager), **Consistency** (moves DB from one valid state to another), **Isolation** (concurrent transactions appear to run serially — handled by Concurrency Control), and **Durability** (once committed, updates survive power failure).",
  r"Running transactions strictly one-by-one kills throughput, so DBMSes interleave operations into a **schedule**. Two operations from different transactions $T_i \ne T_j$ on the same data item $X$ **conflict** if at least one is a write (**R–W**, **W–R**, **W–W**; R–R never conflicts). A schedule is **conflict serializable** if and only if its **precedence (serialization) graph** (edge $T_i \to T_j$ whenever $T_i$ executes a conflicting op before $T_j$) is **acyclic** (contains no cycle). Uncontrolled interleaving causes three classic anomalies: **Dirty Read** (reading uncommitted data), **Unrepeatable Read**, and **Phantom Read**.",
 ]),

 sec("Concurrency control: Two-Phase Locking (2PL), timestamps and deadlocks", [
  r"The workhorse concurrency protocol is **Two-Phase Locking (2PL)** with Shared (`S`, read) and Exclusive (`X`, write) locks: every transaction passes through a **Growing Phase** (acquires locks, releases none) up to its **Lock Point**, followed by a **Shrinking Phase** (releases locks, acquires none). Basic 2PL guarantees conflict serializability, while **Strict 2PL** holds all `X` locks until `COMMIT`/`ABORT` to prevent cascading aborts.",
  r"Because 2PL can deadlock (detected by a cycle in the **Wait-For Graph**), timestamp-based deadlock prevention gives priority to the **older** transaction ($\text{TS}(T_i) < \text{TS}(T_j)$): in **Wait-Die** (non-preemptive), *older waits* for younger, *younger dies* (aborts); in **Wound-Wait** (preemptive), *older wounds* (aborts) younger, *younger waits* for older.",
 ], diagram="acid_2pl", table=tab("Deadlock prevention: Wait-Die vs Wound-Wait", ["Requester vs Holder", "Wait-Die (non-preemptive)", "Wound-Wait (preemptive)"], [
   ["Older requests lock held by Younger", "Older **waits**", "Older **wounds** (aborts) Younger"],
   ["Younger requests lock held by Older", "Younger **dies** (aborts)", "Younger **waits**"],
 ])),

 sec("Crash recovery: Write-Ahead Logging (WAL) and ARIES", [
  r"If power fails mid-transaction while dirty buffer pages sit in RAM, how does the DBMS restore Atomicity and Durability? Via **Write-Ahead Logging (WAL)**: **every log record describing a modification MUST be flushed to stable disk BEFORE the corresponding dirty data page is written to disk**, and a `COMMIT` record must hit disk before telling the user the transaction succeeded.",
  r"During recovery (**Deferred Update / NO-UNDO, REDO** vs **Immediate Update / UNDO + REDO**), **checkpoints** bound how far back the log must be scanned. Modern databases use **ARIES** (Steal / No-Force) in three passes: (1) **Analysis** (find dirty pages and active transactions at crash), (2) **Redo** (repeat history forward from earliest dirty-page LSN), and (3) **Undo** (roll back uncommitted transactions backward using compensation log records).",
 ]),
]

EX = [
 ex("Testing conflict serializability via precedence graph",
    r"Determine if schedule $S: R_1(A),\; W_2(A),\; R_2(B),\; W_1(B)$ is conflict serializable.",
    [r"Find conflicting pairs on same item: on $A$, $R_1(A)$ before $W_2(A) \implies$ edge $T_1 \to T_2$.",
     r"On $B$, $R_2(B)$ before $W_1(B) \implies$ edge $T_2 \to T_1$.",
     r"The precedence graph has a cycle $T_1 \to T_2 \to T_1$, so $S$ is **NOT conflict serializable**."],
    "Acyclic precedence graph = conflict serializable; topological sort gives the equivalent serial order."),
 ex("Wait-Die vs Wound-Wait decision",
    r"$T_1$ ($\text{TS} = 10$, older) holds a lock on $X$, and $T_2$ ($\text{TS} = 25$, younger) requests it. What happens under Wait-Die vs Wound-Wait?",
    [r"Under **Wait-Die**: younger ($T_2$) requesting older ($T_1$) → **$T_2$ dies** (aborts and restarts with its original timestamp $25$).",
     r"Under **Wound-Wait**: younger ($T_2$) requesting older ($T_1$) → **$T_2$ waits** for $T_1$."],
    "Restarting an aborted transaction keeps its *original* timestamp so it eventually becomes oldest and avoids starvation."),
 ex("WAL recovery: UNDO vs REDO",
    r"At a system crash, the WAL log shows $T_1$ committed before the crash, $T_2$ started before the checkpoint and did not commit, and $T_3$ started after the checkpoint and committed. Which transactions are REDOne and which are UNDOne?",
    [r"Committed transactions ($T_1$, $T_3$) must have their effects guaranteed durable → **REDO $T_1$ and $T_3$** (if $T_1$ committed before checkpoint and flushed, only $T_3$ needs redo).",
     r"Uncommitted transaction ($T_2$) must be rolled back for Atomicity → **UNDO $T_2$**."],
    "Committed = REDO (durability); Uncommitted at crash = UNDO (atomicity)."),
]

replace(P, "7.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Treating Read–Read (R–R) as a conflict.** Only R–W, W–R, and W–W between *different* transactions on the *same* item conflict.",
  r"**Confusing Precedence Graph (serializability) with Wait-For Graph (deadlock).**",
  r"**Thinking Basic 2PL prevents deadlock.** 2PL guarantees serializability, NOT deadlock freedom.",
 ],
 bigPicture=r"Transactions make multi-user databases bulletproof: conflict serializability and 2PL let thousands of queries run concurrently without corrupting each other, while Write-Ahead Logging and ARIES guarantee that even a sudden power cut leaves zero half-finished transfers.",
 keyPoints=[
  r"ACID: Atomicity, Consistency, Isolation, Durability; conflicts = R–W, W–R, W–W (never R–R).",
  r"Acyclic precedence graph $\iff$ conflict serializable; Strict 2PL holds X-locks until commit.",
  r"Wait-Die: older waits, younger dies; Wound-Wait: older wounds younger, younger waits.",
  r"WAL rule: flush log to stable storage BEFORE writing dirty page; ARIES passes: Analysis → Redo → Undo.",
 ])

# ============================ 7.5 Operating System and process management ============================
S = [
 sec("OS kernel, process states and CPU scheduling", [
  r"An **Operating System (OS)** multiplexes CPU, RAM, and I/O safely across competing programs via dual-mode execution (**User Mode** vs privileged **Kernel Mode**, entered via **system calls** and interrupts). Each **process** is tracked by a **Process Control Block (PCB)** (PID, state, PC, registers, page table, open files) and transitions across 5 states: **New → Ready ↔ Running → Terminated**, plus **Running → Waiting → Ready** on I/O.",
  r"When the CPU switches from one process to another (**context switch**), the kernel saves/restores PCBs (pure overhead). The **CPU scheduler** chooses which Ready process runs next, evaluated by **Turnaround Time** ($\text{TAT} = \text{CT} - \text{AT}$), **Waiting Time** ($\text{WT} = \text{TAT} - \text{BT}$), and **Response Time** ($\text{RT} = t_{\text{first CPU}} - \text{AT}$):",
  r"$$\text{TAT} = \text{CT} - \text{AT}, \qquad \text{WT} = \text{TAT} - \text{BT} \tag{7.3}$$",
  r"**FCFS** is simple and non-preemptive but suffers the **convoy effect** (short jobs stuck behind a huge CPU-bound job). **SJF** (and preemptive **SRTF**) is mathematically **optimal for minimizing average waiting time**, but requires predicting burst length and can starve long jobs. **Priority scheduling** can starve low-priority jobs (fixed by **aging**). **Round Robin (RR)** gives every process a fixed **time quantum $q$** for fair interactive response (as $q \to \infty$, RR degenerates into FCFS; if $q$ is too tiny, context-switch overhead dominates).",
 ], diagram="os_states", table=tab("CPU scheduling algorithms compared", ["Algorithm", "Preemptive?", "Starvation?", "Key property"], [
   ["FCFS", "No", "No", "Simple; suffers convoy effect"],
   ["SJF / SRTF", "No / Yes", "Yes", "**Minimum average waiting time**"],
   ["Priority", "Either", "Yes (fix: aging)", "Urgent tasks first"],
   ["Round Robin", "Yes (quantum $q$)", "No", "Best interactive response time"],
 ])),

 sec("Process synchronization and classical problems", [
  r"Concurrent threads sharing memory can corrupt data via **race conditions**. Any code accessing shared state is a **Critical Section**, whose solution must satisfy three criteria: **Mutual Exclusion** (at most one thread inside), **Progress** (no indefinite delay choosing who enters), and **Bounded Waiting** (no starvation). Primitives include **Peterson's algorithm** (software), hardware atomic **`Test-and-Set` / `Compare-and-Swap`**, **Mutexes**, **Semaphores** (`wait(S)`/`P` decrements, `signal(S)`/`V` increments), and **Monitors** (language-level mutual exclusion + condition variables). Classical models: Producer–Consumer (bounded buffer), Readers–Writers, and Dining Philosophers.",
 ]),

 sec("Deadlocks: Coffman conditions and Banker's algorithm", [
  r"A **deadlock** occurs when a set of processes are permanently blocked, each holding a resource needed by another. Deadlock requires **all four Coffman conditions** simultaneously: (1) **Mutual Exclusion**, (2) **Hold and Wait**, (3) **No Preemption**, and (4) **Circular Wait**. Breaking *any single one* prevents deadlock completely (e.g., imposing a global lock-ordering breaks Circular Wait).",
  r"**Deadlock avoidance** uses **Dijkstra's Banker's Algorithm**: given `Max`, `Allocation`, and `Available` vectors, compute the remaining need matrix:",
  r"$$\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j] \tag{7.4}$$",
  r"A state is **safe** if there exists a **safe sequence** $\langle P_{k_1}, \dots, P_{k_n} \rangle$ where each process's `Need` can be satisfied by current `Work` (initially `Available`), after which it finishes and returns its `Allocation` to `Work`. Every safe state is guaranteed deadlock-free (an unsafe state *may* lead to deadlock).",
 ]),
]

EX = [
 ex("SJF vs FCFS average waiting time",
    r"Three processes arrive at $t = 0$ with burst times $P_1 = 24$, $P_2 = 3$, $P_3 = 3$. Compare average waiting time under FCFS ($P_1, P_2, P_3$) vs SJF ($P_2, P_3, P_1$).",
    [r"FCFS waiting times: $P_1 = 0$, $P_2 = 24$, $P_3 = 27 \implies \text{Avg WT} = (0 + 24 + 27)/3 = 17.0$.",
     r"SJF waiting times: $P_2 = 0$, $P_3 = 3$, $P_1 = 6 \implies \text{Avg WT} = (0 + 3 + 6)/3 = 3.0$."],
    "SJF eliminates FCFS's convoy effect and always achieves the minimum possible average waiting time."),
 ex("Banker's algorithm safe-state check",
    r"3 processes share 10 instances of a single resource: `Allocation = [2, 3, 2]`, `Max = [6, 5, 8]`, `Available = 3`. Find `Need` and a safe sequence.",
    [r"`Need = Max - Allocation = [4, 2, 6]`.",
     r"`Work = 3`: only $P_1$ (`Need = 2 <= 3`) can run → $P_1$ finishes, `Work = 3 + 3 = 6`.",
     r"Now $P_0$ (`Need = 4 <= 6`) runs → `Work = 6 + 2 = 8`; finally $P_2$ (`Need = 6 <= 8`) runs → `Work = 10`.",
     r"Safe sequence $\langle P_1, P_0, P_2 \rangle$ exists → **SAFE state**."],
    "Always compute `Need = Max - Allocation` first, then greedily pick any unfinished process with `Need <= Work`."),
 ex("Minimum resources to guarantee deadlock freedom",
    r"Each of 4 identical processes needs at most 3 units of a resource. What is the minimum total number of units $R$ that guarantees deadlock can NEVER occur?",
    [r"Worst case before deadlock: every process holds $3 - 1 = 2$ units ($4 \times 2 = 8$ units total) and waits for 1 more.",
     r"Adding **1 more unit** ($R = 8 + 1 = 9$) guarantees at least one process finishes and releases its units."],
    r"General formula: $R_{\min} = \sum (M_i - 1) + 1$ guarantees zero deadlock."),
]

replace(P, "7.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing Turnaround Time with Waiting Time.** $\text{TAT} = \text{CT} - \text{AT}$ includes execution burst; $\text{WT} = \text{TAT} - \text{BT}$ excludes it.",
  r"**Saying an unsafe state is already deadlocked.** An unsafe state only means deadlock is *possible*; every safe state is guaranteed deadlock-free.",
  r"**Thinking all 4 Coffman conditions must be broken to prevent deadlock.** Breaking *any single one* prevents deadlock.",
 ],
 bigPicture=r"The OS kernel creates the illusion that every program owns its own private CPU: scheduling balances fairness and turnaround time, semaphores/mutexes tame race conditions, and Coffman's four conditions + Banker's algorithm keep deadlocks at bay.",
 keyPoints=[
  r"5 states: New, Ready, Running, Waiting, Terminated; $\text{TAT} = \text{CT}-\text{AT}$, $\text{WT} = \text{TAT}-\text{BT}$.",
  r"SJF/SRTF minimizes average WT; RR prevents starvation and gives best interactive response.",
  r"Critical section requires Mutual Exclusion, Progress, Bounded Waiting.",
  r"4 Coffman conditions: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait; Banker's $\text{Need} = \text{Max} - \text{Alloc}$.",
 ])

# ============================ 7.6 Memory management, file systems and system administration ============================
S = [
 sec("Contiguous allocation, paging, segmentation and TLB", [
  r"Early OSes placed each process in a contiguous RAM block (First-Fit, Best-Fit, Worst-Fit), causing **external fragmentation** (enough total free RAM, but scattered in unusable holes). **Paging** eliminates external fragmentation completely by chopping physical RAM into fixed-size **frames** and virtual address space into equal-sized **pages** (e.g., 4 KB): a virtual address splits into `Page No. = addr / PageSize` and `Offset = addr mod PageSize`, leaving only tiny **internal fragmentation** in the last half-filled page. **Segmentation** divides memory into variable-length logical units (code, stack, heap) — zero internal fragmentation, but external fragmentation returns.",
  r"Translating every virtual address via an in-RAM page table requires **2 RAM accesses** per reference. Caching recent translations in the hardware **TLB** (hit ratio $h$, lookup $t_{\text{TLB}}$) gives Effective Access Time:",
  r"$$\text{EAT}_{\text{TLB}} = h(t_{\text{TLB}} + t_{\text{mem}}) + (1 - h)(t_{\text{TLB}} + 2t_{\text{mem}}) \tag{7.5}$$",
 ], diagram="paging_tlb"),

 sec("Demand paging, page replacement and thrashing", [
  r"**Demand paging** loads a page from disk into RAM only when first referenced (triggering a **page fault** trap). With page-fault rate $p$ and service time $t_{\text{fault}}$, $\text{EAT} = (1 - p)\,t_{\text{mem}} + p\,t_{\text{fault}}$ — because $t_{\text{fault}}$ is milliseconds (millions of ns), $p$ must stay below $10^{-6}$ to avoid crippling slowdown.",
  r"When RAM is full, a **page replacement algorithm** picks a victim frame: **Optimal (OPT / Belady's)** evicts the page unused longest in the future (theoretical benchmark); **LRU (Least Recently Used)** approximates OPT using recent past; **FIFO** evicts the oldest loaded page — simple, but suffers **Belady's Anomaly** (giving a process *more* frames can paradoxically cause *more* page faults; stack algorithms like LRU and OPT NEVER suffer Belady's Anomaly). If processes lack enough frames for their **working set**, the CPU spends all its time swapping pages — **thrashing**.",
 ], table=tab("Page replacement algorithms compared", ["Algorithm", "Victim chosen", "Belady's Anomaly?", "Notes"], [
   ["OPT (Belady)", "Unused longest in future", "No (stack algo)", "Minimum faults; impossible to implement online"],
   ["LRU", "Least recently used", "No (stack algo)", "Near-optimal; approximated by Clock / Second-Chance"],
   ["FIFO", "Oldest loaded frame", "**Yes!**", "Simple queue; ignores usage frequency"],
 ])),

 sec("Disk scheduling, file systems and Linux/Unix administration", [
  r"Hard disks spend most of their time on mechanical **seek time** (moving the read/write head across tracks). **Disk scheduling** minimizes head travel: **FCFS** (fair, wild swings), **SSTF** (Shortest Seek Time First — low seek, can starve outer tracks), **SCAN (Elevator)** (sweeps to end and reverses), **C-SCAN** (sweeps one way, jumps back for uniform wait), and **LOOK/C-LOOK** (reverses at last request instead of track end).",
  r"File systems allocate disk blocks via **Contiguous** (fast sequential, external frag), **Linked** (no external frag, poor random access), or **Indexed / Unix inode** (direct + single/double/triple indirect pointers giving fast random access and huge file sizes). In Linux/Unix administration, permissions are 3 octal digits (`r=4, w=2, x=1`) for **User, Group, Other** (e.g., `chmod 755` = `rwxr-xr-x`), and core admin tools include `ps`/`top` (processes), `df`/`du` (disk), `grep`/`awk`/`sed` (text), `cron` (scheduled jobs), and `iptables`/`ufw` (firewall).",
 ]),
]

EX = [
 ex("TLB Effective Access Time (EAT)",
    r"A paging system has $t_{\text{TLB}} = 10\text{ ns}$, $t_{\text{mem}} = 100\text{ ns}$, and TLB hit ratio $h = 90\%$. Compute EAT.",
    [r"On a TLB hit ($0.90$): $10 + 100 = 110\text{ ns}$.",
     r"On a TLB miss ($0.10$): $10 + 2(100) = 210\text{ ns}$.",
     r"$\text{EAT} = 0.90(110) + 0.10(210) = 99 + 21 = 120\text{ ns}$."],
    "A 90% TLB hit rate keeps memory overhead down to just 20% instead of 100%."),
 ex("Page table size calculation",
    r"A 32-bit virtual address space ($4\text{ GB}$) uses $4\text{ KB}$ pages and 4-byte Page Table Entries (PTEs). Find the number of PTEs and the size of a single-level page table.",
    [r"$\text{Pages (PTEs)} = \frac{2^{32}}{2^{12}} = 2^{20} = 1{,}048{,}576$ ($1\text{ M}$ entries).",
     r"Page table size $= 2^{20} \times 4\text{ B} = 4\text{ MB}$ per process (why real OSes use multi-level page tables!)."],
    r"Offset bits $= \log_2(\text{PageSize})$; page number bits $= \text{VA bits} - \text{Offset bits}$."),
 ex("FIFO vs LRU page fault count",
    r"For reference string `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5` with 3 frames (initially empty), count page faults under FIFO vs LRU.",
    [r"**FIFO (3 frames):** `1(F), 2(F), 3(F), 4(F:ev1), 1(F:ev2), 2(F:ev3), 5(F:ev4), 1(H), 2(H), 3(F:ev1), 4(F:ev2), 5(H)` → **9 faults** (fun fact: with 4 frames FIFO gets **10 faults** — Belady's Anomaly!).",
     r"**LRU (3 frames):** `1(F), 2(F), 3(F), 4(F:ev1), 1(F:ev2), 2(F:ev3), 5(F:ev4), 1(H), 2(H), 3(F:ev5), 4(F:ev1), 5(F:ev2)` → **10 faults** (with 4 frames LRU drops cleanly to **8 faults**)."],
    "The sequence `1,2,3,4,1,2,5,1,2,3,4,5` is the famous textbook proof of Belady's Anomaly in FIFO."),
]

replace(P, "7.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Claiming paging causes external fragmentation.** Paging eliminates external fragmentation and leaves only *internal* fragmentation; segmentation does the reverse.",
  r"**Saying LRU suffers from Belady's Anomaly.** Only non-stack algorithms like FIFO and Random suffer Belady's Anomaly.",
  r"**Forgetting to add $t_{\text{TLB}}$ on a TLB miss.** You only discover it's a miss *after* spending $t_{\text{TLB}}$ searching the TLB!",
 ],
 bigPicture=r"Virtual memory and file systems complete the OS abstraction: paging + TLB give every process gigabytes of clean private address space, demand paging stretches RAM with disk backing, and inode file systems organize persistent data reliably.",
 keyPoints=[
  r"Paging = no external frag (internal only); Segmentation = no internal frag (external only).",
  r"$\text{EAT}_{\text{TLB}} = h(t_{\text{TLB}}+t_{\text{mem}}) + (1-h)(t_{\text{TLB}}+2t_{\text{mem}})$; Demand paging $\text{EAT} = (1-p)t_{\text{mem}} + p t_{\text{fault}}$.",
  r"Belady's Anomaly occurs in FIFO, NEVER in LRU or OPT; thrashing occurs when working set exceeds available frames.",
  r"Disk scheduling: FCFS, SSTF, SCAN (elevator), C-SCAN, LOOK; Linux octal perms: `r=4, w=2, x=1` (`755` = `rwxr-xr-x`).",
 ])
