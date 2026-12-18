import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch03.json"


def code(lang, caption, snippet):
    return {"language": lang, "caption": caption, "snippet": snippet.strip("\n")}


# ============================ 3.1 Introduction to C programming ============================
S = [
 sec("How C maps source text to machine execution", [
  r"C was designed as a *portable assembly language*: every construct corresponds closely to what a CPU actually does. When you compile a C file, four distinct stages run in sequence: the **preprocessor** expands `#include` and `#define` directives as pure text substitution; the **compiler** checks syntax/types and translates C into assembly; the **assembler** turns assembly into an object file (`.o`/`.obj`) containing machine code; and the **linker** resolves external symbols (such as `printf` from `libc`) into an executable binary.",
  r"The compiler first breaks source code into **tokens** — the smallest meaningful units: **keywords** ($32$ in ANSI C89, such as `int`, `static`, `const`, `volatile`, `sizeof`), **identifiers** (letter or `_` followed by letters, digits, or `_`; case-sensitive), **constants/literals** (`42`, `0x2A`, `3.14f`, `'A'`, `\"hi\"`), **operators**, and **punctuators**. Every variable has a **type** that fixes both its storage size and the bit interpretation (e.g., two's complement for signed integers, IEEE 754 for `float`/`double`).",
 ], table=tab("Standard C data types (typical 32/64-bit LP64/ILP32)", ["Type", "Typical size", "Format specifier", "Notes"], [
   ["`char`", "1 B", "`%c`", "Smallest addressable unit; signed or unsigned"],
   ["`short`", "2 B", "`%hd`", "At least 16 bits"],
   ["`int`", "4 B", "`%d` / `%u`", "Natural word size (at least 16 bits by standard)"],
   ["`float`", "4 B", "`%f`", "IEEE 754 single precision (~7 decimal digits)"],
   ["`double`", "8 B", "`%lf` (`scanf`), `%f` (`printf`)", "IEEE 754 double precision (~15 digits)"],
 ])),

 sec("Operators, precedence, short-circuiting and bitwise arithmetic", [
  r"C separates operators into arithmetic, relational, logical, bitwise, assignment, conditional (`?:`), comma (`,`), and `sizeof`. Two rules decide every tricky expression: **precedence** (which operator binds tighter) and **associativity** (which direction ties break — left-to-right for arithmetic/logical, right-to-left for unary, assignment, and `?:`). Note that `sizeof` is evaluated at **compile time** (except for C99 variable-length arrays), so any side effect inside `sizeof(i++)` is *never executed*.",
  r"**Short-circuit evaluation.** In `A && B`, if `A` evaluates to $0$ (false), `B` is never evaluated; in `A || B`, if `A` is non-zero (true), `B` is skipped. This makes idioms like `if (p != NULL && *p == 5)` safe, and it is a favourite exam trap when `B` contains `++x`.",
  r"**Bitwise operators** (`&`, `|`, `^`, `~`, `<<`, `>>`) act on individual bits rather than truth values. Shifting an unsigned integer left by $n$ bits multiplies by $2^n$, and shifting right divides by $2^n$ (truncating toward zero):",
  r"$$x \ll n = x \cdot 2^n, \qquad x \gg n = \left\lfloor \frac{x}{2^n} \right\rfloor \quad (\text{unsigned } x) \tag{3.1}$$",
  r"Common bit masks: set bit $k$ with `x |= (1U << k)`, clear bit $k$ with `x &= ~(1U << k)`, toggle bit $k$ with `x ^= (1U << k)`, and test bit $k$ with `(x >> k) & 1U`. Beware **integer division**: `5 / 2` is `2`, not `2.5`; cast one operand (`(double)5 / 2`) when floating-point division is wanted.",
 ], table=tab("Precedence snapshot (high to low)", ["Level", "Operators", "Associativity"], [
   ["1 (highest)", "`()` `[]` `->` `.` postfix `++`/`--`", "Left to right"],
   ["2", "Unary `!` `~` `++` `--` `+` `-` `*` `&` `sizeof` `(type)`", "Right to left"],
   ["3", "`*` `/` `%` then `+` `-` then `<<` `>>`", "Left to right"],
   ["4", "`<` `<=` `>` `>=` then `==` `!=`", "Left to right"],
   ["5", "Bitwise `&` then `^` then `|`", "Left to right"],
   ["6", "Logical `&&` then `||`", "Left to right"],
   ["7", "Ternary `?:` then assignment `=` `+=` etc.", "Right to left"],
   ["8 (lowest)", "Comma `,`", "Left to right"],
 ])),

 sec("Formatted I/O and control flow", [
  r"Standard I/O lives in `<stdio.h>`. `printf` formats values to `stdout`, while `scanf` parses characters from `stdin` and writes results into memory — which is why `scanf` needs **addresses** (`scanf(\"%d\", &n)`), except for character arrays where the array name already decays to a pointer (`scanf(\"%s\", str)`). Notice that `scanf(\"%s\", str)` stops at the first whitespace and cannot check buffer length unless given a width (`%19s`); `fgets(str, sizeof str, stdin)` reads a full line safely.",
  r"**Control flow** steers the program counter. `if`/`else if`/`else` tests any scalar expression ($0$ is false, any non-zero value is true). `switch (expr)` jumps directly to a matching integral `case` label and then **falls through** subsequent cases until it hits `break` or `}` — forgetting `break` is the classic `switch` bug. Loops come in three forms: `for` (counted/structured), `while` (entry-controlled, runs $0$ or more times), and `do { ... } while (cond);` (exit-controlled, always executes at least once). `break` exits the innermost loop or `switch`; `continue` skips the rest of the current iteration and jumps to the loop's next test/update.",
 ]),

 sec("Functions, the call stack and recursion", [
  r"In C, all function arguments are passed **by value**: the callee receives a *copy* of each argument, so modifying a parameter inside a function never alters the caller's variable (to modify the caller's data, pass its address via a pointer — see Section 3.2). Every function call pushes a **stack frame** (activation record) onto the call stack, holding the return address, saved registers, parameters, and local variables; returning pops that frame.",
  r"**Recursion** is a function calling itself. Because each call gets its own independent stack frame, local variables do not collide across calls. Every valid recursion requires a **base case** that terminates without recursing and a **recursive step** that moves strictly closer to the base case. Without a base case (or with excessive depth), the stack exhausts its fixed memory and causes a **stack overflow**. Tail recursion (where the recursive call is the very last operation) can be transformed by optimising compilers into a loop using $O(1)$ stack space.",
 ], code=code("c", "Recursive factorial vs iterative stack cost", """
int fact(int n) {
    if (n <= 1) return 1;      // base case stops recursion
    return n * fact(n - 1);    // pushes n frames on the call stack
}
""")),

 sec("Storage classes and process memory layout", [
  r"Where a variable lives in memory, how long it survives (**lifetime**), and which parts of the program can name it (**scope/linkage**) are governed by its **storage class**. A running C program's address space is divided into five regions: **Text** (machine code, read-only), **Initialized Data** (explicitly initialized globals and `static` variables), **BSS** (uninitialized globals and `static` variables, automatically zeroed by the OS before `main`), **Heap** (dynamic memory from `malloc`/`calloc`/`realloc`, growing upward), and **Stack** (automatic locals and call frames, growing downward).",
  r"The four C storage classes map directly onto this layout. `auto` (the default for local variables) lives on the stack with garbage initial value and dies when its block exits. `register` hints to the compiler to keep the variable in a CPU register (you cannot take its address with `&`). `static` inside a function moves the variable into Data/BSS so it is initialized **once** (default $0$) and retains its value across calls; `static` at file scope restricts the variable or function to **internal linkage** (invisible to other `.c` files). `extern` declares a global defined in another translation unit without allocating new storage.",
 ], diagram="c_memory", table=tab("C storage classes compared", ["Class", "Memory segment", "Default value", "Scope", "Lifetime"], [
   ["`auto`", "Stack", "Garbage", "Local block", "Till block exits"],
   ["`register`", "CPU register (hint)", "Garbage", "Local block", "Till block exits"],
   ["`static` (local)", "Data / BSS", "$0$", "Local block", "Entire program"],
   ["`static` (global)", "Data / BSS", "$0$", "Current file only", "Entire program"],
   ["`extern`", "Data / BSS", "$0$", "All files (program)", "Entire program"],
 ])),

 sec("Contiguous arrays and null-terminated strings", [
  r"An **array** stores elements of the same type in strictly contiguous memory. Because every element has the same size, random access takes $O(1)$ time via a single multiply-add from the base address:",
  r"$$\text{Addr}(A[i]) = \text{Base}(A) + i \times \text{sizeof}(T) \tag{3.2}$$",
  r"C stores 2D arrays `A[R][C]` in **row-major order** (entire row $0$, then row $1$, …), so element `A[i][j]` sits at:",
  r"$$\text{Addr}(A[i][j]) = \text{Base}(A) + (i \cdot C + j) \times \text{sizeof}(T) \tag{3.3}$$",
  r"C performs **no bounds checking** — writing to `A[N]` silently corrupts adjacent stack variables. When passed to a function, an array name *decays* into a pointer to its first element (`&A[0]`), so `sizeof(arr)` inside the function gives the pointer size ($4$ or $8$ B), not the array size.",
  r"A **C string** is simply a `char` array terminated by the null character `'\\0'` (ASCII $0$). Consequently, storing a string of $k$ characters requires at least $k + 1$ bytes: `sizeof(\"NEC\")` is $4$, whereas `strlen(\"NEC\")` is $3$. Standard `<string.h>` functions (`strlen`, `strcpy`, `strncpy`, `strcat`, `strcmp`) all scan forward until they encounter `'\\0'`; `strcmp(s1, s2)` returns $0$ when equal, $< 0$ if `s1 < s2` lexicographically, and $> 0$ otherwise.",
 ]),
]

