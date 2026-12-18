import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch03.json"


def code(lang, caption, snippet):
    return {"language": lang, "caption": caption, "snippet": snippet.strip("\n")}


# ============================ 3.4 Features of OOP ============================
S = [
 sec("Operator overloading: natural notation for user-defined types", [
  r"When you write a `Complex` or `Matrix` class, `c3 = c1 + c2` is far clearer than `c3 = c1.add(c2)`. **Operator overloading** lets you define what C++'s built-in operators do on user-defined types by writing a function named `operator@` (e.g., `operator+`). It is pure **compile-time polymorphism** (syntactic sugar for a function call) — you cannot invent new operator symbols, cannot change precedence or associativity, cannot change arity (unary stays unary, binary stays binary), and cannot change how operators behave on built-in types like `int`.",
  r"Five C++ operators **cannot be overloaded** under any circumstances (memorize these — they are a staple NEC question):",
  r"$$\text{Non-overloadable: } \texttt{::} \text{ (scope)},\; \texttt{.} \text{ (member)},\; \texttt{.*} \text{ (ptr-to-member)},\; \texttt{?:} \text{ (ternary)},\; \texttt{sizeof} \tag{3.8}$$",
  r"Four operators (`=`, `[]`, `()`, `->`) **must** be overloaded as non-static member functions. Stream operators (`<<`, `>>`) must be **non-member (usually `friend`) functions** because their left-hand operand is `std::ostream`/`std::istream`, not your class. For unary `++` and `--`, C++ distinguishes **prefix** from **postfix** using a dummy `int` parameter: `T& operator++()` is prefix (`++x`, returns updated reference), while `T operator++(int)` is postfix (`x++`, saves old copy, increments, returns old copy).",
 ], code=code("cpp", "Complex addition, prefix/postfix ++, and stream output", """
class Complex {
    double re, im;
public:
    Complex(double r = 0, double i = 0) : re(r), im(i) {}
    Complex operator+(const Complex &o) const { return {re + o.re, im + o.im}; }
    Complex& operator++()    { ++re; return *this; }              // prefix ++c
    Complex  operator++(int) { Complex old(*this); ++re; return old; } // postfix c++
    friend std::ostream& operator<<(std::ostream &os, const Complex &c) {
        return os << c.re << "+" << c.im << "i";
    }
};
""")),

 sec("User-defined type conversions", [
  r"C++ supports three conversion directions involving classes. **Basic-to-class** is handled by a single-argument **converting constructor** (e.g., `Meter(double m)` lets `Meter d = 5.0;` work; add `explicit` to forbid accidental implicit conversions). **Class-to-basic** is handled by a **conversion operator** (`operator double() const { return val; }`) — notice it has *no* return type written before `operator` and takes no arguments. **Class-to-class** can be implemented either as a converting constructor in the *destination* class or a conversion operator in the *source* class (never both simultaneously, or the compiler reports ambiguity).",
 ]),

 sec("Inheritance hierarchies and access modes", [
  r"**Inheritance** builds an *is-a* relationship: a **derived** (child) class inherits members from one or more **base** (parent) classes and extends or specializes them. C++ supports five inheritance topologies: **single** (`B : A`), **multilevel** (`C : B : A`), **multiple** (`C : A, B`), **hierarchical** (`B : A` and `C : A`), and **hybrid** (a combination of the above).",
  r"Base-class `private` members are *inherited in memory* (they still exist inside the derived object) but are **never directly accessible** by derived-class methods. How `public` and `protected` base members appear in the derived class depends on the inheritance mode (`class D : public/protected/private B`):",
 ], table=tab("Effect of inheritance mode on base members", ["Base member access", "`public` inheritance", "`protected` inheritance", "`private` inheritance"], [
   ["`public`", "`public`", "`protected`", "`private`"],
   ["`protected`", "`protected`", "`protected`", "`private`"],
   ["`private`", "Inaccessible", "Inaccessible", "Inaccessible"],
 ])),

 sec("The diamond problem, virtual base classes and construction order", [
  r"In hybrid inheritance, suppose `B` and `C` both inherit from `A`, and `D` inherits from both `B` and `C` — forming a **diamond**. By default, `D` contains **two separate `A` subobjects** (one via `B`, one via `C`), so writing `d.x` is a compile-time ambiguity error (`B::x` vs `C::x`) and wastes memory.",
  r"The cure is **virtual inheritance**: declare the *intermediate* classes as `class B : virtual public A` and `class C : virtual public A` (putting `virtual` on `D` does nothing). Now `B` and `C` share a **single** `A` subobject inside `D`, eliminating ambiguity.",
  r"**Construction and destruction order** is strictly deterministic in C++:",
  r"$$\text{Construction: } \text{Virtual bases} \to \text{Direct bases (L→R)} \to \text{Members (decl. order)} \to \text{Derived body} \tag{3.9}$$",
  r"Destruction always runs in the **exact reverse** order (`Derived` → members → direct bases → virtual bases). In a virtual diamond, the *most-derived* class (`D`) is directly responsible for calling the virtual base `A`'s constructor; `B` and `C`'s initializer calls to `A` are skipped when constructing a `D`.",
 ], diagram="diamond", code=code("cpp", "Solving the diamond problem with virtual base classes", """
class A { public: int x = 10; };
class B : virtual public A {};   // virtual on intermediate classes
class C : virtual public A {};
class D : public B, public C {}; // D has only ONE A::x — d.x is unambiguous!
""")),
]

