import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch07.json"


def code(lang, caption, snippet):
    return {"language": lang, "caption": caption, "snippet": snippet.strip("\n")}


# ============================ 7.1 Data structure and algorithm ============================
S = [
 sec("Asymptotic complexity and linear structures (stacks, queues, linked lists)", [
  r"Algorithm efficiency is measured by how runtime or memory grows as input size $n \to \infty$, ignoring machine-dependent constants: **Big-$O$** gives an asymptotic *upper bound* (worst case), **Big-$\Omega$** a *lower bound*, and **Big-$\Theta$** a *tight bound*. Growth order from fastest to slowest: $O(1) < O(\log n) < O(n) < O(n\log n) < O(n^2) < O(2^n) < O(n!)$.",
  r"**Stacks (LIFO)** push and pop at one end (`top`) in $O(1)$ — powering function call frames, recursion, balanced parentheses checking, and **infix-to-postfix** / postfix evaluation. **Queues (FIFO)** enqueue at `rear` and dequeue at `front` in $O(1)$ — powering OS job scheduling and BFS. In a linear array queue, slots freed at the front are wasted; a **circular queue** of array size $N$ wraps indices modulo $N$, reporting **Full** when $(\text{rear} + 1)\bmod N = \text{front}$ (holding at most $N - 1$ elements) and **Empty** when $\text{front} = -1$.",
  r"**Linked lists** (singly, doubly, circular) allocate nodes dynamically on the heap so insertion/deletion at a known node takes $O(1)$ without shifting elements, at the cost of $O(n)$ sequential search and extra pointer overhead.",
 ], diagram="7.1"),

 sec("Binary trees, traversals and Binary Search Trees (BST)", [
  r"A **binary tree** of height $h$ (root at level $0$) has at most $2^\ell$ nodes at level $\ell$ and at most $2^{h+1} - 1$ nodes total. Three depth-first **traversals** visit every node in $O(n)$: **Preorder** (Root, Left, Right → prefix expression), **Inorder** (Left, Root, Right → **sorted ascending order in a BST**!), and **Postorder** (Left, Right, Root → postfix expression & safe tree deletion). Given Inorder plus *either* Preorder or Postorder, a binary tree is uniquely reconstructed.",
  r"A **Binary Search Tree (BST)** enforces $\text{Left} < \text{Root} < \text{Right}$ at every node, giving $O(\log n)$ average search/insert/delete. However, inserting already-sorted keys degenerates a BST into a skewed linked list with **$O(n)$ worst-case** height.",
 ]),

 sec("Self-balancing trees: AVL and B-Trees", [
  r"An **AVL tree** prevents BST skewness by enforcing that every node's **Balance Factor** remains in $\{-1, 0, +1\}$:",
  r"$$\text{BF}(u) = h(\text{Left}(u)) - h(\text{Right}(u)) \in \{-1, 0, +1\} \tag{7.1}$$",
  r"Whenever an insert or delete pushes $|\text{BF}| = 2$, one of four $O(1)$ rotations restores balance immediately: **LL** (single right rotation), **RR** (single left rotation), **LR** (left then right), or **RL** (right then left), guaranteeing **$O(\log n)$ worst-case** height. For disk-based databases where minimizing disk I/O beats CPU comparisons, **B-Trees** and **B+ Trees** pack hundreds of keys per node (high branching factor, shallow height $3\text{–}4$ for billions of rows; B+ Trees store all data pointers in linked leaves for fast range scans).",
 ], table=tab("Tree structures compared", ["Tree", "Avg search", "Worst search", "Key feature"], [
   ["BST", r"$O(\log n)$", r"$O(n)$ (skewed)", "Inorder traversal is sorted"],
   ["AVL Tree", r"$O(\log n)$", r"$O(\log n)$", r"Strict $|\text{BF}| \le 1$ via LL/RR/LR/RL rotations"],
   ["Red-Black Tree", r"$O(\log n)$", r"$O(\log n)$", "Fewer rotations on insert/delete (used in `std::map`)"],
   ["B+ Tree", r"$O(\log_B n)$", r"$O(\log_B n)$", "Disk-optimized DB index; linked leaf nodes"],
 ])),
]