EX = [
 ex("Tracing a local static variable",
    r"What does calling `f()` three times print if `void f(void) { static int c = 1; int a = 1; printf(\"%d %d\\n\", c++, a++); }`?",
    [r"Call 1: `c` is initialized once to $1$, `a` is created fresh as $1$. Post-increment prints `1 1`, then `c` becomes $2$ and `a` is destroyed.",
     r"Call 2: `c` retains $2$; `a` is recreated as $1$. Prints `2 1`, then `c` becomes $3$.",
     r"Call 3: prints `3 1`, then `c` becomes $4$."],
    "A local `static` initializer runs only once in the program's lifetime; `auto` locals reset every call."),
 ex("Short-circuit evaluation trap",
    r"Given `int a = 0, b = 5; int r = (a && ++b) || (b == 5);`, find the final values of `a`, `b`, and `r`.",
    [r"Evaluate `a && ++b`: since `a` is $0$ (false), `&&` short-circuits immediately — `++b` is **not executed**, so `b` stays $5$, and the left side of `||` is $0$.",
     r"Evaluate right side of `||`: `b == 5` is true ($1$).",
     r"Therefore `a = 0`, `b = 5`, `r = 1`."],
    "Never put required side effects on the right-hand side of `&&` or `||`."),
 ex("2D array row-major address",
    r"An array `int M[4][5]` starts at base address $1000$ with `sizeof(int) = 4`. Find the address of `M[2][3]`.",
    [r"Row-major offset in elements: $i \cdot C + j = 2 \times 5 + 3 = 13$.",
     r"Byte offset: $13 \times 4 = 52$ bytes.",
     r"$\text{Addr}(M[2][3]) = 1000 + 52 = 1052$."],
    "Row-major multiplies the row index by the number of *columns* $C$, never the number of rows $R$."),
 ex("Switch fall-through",
    r"What is printed for `int x = 2; switch(x) { case 1: printf(\"A\"); case 2: printf(\"B\"); case 3: printf(\"C\"); break; default: printf(\"D\"); }`?",
    [r"`x == 2` jumps straight to `case 2` and prints `B`.",
     r"There is no `break` after `case 2`, so execution falls through into `case 3` and prints `C`.",
     r"`break` in `case 3` exits the `switch`, skipping `default`. Output: `BC`."],
    "A `switch` label is only an entry point, not a wall — `break` builds the wall."),
]