EX = [
 ex("Member vs friend binary operator argument count",
    r"How many parameters does binary `operator+` take when written (a) as a member function of `Vec` and (b) as a non-member `friend` function?",
    [r"(a) As a member function: **1 explicit parameter** (`Vec operator+(const Vec &rhs) const`), because the left-hand operand is passed implicitly via `this`.",
     r"(b) As a `friend` (non-member): **2 explicit parameters** (`Vec operator+(const Vec &lhs, const Vec &rhs)`), because there is no `this` pointer.",
     r"Similarly, unary `-` takes **0** parameters as a member and **1** as a `friend`."],
    "A member function always hides the left-hand operand inside `this`, reducing explicit parameters by 1."),
 ex("Why `2 + c` needs a non-member operator+",
    r"If `Complex` defines `Complex(double r = 0, double i = 0)` and member `Complex operator+(const Complex &o)`, why does `c + 2` compile while `2 + c` fails?",
    [r"`c + 2` calls `c.operator+(Complex(2))` — the compiler implicitly converts the right operand `2` using the converting constructor.",
     r"`2 + c` tries to call `2.operator+(c)`, which fails because `2` is a built-in `int`, not a `Complex` object.",
     r"Making `operator+(const Complex&, const Complex&)` a non-member `friend` allows implicit conversion on *both* operands, so both `c + 2` and `2 + c` work."],
    "Symmetric binary operators (`+`, `*`, `==`) are best written as non-member functions."),
 ex("Diamond construction and destruction order",
    r"Given `class B : virtual public A`, `class C : virtual public A`, `class D : public B, public C`, trace the constructor and destructor order for `D obj;`.",
    [r"Step 1 (virtual base): `A()` runs first — and only once.",
     r"Step 2 (direct bases left-to-right): `B()`, then `C()`.",
     r"Step 3 (derived): `D()`.",
     r"Destruction reverses everything: `~D()`, `~C()`, `~B()`, `~A()`."],
    "Virtual bases are constructed first (once), then non-virtual bases left-to-right, then derived."),
]