EX = [
 ex("Infix to postfix conversion using a stack",
    r"Convert `A + B * C - D / E` to postfix (Reverse Polish Notation).",
    [r"Scan left-to-right: output operands immediately; push operators onto stack, popping higher/equal precedence operators first.",
     r"`A` → out `A`; `+` → push `+`; `B` → out `AB`; `*` (higher than `+`) → push `*`; `C` → out `ABC`.",
     r"`-` pops `*` then `+` (out `ABC*+`), pushes `-`; `D` → out `ABC*+D`; `/` → push `/`; `E` → out `ABC*+DE`.",
     r"Pop remaining `/` then `-` → **`ABC*+DE/-`**."],
    "Higher precedence pushes on top; equal/lower precedence pops before pushing (left-associative)."),
 ex("Circular queue capacity",
    r"A circular queue uses an array of size $N = 8$ with full condition $(\text{rear} + 1)\bmod 8 = \text{front}$. If `front = 3` and `rear = 6`, how many elements are currently stored, and how many more can be enqueued?",
    [r"Current count $= (\text{rear} - \text{front} + N)\bmod N + 1 = (6 - 3 + 8)\bmod 8 + 1 = 4$ elements (indices 3, 4, 5, 6).",
     r"Max capacity is $N - 1 = 7$ elements, so $7 - 4 = 3$ more elements can be enqueued (at indices 7, 0, 1; index 2 stays empty sentinel)."],
    "A sentinel-slot circular queue of array size $N$ holds at most $N - 1$ items."),
 ex("AVL rotation selection",
    r"Keys `30, 10, 20` are inserted into an empty AVL tree in that order. Identify the imbalance type and final root.",
    [r"`30` is root; `10` goes left of `30`; `20` goes right of `10` → Left-Right (**LR**) zigzag at node `30` ($\text{BF} = +2$).",
     r"LR double rotation: left-rotate at `10` (making `20` left child of `30`), then right-rotate at `30`.",
     r"Final balanced tree: root `20`, left child `10`, right child `30`."],
    "Straight line (LL/RR) = single rotation; zigzag (LR/RL) = double rotation with middle key becoming root."),
]

replace(P, "7.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Saying a circular queue of size $N$ holds $N$ items** when $(\text{rear}+1)\bmod N = \text{front}$ is used — one slot is sacrificed, so max items $= N - 1$.",
  r"**Claiming BST worst-case search is $O(\log n)$.** Unbalanced BST degrades to $O(n)$; only balanced trees (AVL/RB) guarantee $O(\log n)$ worst case.",
  r"**Confusing Preorder/Inorder/Postorder.** Root first = Preorder; Root middle = Inorder (sorted for BST); Root last = Postorder.",
 ],
 bigPicture=r"Choosing the right data structure turns sluggish $O(n^2)$ software into instant $O(\log n)$ or $O(1)$ systems: stacks and queues control order, linked lists flex in memory, and balanced trees keep search logarithmic even on worst-case inputs.",
 keyPoints=[
  r"Circular queue full: $(\text{rear}+1)\bmod N = \text{front}$ (holds $N-1$ elements); empty: $\text{front} = -1$.",
  r"Binary tree of height $h$: max $2^{h+1}-1$ nodes; Inorder traversal of BST yields sorted order.",
  r"AVL balance factor $\text{BF} = h(L) - h(R) \in \{-1, 0, +1\}$; guarantees $O(\log n)$ worst-case via LL/RR/LR/RL.",
 ])