replace(P, "3.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing `=` (assignment) with `==` (equality).** `if (x = 0)` assigns `0` to `x` and is always false; `if (x = 5)` is always true.",
  r"**Forgetting `'\\0'` in string buffer sizing.** A 5-letter word needs `char s[6]`, and `sizeof(\"hello\")` is $6$ while `strlen(\"hello\")` is $5$.",
  r"**Assuming `sizeof(x++)` increments `x`.** `sizeof` inspects the type at compile time without evaluating its operand.",
  r"**Missing `break` in `switch` cases** or forgetting `&` before scalar variables in `scanf`.",
 ],
 bigPicture=r"C gives you a transparent window onto the machine: variables are typed boxes in RAM, expressions compile to a handful of CPU instructions, functions push and pop stack frames, and strings are just byte arrays ending in zero. Mastering this mental model makes output-tracing questions effortless and prepares you directly for pointers and C++.",
 keyPoints=[
  r"Build pipeline: Preprocessor → Compiler → Assembler → Linker; ANSI C89 has $32$ keywords.",
  r"Unsigned shifts: $x \ll n = x\cdot 2^n$, $x \gg n = \lfloor x/2^n \rfloor$; `&&` and `||` short-circuit.",
  r"Memory segments: Text, Data, BSS (zeroed), Heap (up), Stack (down); local `static` initializes once.",
  r"C passes arguments by value; arrays decay to pointers; row-major 2D address is $\text{Base} + (iC+j)\cdot\text{sizeof}(T)$.",
  r"Strings end with `'\\0'`: `sizeof(\"abc\") = 4`, `strlen(\"abc\") = 3`.",
 ])