replace(P, "3.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Putting `virtual` on `D` instead of `B` and `C`** in diamond inheritance — `virtual` must qualify the inheritance of `A` in `B` and `C`.",
  r"**Forgetting the dummy `int` in postfix `operator++(int)`** or returning a reference to a local temporary `old`.",
  r"**Trying to overload `::`, `.`, `.*`, `?:`, or `sizeof`** — C++ forbids overloading all five.",
  r"**Assuming `private` base members are not inside derived objects.** They are present in memory (contributing to `sizeof(Derived)`), just not directly accessible by name.",
 ],
 bigPicture=r"OOP in C++ is about making user-defined types behave like first-class citizens of the language. Operator overloading and type conversions let objects participate in algebraic expressions; inheritance factors shared structure into hierarchies; and virtual base classes keep multiple-inheritance diamonds clean and unambiguous.",
 keyPoints=[
  r"Non-overloadable operators: `::`, `.`, `.*`, `?:`, `sizeof`; `=`, `[]`, `()`, `->` must be member functions.",
  r"Prefix `++` is `operator++()`; postfix `++` is `operator++(int)` with a dummy `int`.",
  r"Inheritance access modes can only *restrict* (never widen) base access; base `private` is always inaccessible.",
  r"Diamond problem is resolved with `virtual` on intermediate bases (`B`, `C`), giving one shared `A`.",
  r"Construction order: virtual bases → direct bases (L→R) → members → derived; destruction is exact reverse.",
 ])

# ============================ 3.5 Pure virtual function and file handling ============================
S = [
 sec("Static vs dynamic binding: under the hood with vtable and vptr", [
  r"When a `Base*` pointer holds the address of a `Derived` object (`Base *p = new Derived();`), which function runs when you call `p->draw()`? Without `virtual`, C++ uses **static (early) binding**: the compiler looks solely at the *pointer's declared type* (`Base*`) and hard-codes a call to `Base::draw()`. Marking `draw()` as **`virtual`** in `Base` enables **dynamic (late) binding**: the call dispatches to the *actual runtime object's* override (`Derived::draw()`).",
  r"How does C++ achieve runtime polymorphism with minimal overhead? For every class that declares or inherits at least one `virtual` function, the compiler generates a static table of function pointers called the **vtable** (one per *class*, in read-only memory). Every object of that class carries a hidden pointer called the **vptr** (one per *object*, adding one pointer's worth of bytes to `sizeof(Obj)`), initialized by the constructor to point to its class's vtable. Calling `p->draw()` compiles to an indirect call through `p->vptr[slot]` — a single extra pointer dereference at runtime.",
  r"**Virtual destructors are mandatory in polymorphic bases.** If you execute `delete p;` where `p` is a `Base*` pointing to a `Derived` object and `~Base()` is *not* virtual, static binding runs only `~Base()` and skips `~Derived()`, leaking any resources `Derived` owns. Making `virtual ~Base() = default;` ensures `~Derived()` runs first, followed by `~Base()`. Conversely, calling a `virtual` function *inside* a constructor or destructor never dispatches to a derived override because the derived subobject does not exist yet (or is already destroyed).",
 ], diagram="vtable"),

 sec("Pure virtual functions and abstract classes", [
  r"Often a base class represents a general concept like `Shape` that has no sensible default `area()` implementation — every concrete subclass *must* supply its own. Setting a virtual function to `= 0` makes it a **pure virtual function**:",
  r"$$\texttt{virtual double area() const = 0;} \tag{3.10}$$",
  r"Any class with at least one pure virtual function is an **abstract class** (and one with *only* pure virtual functions and no data acts as an **interface**). You **cannot instantiate** an abstract class directly (`Shape s;` is a compile error), nor pass/return it by value, because its vtable has an unfilled slot. However, you **can** declare pointers and references to it (`Shape *p = new Circle(5);`) to drive polymorphic collections. Any derived class that fails to override *all* inherited pure virtual functions remains abstract itself.",
 ], code=code("cpp", "Abstract base class with pure virtual function and virtual destructor", """
class Shape {
public:
    virtual double area() const = 0;   // pure virtual -> Shape is abstract
    virtual ~Shape() = default;        // virtual destructor prevents leaks
};
class Circle : public Shape {
    double r;
public:
    explicit Circle(double r) : r(r) {}
    double area() const override { return 3.14159 * r * r; }
};
""")),

 sec("Object-oriented file streams in <fstream>", [
  r"C++ replaces C's `FILE*` with a type-safe stream hierarchy rooted at `ios_base` → `ios` → `istream`/`ostream` → `iostream`. The `<fstream>` header provides three file stream classes: **`ifstream`** (input/reading, default mode `ios::in`), **`ofstream`** (output/writing, default mode `ios::out | ios::trunc`), and **`fstream`** (bidirectional read/write, requires explicit mode flags). Because file streams follow RAII, their destructor automatically flushes and closes the file when the stream leaves scope.",
  r"Modes are combined with bitwise OR (`|`), e.g. `fstream f(\"data.bin\", ios::in | ios::out | ios::binary);`. For binary object I/O, use `f.write(reinterpret_cast<const char*>(&obj), sizeof(obj))` and `f.read(reinterpret_cast<char*>(&obj), sizeof(obj))` — note that only trivially copyable (POD) objects without raw pointers or vtables should be serialized this way.",
 ], table=tab("C++ <fstream> open mode flags", ["Flag", "Meaning"], [
   ["`ios::in`", "Open for reading (default for `ifstream`)"],
   ["`ios::out`", "Open for writing (default for `ofstream`)"],
   ["`ios::binary`", "Binary mode — no newline translation"],
   ["`ios::trunc`", "Discard existing contents if file exists"],
   ["`ios::app`", "**Every** write is forced to the end of the file"],
   ["`ios::ate`", "Seek to end *at open*, but subsequent seeks anywhere are allowed"],
 ])),

 sec("Dual file pointers, stream state flags and manipulators", [
  r"Unlike C's single cursor, C++ file streams conceptually maintain two positions: a **get pointer** (for reading) and a **put pointer** (for writing), moved and queried with `seekg`/`tellg` and `seekp`/`tellp` using origins `ios::beg`, `ios::cur`, and `ios::end`.",
  r"Every stream tracks four error-state bits in `ios::iostate`: `goodbit` (all OK, `good()`), `eofbit` (end-of-file reached, `eof()`), `failbit` (format/logical failure, e.g., reading `\"abc\"` into an `int`, `fail()`), and `badbit` (irrecoverable hardware/OS I/O error, `bad()`). Once `eofbit` or `failbit` is set, all further operations on that stream are silently ignored until you call `stream.clear()`.",
  r"**Manipulators** (`<iomanip>`) format output cleanly: `setw(n)` sets field width (applies to the **next** item only!), whereas `setfill(c)`, `setprecision(n)`, `fixed`, `scientific`, `left`, `right`, `hex`, `oct`, `dec`, and `boolalpha` remain **sticky** until changed. `endl` inserts `'\\n'` *and* flushes the buffer; `'\\n'` alone is faster when flushing is unnecessary.",
 ]),
]