# ============================ 7.2 Sorting, searching, and graphs ============================
S = [
 sec("Sorting algorithms: comparison bounds, stability and non-comparison sorts", [
  r"Any comparison-based sorting algorithm must distinguish $n!$ permutations via binary comparisons, proving the universal decision-tree **lower bound of $\Omega(n\log n)$**. A sort is **stable** if equal keys preserve their original relative order (crucial when sorting multi-column tables). **Quick Sort** partitions around a pivot in-place ($O(n\log n)$ average, fastest in practice, $O(n^2)$ worst case on sorted input with naive pivot, unstable). **Merge Sort** guarantees $O(n\log n)$ worst-case and is stable, using $O(n)$ extra space. **Heap Sort** builds a binary heap ($0$-indexed: $\text{Parent} = \lfloor(i-1)/2\rfloor$, $\text{Left} = 2i+1$, $\text{Right} = 2i+2$) for $O(n\log n)$ worst-case in-place (unstable). **Counting / Radix Sort** avoid comparisons altogether to reach linear $O(d(n+k))$ time on bounded-key integers.",
 ], table=tab("Classic sorting algorithms compared", ["Algorithm", "Best", "Average", "Worst", "Space", "Stable?"], [
   ["Bubble / Insertion", r"$O(n)$", r"$O(n^2)$", r"$O(n^2)$", r"$O(1)$", "**Yes**"],
   ["Selection Sort", r"$O(n^2)$", r"$O(n^2)$", r"$O(n^2)$", r"$O(1)$", "No"],
   ["Merge Sort", r"$O(n\log n)$", r"$O(n\log n)$", r"$O(n\log n)$", r"$O(n)$", "**Yes**"],
   ["Quick Sort", r"$O(n\log n)$", r"$O(n\log n)$", r"$O(n^2)$", r"$O(\log n)$", "No"],
   ["Heap Sort", r"$O(n\log n)$", r"$O(n\log n)$", r"$O(n\log n)$", r"$O(1)$", "No"],
   ["Radix Sort", r"$O(d(n+k))$", r"$O(d(n+k))$", r"$O(d(n+k))$", r"$O(n+k)$", "**Yes**"],
 ])),

 sec("Searching and hashing", [
  r"**Linear search** works on unsorted data in $O(n)$. **Binary search** requires a *sorted* array and halves the search interval every step, taking $O(\log_2 n)$ (at most $\lfloor\log_2 n\rfloor + 1$ comparisons). **Hashing** maps keys directly to bucket indices via a hash function $h(k) = k \bmod m$ for **$O(1)$ average** lookup. When two keys collide ($h(k_1) = h(k_2)$), resolve collisions by **Separate Chaining** (linked list per bucket) or **Open Addressing** (**Linear Probing** — suffers primary clustering; **Quadratic Probing** — secondary clustering; **Double Hashing** — best open-addressing spread). Performance depends on load factor $\alpha = n/m$.",
 ]),

 sec("Graphs: traversals, Minimum Spanning Trees and shortest paths", [
  r"A graph $G = (V, E)$ is stored as an **Adjacency Matrix** ($O(V^2)$ space, $O(1)$ edge check) or **Adjacency List** ($O(V+E)$ space, preferred for sparse graphs). **BFS** uses a **Queue** and finds unweighted shortest paths in $O(V+E)$; **DFS** uses a **Stack/Recursion** for cycle detection and topological sorting of DAGs in $O(V+E)$.",
  r"A **Minimum Spanning Tree (MST)** connects all $V$ vertices of an undirected weighted graph with exactly **$V - 1$ edges** and minimum total weight: **Kruskal's** sorts edges greedily and uses Disjoint-Set Union ($O(E\log E)$, ideal for sparse graphs), while **Prim's** grows one tree from a root using a priority queue ($O(E\log V)$, ideal for dense graphs).",
  r"For single-source shortest paths: **Dijkstra's algorithm** (greedy, $O((V+E)\log V)$ with min-heap) requires **non-negative edge weights**; **Bellman–Ford** ($O(VE)$) handles **negative weights** and detects negative cycles; **Floyd–Warshall** ($O(V^3)$ DP) computes **all-pairs** shortest paths.",
 ]),
]

EX = [
 ex("Binary heap array indices",
    r"In a 0-indexed max-heap stored in array `H = [90, 75, 80, 40, 60, 50, 70]`, find the parent, left child, and right child of index $i = 2$ (value `80`).",
    [r"Parent $= \lfloor(2 - 1)/2\rfloor = 0$ → `H[0] = 90`.",
     r"Left child $= 2(2) + 1 = 5$ → `H[5] = 50`; Right child $= 2(2) + 2 = 6$ → `H[6] = 70`."],
    "0-indexed heap: Parent $\\lfloor(i-1)/2\\rfloor$, Left $2i+1$, Right $2i+2$."),
 ex("Linear probing hash table insertion",
    r"Insert keys `12, 22, 32, 25` into a hash table of size $m = 10$ using $h(k) = k \bmod 10$ and linear probing.",
    [r"`12 % 10 = 2` → slot `2`.",
     r"`22 % 10 = 2` (collision!) → probe slot `3` (empty) → slot `3`.",
     r"`32 % 10 = 2` (2, 3 full) → slot `4`; `25 % 10 = 5` → slot `5`."],
    "Notice how `2, 3, 4, 5` form a contiguous block — that is **primary clustering**."),
 ex("Choosing Dijkstra vs Bellman-Ford vs Kruskal",
    r"Match each problem to its algorithm: (a) road GPS with positive distances, (b) currency arbitrage graph with negative log-weights, (c) cheapest fiber optic layout connecting 20 cities.",
    [r"(a) Positive-weight single-source shortest path → **Dijkstra's**.",
     r"(b) Negative edge weights / negative cycle detection → **Bellman–Ford**.",
     r"(c) Minimum total cable connecting all $V$ cities with $V-1$ links → **MST (Kruskal's or Prim's)**."],
    "Dijkstra fails silently on negative edges — always switch to Bellman–Ford when weights can be negative."),
]