# ============================ 3.2 Pointers, structure and data files in C ============================
S = [
 sec("Pointers: addresses as first-class values", [
  r"Every variable occupies one or more numbered bytes in RAM. A **pointer** is simply a variable whose value is the memory address of another object. Two unary operators bridge values and addresses: `&x` (**address-of**) yields the address of `x`, while `*p` (**dereference/indirection**) reads or writes the object stored at address `p`.",
  r"Because every address on a given CPU has the same width, **all data pointers have the same size** regardless of what they point to: $4$ bytes on a 32-bit machine and $8$ bytes on a 64-bit machine (`sizeof(char*) == sizeof(double*)`). The pointed-to type (`int*` vs `double*`) tells the compiler two crucial things: how many bytes to read on `*p`, and how far to step during **pointer arithmetic**:",
  r"$$\text{byte\_addr}(p + n) = \text{byte\_addr}(p) + n \times \text{sizeof}(*p) \tag{3.4}$$",
  r"Subtracting two pointers into the same array (`q - p`) returns the number of *elements* between them, not bytes. Notice that array indexing is literally defined in terms of pointer arithmetic: `a[i]` is identical to `*(a + i)` (and even `i[a]`).",
  r"**Special pointer categories.** A **NULL pointer** (`NULL` / `0`) explicitly points to nothing and must never be dereferenced. A **void pointer** (`void*`) is a generic address (returned by `malloc`) that cannot be dereferenced or incremented until cast to a concrete pointer type. A **dangling pointer** points to freed or out-of-scope memory (e.g., returning `&local_var`); a **wild pointer** is an uninitialized pointer holding garbage. **Function pointers** (e.g., `int (*fp)(int, int) = add;`) hold the address of executable code and enable callbacks such as `qsort`.",
 ], code=code("c", "Pass-by-address swap and dynamic array on the heap", """
void swap(int *a, int *b) {
    int tmp = *a; *a = *b; *b = tmp;
}
int *arr = (int *)calloc(5, sizeof(int)); // 5 zero-initialized ints on heap
if (arr != NULL) {
    arr[2] = 42;                          // same as *(arr + 2) = 42
    free(arr);
    arr = NULL;                           // prevents dangling pointer
}
""")),

 sec("Dynamic memory management on the heap", [
  r"Stack arrays must have sizes known when the frame is created and disappear when the function returns. `<stdlib.h>` provides four functions to manage **heap** memory whose size and lifetime you control explicitly: `malloc(bytes)` allocates uninitialized bytes; `calloc(n, size)` allocates `n * size` bytes and zeroes them all; `realloc(ptr, new_bytes)` resizes an existing block (moving it if necessary); and `free(ptr)` returns the block to the allocator.",
  r"Every `malloc`/`calloc` must be paired with exactly one `free`. Losing the last pointer to an allocated block causes a **memory leak**; calling `free` twice on the same address (**double free**) or writing past the allocated size corrupts the heap.",
 ]),

 sec("Structures, alignment padding and unions", [
  r"An array groups elements of the *same* type; a `struct` bundles heterogeneous fields under one name. Access members with the dot operator (`s.x`) on a struct variable, or the arrow operator (`p->x`, shorthand for `(*p).x`) through a struct pointer. **Self-referential structures** (a `struct Node` containing `struct Node *next;`) are the foundation of linked lists and trees.",
  r"CPUs fetch multi-byte words fastest when they sit at addresses divisible by their size (**alignment**). Therefore the compiler inserts invisible **padding bytes** between members and at the end of a `struct` so each member aligns naturally and arrays of structs stay aligned. As a result:",
  r"$$\text{sizeof}(\text{struct}) \ge \sum_i \text{sizeof}(\text{member}_i), \qquad \text{sizeof}(\text{union}) = \max_i \text{sizeof}(\text{member}_i) \tag{3.5}$$",
  r"A `union` looks syntactically like a `struct`, but all its members **start at the exact same base address** and overlap in memory. Only one member holds a valid value at any instant — writing to one overwrites the others. Unions save memory for mutually exclusive variants (tagged unions) and let systems code inspect raw bytes of a word. `typedef` creates a convenient type alias (e.g., `typedef struct Node Node;`), and **bit-fields** (`unsigned flag : 1;`) pack sub-byte hardware register flags.",
 ], diagram="pointer_struct"),

 sec("Text vs binary file streams", [
  r"RAM is volatile; files persist on disk. C represents an open file with a `FILE *` handle from `<stdio.h>`, opened via `fopen(filename, mode)` (returns `NULL` on failure) and closed via `fclose(fp)` (which flushes buffered data and releases OS descriptors).",
  r"In **text mode** (`\"r\"`, `\"w\"`, `\"a\"`, `\"r+\"`, `\"w+\"`, `\"a+\"`), data is stored as human-readable ASCII characters (`fprintf`/`fscanf`, `fgetc`/`fputc`, `fgets`/`fputs`) and newline translation may occur (`\\n` ↔ `\\r\\n` on Windows). In **binary mode** (`\"rb\"`, `\"wb\"`, `\"ab\"`, `\"rb+\"`), raw memory bytes are transferred verbatim using `fread(buf, size, count, fp)` and `fwrite(buf, size, count, fp)`. Binary files are compact, exact for floating-point numbers, and ideal for writing fixed-size `struct` records directly.",
 ], table=tab("Essential fopen() modes", ["Mode", "Meaning", "If file exists", "If file missing"], [
   ["`\"r\"` / `\"rb\"`", "Read only", "Opens at start", "Returns `NULL`"],
   ["`\"w\"` / `\"wb\"`", "Write only", "**Truncates to 0 bytes**", "Creates new file"],
   ["`\"a\"` / `\"ab\"`", "Append only", "Writes always at EOF", "Creates new file"],
   ["`\"r+\"`", "Read + write", "Opens at start (keeps data)", "Returns `NULL`"],
   ["`\"w+\"`", "Read + write", "Truncates to 0 bytes", "Creates new file"],
 ])),

 sec("Random file positioning and non-local jumps", [
  r"Sequential reading visits every byte from start to finish. For fixed-size records, C supports **random access** via the file position indicator: `fseek(fp, offset, origin)` moves the cursor relative to `SEEK_SET` ($0$, beginning of file), `SEEK_CUR` ($1$, current position), or `SEEK_END` ($2$, end of file). `ftell(fp)` returns the current byte offset from the start; `rewind(fp)` resets the cursor to $0$ and clears the error flag. To jump directly to record index $k$ (0-based) of size $S$ bytes:",
  r"$$\text{byte\_offset}(k) = k \times S \implies \texttt{fseek(fp, k * sizeof(Rec), SEEK\_SET)} \tag{3.6}$$",
  r"Note `feof(fp)` becomes true only *after* a read attempts to go past end-of-file — never write `while (!feof(fp))` as a loop condition; instead check the return value of `fscanf`/`fgets`/`fread` directly.",
  r"**Non-local jumps (`<setjmp.h>`).** Normal `goto` can only jump within the same function. For error recovery across deeply nested C calls, `setjmp(jmp_buf env)` saves the current CPU registers and stack pointer and returns $0$. Later, `longjmp(env, val)` unwinds the stack straight back to `setjmp`, making `setjmp` appear to return `val` (if `val == 0`, `longjmp` forces `setjmp` to return $1$ so the caller can distinguish a jump from the initial save).",
 ]),
]