EX = [
 ex("Static vs dynamic binding output trace",
    r"Given `class B { public: void f(){ cout<<1; } virtual void g(){ cout<<2; } }; class D : public B { public: void f(){ cout<<3; } void g(){ cout<<4; } };`, what does `B *p = new D(); p->f(); p->g();` print?",
    [r"`f()` is non-virtual → **static binding** uses pointer type `B*` → calls `B::f()` → prints `1`.",
     r"`g()` is `virtual` → **dynamic binding** follows `p->vptr` to `D`'s vtable → calls `D::g()` → prints `4`.",
     r"Total output: `14`."],
    "Non-virtual looks at the *pointer* type; `virtual` looks at the *actual object* type."),
 ex("Object slicing vs polymorphic reference",
    r"Why does `void show(Shape s)` fail to behave polymorphically (and fail to compile if `Shape` is abstract), whereas `void show(const Shape &s)` works?",
    [r"Passing by value copies only the `Shape` base portion into parameter `s`, **slicing** off all `Derived` data and resetting `vptr` to `Shape`'s vtable.",
     r"Passing by reference (`const Shape&`) or pointer (`const Shape*`) preserves the original `Derived` object and its `vptr`, enabling dynamic dispatch."],
    "Runtime polymorphism in C++ *only* works through pointers or references, never by value."),
 ex("ios::app vs ios::ate",
    r"A file contains `\"HELLO\"`. You open it with `ios::out | ios::in | ios::ate`, call `seekp(0, ios::beg)`, and write `\"X\"`. What does the file contain? What if you had used `ios::app` instead?",
    [r"With `ios::ate`: the cursor starts at EOF ($5$), `seekp(0)` moves it back to index $0$, and writing `\"X\"` overwrites `'H'` → `\"XELLO\"`.",
     r"With `ios::app`: every write ignores `seekp` and appends at EOF → `\"HELLOX\"`."],
    "`ate` = *at end* initially; `app` = *always append*."),
 ex("Formatting with <iomanip>",
    r"What does `cout << setfill('0') << setw(5) << 42 << \" \" << 7;` print?",
    [r"`setfill('0')` is sticky; `setw(5)` applies only to the next output (`42`), right-aligned by default → `00042`.",
     r"`setw` resets to $0$ after `42`, so `7` prints with no leading zeros → `00042 7`."],
    "Remember: `setw(n)` is the one common manipulator that is NOT sticky."),
]