replace(P, "7.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Thinking Quick Sort or Heap Sort is stable.** Stable sorts: Bubble, Insertion, Merge, Radix; Unstable: Selection, Quick, Heap.",
  r"**Running Dijkstra's algorithm on a graph with negative edge weights.** Use Bellman–Ford instead.",
  r"**Confusing BFS (Queue) and DFS (Stack).**",
 ],
 bigPicture=r"Sorting, searching, hashing, and graph algorithms are the workhorses of computer science — knowing their time/space tradeoffs, stability, and preconditions lets you pick the exact optimal tool for every problem.",
 keyPoints=[
  r"Comparison sort lower bound $= \Omega(n\log n)$; Stable = Merge, Insertion, Bubble, Radix; Unstable = Quick, Heap, Selection.",
  r"Binary search $= O(\log n)$ (sorted only); Hashing $= O(1)$ avg (chaining vs open addressing).",
  r"BFS (Queue) / DFS (Stack) $= O(V+E)$; MST has $V-1$ edges (Kruskal sparse, Prim dense).",
  r"Shortest path: Dijkstra (non-negative), Bellman–Ford (negative OK, $O(VE)$), Floyd–Warshall (all-pairs, $O(V^3)$).",
 ])

# ============================ 7.3 Data modeling ============================
S = [
 sec("Database architecture, ER modeling and keys", [
  r"A **DBMS** enforces **data independence** through the **ANSI/SPARC 3-schema architecture**: **External** (user views), **Conceptual** (logical tables & constraints), and **Internal** (physical disk pages & indexes). Conceptual design starts with an **ER (Entity–Relationship) diagram**: strong vs weak entities, attributes (simple, composite, derived, multivalued), and relationships with cardinality (`1:1`, `1:N`, `M:N` — an `M:N` relationship always becomes its own junction table in the relational schema).",
  r"In the relational model, **keys** enforce uniqueness and links: a **Super Key** uniquely identifies a tuple; a **Candidate Key** is a *minimal* super key (no redundant attributes); the **Primary Key** is the chosen candidate key (cannot be `NULL` — **Entity Integrity**); a **Foreign Key** references a primary key in another table (**Referential Integrity**).",
 ]),

 sec("Relational algebra and SQL command families", [
  r"**Relational algebra** is the formal query calculus behind SQL: **Selection** ($\sigma_{\text{cond}}(R)$, filters rows), **Projection** ($\pi_{\text{cols}}(R)$, picks columns and removes duplicates), **Join** ($R \bowtie S$), Union ($\cup$), Set Difference ($-$), and Cartesian Product ($\times$). SQL statements divide into four families: **DDL** (`CREATE`, `ALTER`, `DROP`, `TRUNCATE` — modifies schema/storage, auto-commits), **DML** (`SELECT`, `INSERT`, `UPDATE`, `DELETE` — manipulates rows, supports `WHERE` and `ROLLBACK`), **DCL** (`GRANT`, `REVOKE`), and **TCL** (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).",
  r"Note the classic exam contrast: `DELETE FROM T` is **DML** (row-by-row, supports `WHERE`, logged, rollback-able), whereas `TRUNCATE TABLE T` is **DDL** (deallocates pages instantly, no `WHERE`, resets identity counters), and `DROP TABLE T` deletes the entire schema definition.",
 ], code=code("sql", "SQL aggregation with WHERE (pre-group) vs HAVING (post-group)", """
SELECT dept, AVG(salary) AS avg_sal
FROM Employee
WHERE active = 1                 -- filters rows BEFORE grouping
GROUP BY dept
HAVING AVG(salary) > 50000       -- filters groups AFTER aggregation
ORDER BY avg_sal DESC;
""")),

 sec("Functional dependencies and Normalization (1NF → 2NF → 3NF → BCNF)", [
  r"Poorly designed tables suffer **insertion, update, and deletion anomalies** due to redundancy. **Normalization** decomposes relations cleanly using **Functional Dependencies (FDs)** $X \to Y$ ($X$ uniquely determines $Y$) while preserving **lossless join** and (ideally) dependency preservation:",
  r"$$\text{1NF} \supset \text{2NF} \supset \text{3NF} \supset \text{BCNF} \tag{7.2}$$",
  r"**1NF:** every cell holds an atomic (indivisible) value — no repeating groups or nested arrays. **2NF:** in 1NF and no **partial dependency** (no non-prime attribute depends on only *part* of a composite candidate key; a table with a single-attribute key is automatically in 2NF!). **3NF:** in 2NF and no **transitive dependency** — for every non-trivial FD $X \to Y$, either $X$ is a super key OR $Y$ is a prime attribute (part of some candidate key). **BCNF (Boyce–Codd Normal Form):** strictly stronger — for every non-trivial FD $X \to Y$, **$X$ MUST be a super key**.",
 ], table=tab("Normal forms at a glance", ["Normal Form", "Eliminates", "Formal rule"], [
   ["**1NF**", "Multivalued / nested cells", "All attributes atomic"],
   ["**2NF**", "Partial dependencies", "No non-prime depends on proper subset of a candidate key"],
   ["**3NF**", "Transitive dependencies", r"$\forall X\to Y$: $X$ is super key **OR** $Y$ is prime"],
   ["**BCNF**", "All FD-based anomalies", r"$\forall X\to Y$: $X$ **must** be a super key"],
 ])),
]