EX = [
 ex("Pointer arithmetic and array decay",
    r"Given `int a[] = {10, 20, 30, 40}; int *p = a + 1;` with `a` at address $2000$ and `sizeof(int) = 4`, find `p`, `*p`, `*(p + 2)`, and `(&a[3]) - p`.",
    [r"`p = a + 1` adds $1 \times 4 = 4$ bytes → `p` holds address $2004$, so `*p = 20`.",
     r"`*(p + 2)` accesses `a[3]`, which is $40$.",
     r"`(&a[3]) - p` is element difference $3 - 1 = 2$ (not $8$ bytes)."],
    "Pointer + integer scales by `sizeof(*p)`; pointer − pointer divides the byte difference by `sizeof(*p)`."),
 ex("Struct size with alignment padding",
    r"Compute `sizeof(struct A)` and `sizeof(struct B)` on a 32-bit aligned system (`char` = 1 B, `int` = 4 B): `struct A { char c1; int x; char c2; };` vs `struct B { int x; char c1; char c2; };`.",
    [r"In `struct A`: `c1` at $+0$, $3$ bytes padding ($+1..+3$), `x` at $+4..+7$, `c2` at $+8$, plus $3$ bytes tail padding so total size is a multiple of $4$ → `sizeof(struct A) = 12` B.",
     r"In `struct B`: `x` at $+0..+3$, `c1` at $+4$, `c2` at $+5$, plus $2$ bytes tail padding → `sizeof(struct B) = 8` B."],
    "Ordering struct members from largest alignment to smallest minimizes wasted padding."),
 ex("Union memory overlap",
    r"For `union U { int x; char c; } u; u.x = 0x12345678;` on a little-endian machine, what is `u.c` (in hex)?",
    [r"In a `union`, `u.c` shares the lowest byte address of `u.x`.",
     r"Little-endian stores the least significant byte (`0x78`) at the lowest address.",
     r"Therefore `u.c` reads `0x78` (and `sizeof(u) == sizeof(int) == 4` B)."],
    "Unions share one address; writing one member reinterprets the bytes of all others."),
 ex("Random access to the 5th record",
    r"A binary file stores `struct Student` records of $40$ bytes each. Write the `fseek` call to read the 5th student (1-based) and find `ftell(fp)` right after reading it.",
    [r"The 5th student is at 0-based index $k = 4$, so byte offset $= 4 \times 40 = 160$.",
     r"Call `fseek(fp, 4 * sizeof(struct Student), SEEK_SET);` then `fread(&s, sizeof s, 1, fp);`.",
     r"After reading $40$ bytes, the cursor is at $160 + 40 = 200$, so `ftell(fp)` returns $200$."],
    r"0-based indexing: the $n$-th record starts at $(n-1) \times \text{record\_size}$."),
]