replace(P, "3.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Omitting `virtual` on a polymorphic base destructor.** `delete basePtr` then skips `~Derived()`, causing resource leaks.",
  r"**Calling a virtual function inside a constructor or destructor** expecting the derived override to run — it always calls the current class's version.",
  r"**Forgetting `stream.clear()` after reaching EOF** before calling `seekg(0)` to re-read a file.",
  r"**Confusing `ios::app` and `ios::ate`** or thinking `setw()` stays active for multiple insertions.",
 ],
 bigPicture=r"Pure virtual functions let you design extensible systems around abstract interfaces — new subclasses plug in without rewriting a single line of caller code, powered under the hood by `vptr` and `vtable`. Alongside polymorphism, `<fstream>` brings RAII, type safety, and flexible stream formatting to persistent file I/O.",
 keyPoints=[
  r"Non-virtual = static (compile-time) binding; `virtual` = dynamic (runtime) binding via `vptr` → `vtable`.",
  r"Pure virtual `= 0` makes a class abstract (no direct instances, but pointers/references allowed).",
  r"Always give a polymorphic base class a `virtual` destructor; polymorphism requires pointers/references (avoid object slicing).",
  r"`ifstream`/`ofstream`/`fstream` use `seekg`/`tellg` (get) and `seekp`/`tellp` (put); `ios::app` always appends, `ios::ate` only starts at end.",
  r"Stream flags: `good`, `eof`, `fail`, `bad` — reset with `clear()`; `setw(n)` is non-sticky.",
 ])