EX = [
 ex("Finding the highest normal form",
    r"Relation $R(A, B, C, D)$ has candidate key $(A, B)$ and FDs $\{AB \to C,\; B \to D\}$. What is the highest normal form of $R$?",
    [r"Prime attributes: $\{A, B\}$; non-prime attributes: $\{C, D\}$.",
     r"In $B \to D$, non-prime $D$ depends on $B$, which is a *proper subset* of candidate key $AB$ → **partial dependency**!",
     r"Therefore $R$ violates 2NF and is only in **1NF** (decompose into $R_1(A, B, C)$ and $R_2(B, D)$ to reach BCNF)."],
    "Spot partial dependencies whenever a composite key's proper subset determines a non-prime attribute."),
 ex("3NF vs BCNF distinction",
    r"Relation $R(S, C, I)$ (Student, Course, Instructor) has candidate keys $(S, C)$ and $(S, I)$ with FDs $\{SC \to I,\; I \to C\}$. Is $R$ in 3NF? Is it in BCNF?",
    [r"Prime attributes are $\{S, C, I\}$ (every attribute is prime!).",
     r"Check $I \to C$: $I$ is NOT a super key, so **BCNF fails**.",
     r"However, $C$ IS a prime attribute, so **3NF holds**! Highest normal form = **3NF**."],
    "Whenever a non-superkey determines a *prime* attribute, the table is in 3NF but NOT BCNF."),
 ex("WHERE vs HAVING in SQL",
    r"Why does `SELECT dept, COUNT(*) FROM Emp WHERE COUNT(*) > 5 GROUP BY dept;` throw a syntax error?",
    [r"`WHERE` filters individual rows *before* `GROUP BY` executes, so aggregate functions like `COUNT(*)` do not exist yet.",
     r"Replace `WHERE COUNT(*) > 5` with `HAVING COUNT(*) > 5` after `GROUP BY dept`."],
    "`WHERE` filters rows before grouping; `HAVING` filters groups after aggregation."),
]

replace(P, "7.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing `TRUNCATE` (DDL) with `DELETE` (DML).** `TRUNCATE` cannot take a `WHERE` clause.",
  r"**Checking 2NF on a single-column primary key table.** Partial dependencies are impossible without a composite key, so it is automatically in 2NF.",
  r"**Assuming BCNF always preserves all functional dependencies.** 3NF guarantees lossless join + dependency preservation; BCNF guarantees lossless join only.",
 ],
 bigPicture=r"Data modeling turns messy real-world requirements into rock-solid relational schemas: ER diagrams capture domain structure, SQL queries it declaratively, and normalization (1NF → BCNF) systematically eliminates redundancy and update anomalies.",
 keyPoints=[
  r"ANSI/SPARC 3-schema: External, Conceptual, Internal; `M:N` ER relationship becomes a junction table.",
  r"`DELETE` = DML (row-by-row, `WHERE`, rollback); `TRUNCATE` = DDL (page dealloc, no `WHERE`).",
  r"$\text{1NF} \supset \text{2NF} \supset \text{3NF} \supset \text{BCNF}$; 3NF allows $Y$ prime; BCNF requires every determinant $X$ to be a super key.",
 ])