replace(P, "3.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Thinking `sizeof(double*) > sizeof(char*)`.** All data pointers have the same size ($4$ B on 32-bit, $8$ B on 64-bit).",
  r"**Returning the address of a local variable.** Its stack frame vanishes on return, leaving a dangling pointer.",
  r"**Summing member sizes naively for `sizeof(struct)`.** Always account for alignment padding between members and tail padding.",
  r"**Using `while (!feof(fp))` to read a file.** It reads the last item twice; check the return value of `fread`/`fgets`/`fscanf` instead.",
 ],
 bigPicture=r"Pointers are what make C a systems language: they let you manipulate memory directly, build dynamic data structures on the heap, and pass large aggregates without copying. Structs and unions shape raw memory into meaningful records, and `<stdio.h>` file streams carry those records cleanly to and from persistent storage.",
 keyPoints=[
  r"Pointer arithmetic scales by `sizeof(*p)`; `a[i] == *(a+i)`; `p->m == (*p).m`.",
  r"`malloc` is uninitialized, `calloc` zeroes memory, `realloc` resizes, `free` releases (set `p = NULL` after).",
  r"`sizeof(struct) >= sum` (alignment padding); `sizeof(union) == max` (overlapping members).",
  r"`fseek` origins: `SEEK_SET` ($0$), `SEEK_CUR` ($1$), `SEEK_END` ($2$); `ftell` reports byte offset; `rewind` resets to $0$.",
  r"`setjmp` returns $0$ initially; `longjmp(env, 0)` forces `setjmp` to return $1$.",
 ])