# ============================ 3.6 Generic programming and exception handling ============================
S = [
 sec("Templates: compile-time blueprints vs preprocessor macros", [
  r"Suppose you need a `maxOf(a, b)` function or a `Stack` class for `int`, `double`, and `string`. Writing three identical copies violates DRY; using `#define MAX(a,b) ((a)>(b)?(a):(b))` skips type checking and evaluates arguments twice (`MAX(x++, y)` corrupts `x`). C++ **templates** solve both problems cleanly: you write a single parameterized blueprint, and the compiler stamps out type-safe, zero-overhead machine code for each concrete type you actually use (**template instantiation** at compile time).",
  r"Both **function templates** (where types are usually deduced from arguments) and **class templates** (where types are supplied explicitly, e.g. `Stack<int>`) use the header `template <typename T>` — inside a template parameter list, `typename` and `class` are completely interchangeable:",
  r"$$\texttt{template <typename T>} \iff \texttt{template <class T>} \tag{3.11}$$",
  r"Templates can also take **non-type parameters** (compile-time constants like `template <typename T, int N> class Array`), **default template arguments**, and **explicit specialization** (e.g., `template <> class Box<const char*>` to handle C-strings specially). Because instantiation happens at compile time, template definitions normally reside in header files.",
 ], code=code("cpp", "Function template and class template with non-type parameter", """
template <typename T>
T maxOf(const T &a, const T &b) { return (a > b) ? a : b; }

template <typename T, int N = 16>
class FixedStack {
    T buf[N]; int top = 0;
public:
    void push(const T &v) { if (top < N) buf[top++] = v; }
    T pop() { return buf[--top]; }
};
""")),

 sec("The Standard Template Library (STL) architecture", [
  r"The **STL** is C++'s showcase of generic programming. If you wrote $N$ algorithms (sort, find, reverse, …) separately for $M$ data structures (vector, list, deque, …), you would need $M \times N$ implementations. The STL decouples them via **iterators** (generalized pointers exposing `*`, `++`, `==`), cutting complexity from $M \times N$ down to $M + N$:",
  r"$$\text{STL} = \text{Containers} + \text{Iterators} + \text{Algorithms} \quad (\text{plus Functors/Lambdas}) \tag{3.12}$$",
  r"Algorithms operate on half-open iterator ranges `[first, last)` (`v.begin()`, `v.end()` where `end()` points *one past* the last element). Containers fall into three families: **sequence containers** (`vector`, `deque`, `list`, `array`), **associative containers** (balanced BSTs with $O(\log n)$ lookup: `set`, `map`, `multiset`, `multimap`, plus hash-based `unordered_map`/`unordered_set` with $O(1)$ average lookup), and **container adapters** (`stack`, `queue`, `priority_queue`).",
 ], table=tab("Key STL containers and complexities", ["Container", "Underlying structure", "Random access", "Insert/erase", "Typical use"], [
   ["`std::vector`", "Contiguous dynamic array", "$O(1)$", "$O(1)$ amort. end; $O(n)$ mid", "Default dynamic array"],
   ["`std::list`", "Doubly linked list", "$O(n)$", "$O(1)$ at iterator", "Frequent mid-insert/splice"],
   ["`std::deque`", "Chunked blocks", "$O(1)$", "$O(1)$ both ends", "Double-ended queue"],
   ["`std::map` / `set`", "Red-black tree (sorted)", "No", r"$O(\log n)$", "Sorted key-value / unique keys"],
   ["`std::unordered_map`", "Hash table", "No", "$O(1)$ avg", "Fastest key lookup"],
   ["`stack` / `queue`", "Adapter over `deque`", "No", "$O(1)$ top / ends", "LIFO / FIFO"],
 ])),

 sec("Structured exception handling: try, throw and catch", [
  r"Traditional C error handling returns magic codes (`-1`, `NULL`) that callers easily forget to check and that constructors cannot even return. C++ separates normal logic from error recovery using three keywords: wrap risky code in a **`try`** block, signal an error anywhere down the call chain with **`throw expr;`**, and handle it in a matching **`catch (Type e)`** handler.",
  r"Handlers are tested **strictly in top-to-bottom order** — no implicit conversions (like `int` → `double`) are performed when matching exceptions, except derived-to-base polymorphism. Therefore, **always catch derived exception types before base types** (and put the catch-all `catch (...)` last). Best practice: **throw by value, catch by `const` reference** (`catch (const std::exception &e)`) to avoid copying and object slicing. Inside a `catch` block, writing `throw;` with no operand **rethrows** the exact original exception.",
 ], code=code("cpp", "Try-throw-catch hierarchy with rethrow and catch-all", """
try {
    if (den == 0) throw std::runtime_error("divide by zero");
    double q = num / den;
} catch (const std::runtime_error &e) {   // derived first, by const ref
    std::cerr << e.what() << '\\n';
} catch (const std::exception &e) {       // base class second
    std::cerr << "std error: " << e.what() << '\\n';
} catch (...) {                           // catch-all MUST be last
    std::cerr << "unknown error\\n";
}
""")),

 sec("Stack unwinding, std::terminate and exception-safe RAII", [
  r"When `throw` executes, C++ walks backward up the call stack from the throw point until it finds a matching `catch` block. For **every** stack frame it exits along the way, the runtime automatically invokes the **destructors of all fully constructed local objects** in reverse order — a process called **stack unwinding**.",
  r"This is why RAII (`std::unique_ptr`, `std::vector`, `std::fstream`, `std::lock_guard`) is vital: raw `new` pointers on the stack leak during stack unwinding if `delete` sits below the throw line, whereas RAII objects clean themselves up automatically! Two fatal conditions immediately call **`std::terminate()`** (aborting the program): (1) an exception propagates out of `main` uncaught, or (2) a destructor throws an unhandled exception *while another exception is already unwinding the stack*. Hence destructors should never let exceptions escape (`noexcept`).",
 ]),
]