# ============================ 3.3 C++ language constructs with objects and classes ============================
S = [
 sec("How C++ upgrades C: namespaces, references, overloading and inline", [
  r"C++ builds directly on C while adding zero-overhead abstractions for large programs. **Namespaces** (`namespace ns { ... }`, `std::cout`) partition the global identifier space so libraries do not collide. **References** (`int &r = x;`) create an *alias* for an existing variable: unlike a pointer, a reference must be initialized on declaration, cannot be reseated to another object, and cannot be `NULL` (making pass-by-reference cleaner and safer than raw pointers).",
  r"**Function overloading** lets multiple functions share the same name as long as their parameter lists differ in number, type, or order — the compiler resolves the call at compile time via *name mangling* (return type alone **cannot** distinguish overloads). **Default arguments** (`void f(int a, int b = 10, int c = 20);`) must be supplied strictly from right to left. **`inline` functions** request the compiler to substitute the function body at the call site to avoid call overhead while preserving full type checking (unlike `#define` macros, which suffer from double-evaluation bugs such as `SQUARE(x++)`).",
 ], table=tab("Reference vs Pointer in C++", ["Property", "Reference (`T&`)", "Pointer (`T*`)"], [
   ["Must initialize at declaration?", "Yes", "No (though good practice)"],
   ["Can be `nullptr`?", "No", "Yes"],
   ["Can be reassigned to another object?", "No (fixed alias)", "Yes"],
   ["Pointer arithmetic allowed?", "No", "Yes"],
   ["Syntax to access value", "Direct (`r`)", "Dereference (`*p`)"],
 ])),

 sec("Classes, encapsulation, access specifiers and friendship", [
  r"A **class** binds data (attributes) and the functions that operate on it (methods) into a single user-defined type, enforcing **encapsulation** — hiding internal representation behind a controlled public interface. C++ has three access specifiers: `public` (accessible anywhere), `private` (accessible only to member functions and friends of this class), and `protected` (accessible to members, friends, and derived classes).",
  r"The **only** technical difference between `class` and `struct` in C++ is default access (and default inheritance): a `class` defaults to `private`, whereas a `struct` defaults to `public`:",
  r"$$\text{default access: } \texttt{class} \to \texttt{private}, \qquad \texttt{struct} \to \texttt{public} \tag{3.7}$$",
  r"A `friend` function or `friend` class is explicitly granted access to a class's `private` and `protected` members (useful for binary operators like `operator<<`). Crucially, friendship is **not symmetric** (if `A` befriends `B`, `B` does not automatically befriend `A`), **not transitive** (`A` friend of `B` and `B` friend of `C` does not make `A` friend of `C`), and **not inherited** by derived classes.",
 ]),

 sec("Object lifecycle: constructors, destructors and RAII", [
  r"An object's lifetime is bracketed by two special member functions with the same name as the class and **no return type** (not even `void`). A **constructor** initializes the object the moment it is created; a **destructor** (`~ClassName()`) cleans up resources the moment the object leaves scope or is deleted. Binding resource acquisition to construction and release to destruction is called **RAII (Resource Acquisition Is Initialization)** — C++'s cornerstone for leak-free memory, file handles, and mutexes.",
  r"There are four key constructor forms: **default** (`Box()`), **parameterized** (`Box(int w, int h)`), **copy constructor** (`Box(const Box &other)` — must take its parameter by `const` reference, otherwise passing by value would trigger infinite copy recursion!), and **converting constructor** (a single-argument constructor; mark it `explicit` to block unintended implicit conversions). Always prefer **member initializer lists** (`Box(int w) : width(w) {}`) — they are *mandatory* for `const` members, reference members, and base/member objects lacking a default constructor.",
  r"If a class manages raw heap memory, the default compiler-generated copy constructor performs a **shallow copy** (copying only the pointer address, causing double-free on destruction). You must write a **deep copy** constructor, copy assignment operator, and destructor (**Rule of Three**). Constructors cannot be `virtual`, `static`, or `const`; destructors take no parameters, cannot be overloaded, and *can* be `virtual`.",
 ], code=code("cpp", "RAII class with initializer list, deep copy, and destructor", """
class Buffer {
    int *data;
    int n;
public:
    explicit Buffer(int size) : data(new int[size]()), n(size) {}
    Buffer(const Buffer &o) : data(new int[o.n]), n(o.n) {   // deep copy
        for (int i = 0; i < n; ++i) data[i] = o.data[i];
    }
    ~Buffer() { delete[] data; }                              // automatic cleanup
};
""")),

 sec("Dynamic memory in C++: new/delete vs malloc/free", [
  r"While C's `malloc`/`free` still exist in C++, they only allocate raw bytes and **never call constructors or destructors**. C++ introduces the `new` and `delete` operators, which are type-safe, require no cast, automatically compute `sizeof(T)`, throw `std::bad_alloc` on failure (instead of returning `NULL`), and invoke constructors/destructors.",
  r"Array allocations **must** match array deallocations: `new T` pairs with `delete p`, whereas `new T[n]` pairs with `delete[] p`. Mixing `new[]` with plain `delete` causes undefined behaviour and skips destructors for elements $1 \dots n-1$.",
 ], table=tab("new/delete vs malloc/free", ["Feature", "`new` / `delete`", "`malloc` / `free`"], [
   ["Kind", "C++ operators (overloadable)", "C library functions (`<cstdlib>`)"],
   ["Calls ctor / dtor?", "**Yes**", "No (raw bytes only)"],
   ["Return type", "Typed pointer `T*` (no cast)", "`void*` (cast required in C++)"],
   ["Failure behaviour", "Throws `std::bad_alloc`", "Returns `NULL`"],
   ["Array syntax", "`new T[n]` / `delete[] p`", "`malloc(n * sizeof(T))` / `free(p)`"],
 ])),

 sec("The hidden this pointer, static members and const correctness", [
  r"Member functions are stored **once** in the Text segment and shared by all objects of the class. How does `b1.area()` know it is reading `b1`'s fields rather than `b2`'s? The compiler secretly passes an extra argument: `this`, a constant pointer (`ClassName * const this`) holding the invoking object's address. Inside a `const` member function (`int area() const`), `this` becomes `const ClassName * const`, promising not to modify any non-`mutable` data member; only `const` member functions may be called on a `const` object.",
  r"A **`static` data member** belongs to the *class as a whole*, not to any individual object (shared by all instances, and must be defined outside the class in C++98/11 unless `inline`). A **`static` member function** can be called without an object (`ClassName::count()`), has **no `this` pointer**, and therefore can directly access only `static` members of the class.",
 ]),
]

EX = [
 ex("Why copy constructor must take a reference",
    r"Why is `Box(Box other)` a compile error in C++?",
    [r"To call `Box(Box other)` by value, the compiler would have to copy the argument into `other`.",
     r"Copying a `Box` invokes the copy constructor itself — leading to infinite recursion.",
     r"Using `Box(const Box &other)` passes an alias without copying, breaking the recursion and allowing `const`/temporary objects to bind."],
    "Copy constructor signature is always `T(const T&)`, never `T(T)`."),
 ex("Constructor/destructor execution order for local objects",
    r"Inside a block `{ A x(1); A y(2); }`, in what order are constructors and destructors called?",
    [r"Constructors run in order of declaration: `x(1)`, then `y(2)`.",
     r"Local objects live on the stack (LIFO), so destructors run in **reverse** order at `}`: `~y()`, then `~x()`."],
    "Destruction is always the exact mirror image of construction."),
 ex("Static member shared across objects",
    r"If `class Item { static int n; public: Item() { ++n; } static int get() { return n; } }; int Item::n = 0;`, what does `Item a, b, c; cout << Item::get();` print?",
    [r"`n` is shared by all `Item` objects and starts at $0$.",
     r"Constructing `a`, `b`, `c` increments the same `Item::n` three times → prints `3`.",
     r"Note `sizeof(Item)` does **not** include `n` (an empty class has `sizeof == 1` so distinct objects have distinct addresses)."],
    "Static data members live in static storage, outside every object's `sizeof`."),
 ex("Valid vs invalid default arguments",
    r"Which declaration is legal: (a) `int f(int a = 1, int b, int c = 3);` or (b) `int f(int a, int b = 2, int c = 3);`?",
    [r"Default arguments must be contiguous from the rightmost parameter.",
     r"(a) leaves `b` without a default to the left of `c = 3` → compile error.",
     r"(b) is legal: `f(5)` calls `f(5, 2, 3)` and `f(5, 6)` calls `f(5, 6, 3)`."],
    "Always pack default arguments strictly on the right."),
]

replace(P, "3.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using `delete p` instead of `delete[] p`** on an array allocated with `new T[n]`.",
  r"**Trying to overload functions solely by return type** (`int f()` vs `double f()` is illegal).",
  r"**Assuming friendship is symmetric or inherited.** Friendship is one-way, non-transitive, and not passed to subclasses.",
  r"**Forgetting initializer lists for `const` or reference members.** Assigning them inside the constructor body fails to compile.",
 ],
 bigPicture=r"C++ transforms C's loose structs and manual `init`/`cleanup` functions into self-managing objects. Access specifiers guard invariants, constructors and destructors automate resource lifetimes via RAII, `this` connects shared methods to individual instances, and `const`/`static` make intent explicit to both reader and compiler.",
 keyPoints=[
  r"Default access: `class` → `private`, `struct` → `public`; references must be initialized and cannot be reseated or null.",
  r"Function overloading matches parameter types/count (not return type); default arguments go right-to-left.",
  r"Friendship is NOT symmetric, NOT transitive, and NOT inherited.",
  r"`new`/`delete` call constructors/destructors and throw `bad_alloc`; pair `new[]` with `delete[]`.",
  r"`static` member functions have no `this` pointer; `const` member functions promise not to mutate object state.",
 ])