EX = [
 ex("Template vs macro side-effect trap",
    r"Compare `#define SQ(x) ((x)*(x))` with `template<typename T> T sq(T x){ return x*x; }` when called on `int a = 3;` as `SQ(++a)` vs `sq(++a)`.",
    [r"`SQ(++a)` expands to `((++a)*(++a))` — `a` is incremented **twice** (undefined behaviour / wrong result $25$ instead of $16$).",
     r"`sq(++a)` evaluates `++a` **once** to $4$, passes $4$ by value into `sq<int>(4)`, and cleanly returns $16$."],
    "Templates evaluate arguments once and enforce full C++ type checking."),
 ex("Catch handler ordering trap",
    r"What happens if you write `catch (const std::exception &e)` *before* `catch (const std::out_of_range &e)`?",
    [r"Because `std::out_of_range` inherits from `std::exception`, the first handler matches *every* `out_of_range` exception.",
     r"The second `catch` block becomes unreachable dead code (compilers warn about it).",
     r"Always order `catch` blocks from **most derived** to **most base**, with `catch (...)` last."],
    "Handlers are matched top-to-bottom on first match, not best match."),
 ex("Stack unwinding and raw pointer leak",
    r"In `void f() { int *p = new int[10]; std::vector<int> v(10); throw 1; delete[] p; }`, what leaks and what is freed?",
    [r"`throw 1` skips `delete[] p;` and begins stack unwinding.",
     r"`v` is a stack RAII object, so `~vector()` runs automatically and frees its internal buffer.",
     r"`p` is a raw pointer (no destructor), so its $10$-int heap block **leaks**."],
    "Manage heap memory with RAII containers or smart pointers so exceptions cannot cause leaks."),
 ex("STL decoupling arithmetic",
    r"If a library has $8$ containers and $15$ algorithms, how many separate implementations are needed without vs with the STL iterator architecture?",
    [r"Without iterators (each container implements every algorithm): $8 \times 15 = 120$ implementations.",
     r"With STL iterators (each container exposes iterators, each algorithm accepts iterators): $8 + 15 = 23$ components."],
    "Iterators are the glue that turns $M \times N$ into $M + N$."),
]

replace(P, "3.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Putting `catch (...)` or a base `catch` before a derived `catch`.** The more specific handler will never execute.",
  r"**Allowing a destructor to throw during stack unwinding.** Two active exceptions immediately call `std::terminate()`.",
  r"**Catching exceptions by value** (`catch (std::exception e)`), which slices off derived exception information — always catch by `const&`.",
  r"**Thinking templates run at runtime.** Templates are instantiated at *compile time* with zero runtime dispatch cost.",
 ],
 bigPicture=r"Generic programming lets you write algorithms and data structures once and reuse them across every type with zero runtime penalty — culminating in the STL's Containers + Iterators + Algorithms triad. Exception handling pairs with RAII and stack unwinding to make error recovery clean, structured, and leak-free.",
 keyPoints=[
  r"Templates generate type-safe code at compile time; `typename` and `class` are interchangeable in template headers.",
  r"STL = Containers + Iterators + Algorithms ($M + N$ instead of $M \times N$); ranges are half-open `[begin, end)`.",
  r"Vector = $O(1)$ random access; List = $O(1)$ mid insert; Map/Set = $O(\log n)$ sorted RB-tree; Unordered = $O(1)$ avg hash.",
  r"Order `catch` blocks derived → base → `catch (...)`; throw by value, catch by `const&`; `throw;` rethrows.",
  r"Stack unwinding invokes destructors of all local RAII objects; throwing out of a destructor during unwinding calls `std::terminate()`.",
 ])
