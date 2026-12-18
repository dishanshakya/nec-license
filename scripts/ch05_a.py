import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch05.json"


# ============================ 5.1 Introduction to computer networks and physical layer ============================
S = [
 sec("Layered architecture: OSI vs TCP/IP models", [
  r"Shipping an HTTP web page across the globe involves copper/fiber voltages, MAC framing, global IP routing, reliable byte reassembly, and application syntax. Dumping all of that into one monolithic protocol would be unmaintainable. Networks therefore use **layered abstraction**: each layer solves one narrow problem and offers a clean service to the layer above while wrapping its payload in its own header (**encapsulation** on send, **decapsulation** on receive).",
  r"The **ISO-OSI 7-layer reference model** (bottom-up: Physical, Data Link, Network, Transport, Session, Presentation, Application) is the conceptual standard; the **TCP/IP 4-layer model** (Network Access, Internet, Transport, Application) is what the real Internet runs, merging Session and Presentation into Application and Physical + Data Link into Network Access.",
 ], diagram="5.1", table=tab("OSI 7-layer reference model", ["Layer", "PDU", "Core job", "Representative protocols / devices"], [
   ["7. Application", "Message / Data", "User-facing network services", "HTTP, DNS, SMTP, FTP, SSH"],
   ["6. Presentation", "Data", "Encoding, encryption, compression", "TLS/SSL, MIME, JPEG, ASCII"],
   ["5. Session", "Data", "Dialog control, checkpoints", "RPC, NetBIOS, SIP"],
   ["4. Transport", "Segment / Datagram", "Process-to-process delivery, ports", "TCP, UDP"],
   ["3. Network", "Packet", "Logical addressing, global routing", "IPv4, IPv6, ICMP, OSPF, Router"],
   ["2. Data Link", "Frame", "Hop-to-hop framing, MAC, error check", "Ethernet (802.3), Wi-Fi (802.11), Switch"],
   ["1. Physical", "Bit", "Electrical/optical/RF signalling", "UTP, Fiber, Repeater, Hub"],
 ])),

 sec("Topologies, transmission media and Ethernet cable limits", [
  r"Physical **topologies** trade wiring cost against fault tolerance. A **bus** shares one backbone cable (cheap, single break kills network). A **ring** passes tokens/frames circularly. A **star** connects every host to a central switch (easy fault isolation, dominates LANs). A **full mesh** gives every pair of $n$ nodes a dedicated link — maximally fault-tolerant, but wiring grows quadratically:",
  r"$$L_{\text{mesh}} = \frac{n(n - 1)}{2}, \qquad \text{ports per node} = n - 1 \tag{5.1}$$",
  r"**Guided media** include **Twisted Pair (UTP/STP)** (twisting cancels electromagnetic interference; Cat5e/Cat6 supports 1–10 Gbps up to $100\text{ m}$), **Coaxial cable** (legacy 10Base5 thicknet $= 500\text{ m}$, 10Base2 thinnet $= 185\text{ m}$), and **Optical Fiber** (total internal reflection; **single-mode** carries one axial ray for tens of km at huge bandwidth; **multi-mode** uses wider core/LEDs for short campus runs). **Unguided media** span radio, microwave (line-of-sight), and infrared.",
 ]),

 sec("Network devices: collision domains vs broadcast domains", [
  r"A favourite NEC exam question tests which layer each device operates at and how it segments **collision domains** (ports that contend on the same wire) and **broadcast domains** (ports that receive Layer-2 `FF:FF:FF:FF:FF:FF` broadcasts):",
  r"A **Repeater / Hub** (Layer 1) simply regenerates raw bits out every port — all ports share **1 collision domain** and **1 broadcast domain**. A **Bridge / Switch** (Layer 2) learns MAC addresses per port and forwards frames selectively — **each port is its own collision domain**, eliminating half-duplex collisions, while all ports (in the same VLAN) remain in **1 broadcast domain**. A **Router** (Layer 3) inspects IP headers and drops Layer-2 broadcasts — it separates **both collision and broadcast domains**.",
 ], table=tab("Networking devices by OSI layer", ["Device", "OSI Layer", "Collision domains", "Broadcast domains"], [
   ["Repeater / Hub", "Layer 1 (Physical)", "1 (shared)", "1 (shared)"],
   ["Bridge / Switch", "Layer 2 (Data Link)", "1 per port", "1 (unless VLANs used)"],
   ["Router", "Layer 3 (Network)", "1 per port", "1 per port (interface)"],
   ["Gateway", "Layer 4–7", "1 per port", "1 per port"],
 ])),

 sec("Switching techniques and multiplexing", [
  r"Networks share expensive trunks in two ways. **Circuit switching** (classic PSTN) reserves a dedicated end-to-end physical path for the entire call — zero queuing jitter, but wastes bandwidth during silences. **Packet switching** breaks data into independent packets statistically multiplexed on demand: **datagram** networks (IP) route each packet independently (may arrive out of order), while **virtual-circuit** networks (MPLS, ATM) follow one pre-signaled label path.",
  r"Multiple signals share one physical link via **FDM** (separate frequency bands, analog/radio), **WDM/DWDM** (different laser wavelengths on one optical fiber), **TDM** (fixed repeating time slots per user), or **STDM** (statistical TDM — allocates slots dynamically only to active users).",
 ]),
]

EX = [
 ex("Full mesh links and ports",
    r"How many duplex links and I/O ports per node are required to connect $n = 10$ routers in a full mesh?",
    [r"Links: $L = \frac{n(n-1)}{2} = \frac{10 \times 9}{2} = 45$ links.",
     r"Ports per router: $n - 1 = 9$ ports (total $90$ ports across the network)."],
    "Each link connects 2 nodes, so total ports is always $2L = n(n-1)$."),
 ex("Counting collision and broadcast domains",
    r"A router has 2 interfaces: Interface A connects to an 8-port switch (with 8 PCs); Interface B connects to a 4-port hub (with 4 PCs). Count the total collision domains and broadcast domains.",
    [r"Broadcast domains: the router separates each interface → **2 broadcast domains**.",
     r"Collision domains: on Interface A, the 8-port switch gives **8** collision domains (1 per PC port; the router–switch link is full-duplex/1 more if counted, or 8 host segments). On Interface B, the hub merges all 4 PCs + router port into **1** collision domain. Total $= 8 + 1 = 9$ (or $10$ counting router–switch link)."],
    "Hubs never split domains; switches split collision domains only; routers split both."),
 ex("Ethernet cable naming decoded",
    r"Decode `10Base5`, `10Base2`, and `100BaseTX`.",
    [r"First number = speed in Mbps (`10`, `100`); `Base` = baseband signalling.",
     r"Suffix: `5` = $500\text{ m}$ thick coax; `2` = $185\text{ m}$ thin coax; `TX` = $100\text{ m}$ twisted-pair UTP."],
    "Remember the three classic distance limits: $500\text{ m}$, $185\text{ m}$, and $100\text{ m}$."),
]

replace(P, "5.1", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Thinking a Layer-2 switch splits broadcast domains.** Switches split *collision* domains; only routers (or VLANs) split *broadcast* domains.",
  r"**Confusing `10Base2` distance as 200 m instead of 185 m.** Standard IEEE 802.3 thinnet limit is $185\text{ m}$.",
  r"**Swapping Session/Presentation layers.** Bottom-up OSI: Physical, Data Link, Network, Transport, Session, Presentation, Application.",
 ],
 bigPicture=r"Networking begins by dividing a daunting global problem into seven clean layers, choosing the right physical medium and topology, and understanding how hubs, switches, and routers carve up shared bandwidth into manageable collision and broadcast domains.",
 keyPoints=[
  r"OSI has 7 layers (PDU: Bit, Frame, Packet, Segment, Data); TCP/IP has 4 layers.",
  r"Full mesh links $= \frac{n(n-1)}{2}$; Ethernet limits: 10Base5 = $500\text{ m}$, 10Base2 = $185\text{ m}$, 10BaseT = $100\text{ m}$.",
  r"Hub = L1 (1 CD, 1 BD); Switch = L2 (CD per port, 1 BD); Router = L3 (CD & BD per port).",
  r"Circuit switching reserves bandwidth; Packet switching (datagram / virtual-circuit) multiplexes on demand.",
 ])

# ============================ 5.2 Data link layer ============================
S = [
 sec("Framing, error detection (CRC) and Hamming error correction", [
  r"The Physical layer hands up a raw, noisy stream of bits. The **Data Link Layer (DLL)** turns that stream into reliable hop-to-hop **frames** using **framing** (byte stuffing with `ESC`/`FLAG`, or **bit stuffing** in HDLC: insert a `0` after every five consecutive `1`s so payload never mimics the `01111110` flag).",
  r"To handle bit flips from channel noise, frames carry redundant check bits. **Single parity** detects any *odd* number of bit errors. **CRC (Cyclic Redundancy Check)** treats the frame as a binary polynomial $M(x)$, appends $r$ zeros, and divides modulo-2 (XOR, no carries) by a generator polynomial $G(x)$ of degree $r$; the $r$-bit remainder is appended as the FCS — catching all single, double, odd, and burst errors up to length $r$.",
  r"To **correct** a single-bit error without retransmission (FEC), **Hamming code** places $r$ parity bits at power-of-two positions ($1, 2, 4, 8, \dots$) such that the syndrome points directly to the flipped bit index (or $0$ for no error). For $m$ data bits, the minimum redundant bits $r$ satisfies:",
  r"$$2^r \ge m + r + 1 \tag{5.2}$$",
  r"More generally, a code with minimum Hamming distance $d_{\min}$ detects up to $d_{\min} - 1$ errors and corrects up to $\lfloor (d_{\min} - 1)/2 \rfloor$ errors.",
 ]),

 sec("Flow and error control: Stop-and-Wait, Go-Back-N and Selective Repeat", [
  r"A fast sender can overrun a slow receiver's buffer. **ARQ (Automatic Repeat Request)** protocols combine flow control with retransmission on timeout:",
  r"**Stop-and-Wait ARQ** sends 1 frame and waits for its ACK before sending the next — simple, but link efficiency $\eta = \frac{1}{1 + 2a}$ (where $a = T_{\text{prop}}/T_{\text{trans}}$) collapses on high-bandwidth-delay links. **Sliding Window** protocols keep up to $W_s$ frames in flight simultaneously using $k$-bit sequence numbers ($2^k$ distinct labels):",
  r"$$W_s(\text{GBN}) \le 2^k - 1, \qquad W_s(\text{SR}) = W_r(\text{SR}) \le 2^{k-1} \tag{5.3}$$",
  r"In **Go-Back-N (GBN)**, the receiver window is $W_r = 1$ (discards out-of-order frames); a lost frame forces the sender to retransmit that frame *and all subsequent frames*. In **Selective Repeat (SR)**, the receiver buffers out-of-order frames ($W_r = W_s$) so only the damaged frame is retransmitted — requiring $W_s \le 2^{k-1}$ so old and new sequence numbers never overlap ambiguously.",
 ], table=tab("ARQ protocols compared (k-bit sequence numbers)", ["Protocol", "Sender window $W_s$", "Receiver window $W_r$", "On single lost frame"], [
   ["Stop-and-Wait", "$1$", "$1$", "Retransmit that 1 frame"],
   ["Go-Back-N (GBN)", r"$\le 2^k - 1$", "$1$", "Retransmit lost + all later frames"],
   ["Selective Repeat (SR)", r"$\le 2^{k-1}$", r"$\le 2^{k-1}$", "Retransmit *only* the lost frame"],
 ])),

 sec("Multiple access (MAC): ALOHA, CSMA/CD and CSMA/CA", [
  r"When multiple stations share one broadcast medium (Ethernet cable or Wi-Fi channel), the **MAC sublayer** decides who talks next. **Pure ALOHA** transmits whenever ready (vulnerable period $= 2T_{\text{fr}}$); **Slotted ALOHA** synchronizes transmissions to slot boundaries (halving the vulnerable period to $T_{\text{fr}}$ and doubling peak throughput):",
  r"$$S_{\text{Pure}} = G e^{-2G} \implies S_{\max} = \frac{1}{2e} \approx 18.4\%, \qquad S_{\text{Slotted}} = G e^{-G} \implies S_{\max} = \frac{1}{e} \approx 36.8\% \tag{5.4}$$",
  r"**CSMA/CD (IEEE 802.3 wired Ethernet)** listens before talking (*carrier sense*) and listens *while* talking (*collision detection*). On collision, stations send a jam signal and wait a random **Binary Exponential Backoff** ($0 \dots 2^k - 1$ slots). For collision detection to work before the sender finishes transmitting, minimum frame transmission time must be at least $2 T_{\text{prop}}$ (hence Ethernet's $64$-byte minimum frame size).",
  r"**CSMA/CA (IEEE 802.11 Wi-Fi)** *cannot* detect collisions while transmitting (own radio drowns out incoming RF, plus the **hidden terminal problem** where A and C both hear AP B but not each other). Wi-Fi therefore avoids collisions using **IFS** spacing, random backoff, mandatory link-layer **ACKs**, and optional **RTS/CTS** virtual carrier sensing.",
 ]),
]

EX = [
 ex("Hamming redundant bits calculation",
    r"How many redundant parity bits $r$ are needed to single-bit error-correct a $m = 11$-bit data word using Hamming code?",
    [r"Test $2^r \ge m + r + 1$ with $m = 11$:",
     r"$r = 3$: $2^3 = 8 < 11 + 3 + 1 = 15$ (too small).",
     r"$r = 4$: $2^4 = 16 \ge 11 + 4 + 1 = 16$ ✓ → **$r = 4$** redundant bits (total 15-bit codeword)."],
    "Memorize common Hamming sizes: $(7,4)$ has $r=3$; $(15,11)$ has $r=4$; $(31,26)$ has $r=5$."),
 ex("Sliding window limits for 4-bit sequence numbers",
    r"A sliding-window protocol uses $k = 4$-bit sequence numbers ($0 \dots 15$). Find the maximum sender window $W_s$ for Go-Back-N and Selective Repeat.",
    [r"Go-Back-N: $W_s \le 2^4 - 1 = 15$ (receiver window $W_r = 1$).",
     r"Selective Repeat: $W_s = W_r \le 2^{4-1} = 8$ (half the sequence space)."],
    "If SR allowed $W_s > 2^{k-1}$, a retransmitted frame could be mistaken for a brand-new wrap-around frame."),
 ex("Minimum frame size for CSMA/CD",
    r"A $10\text{ Mbps}$ CSMA/CD LAN has a maximum one-way propagation delay of $25.6\text{ }\mu\text{s}$. Find the minimum frame size in bytes.",
    [r"Condition: $T_{\text{trans}} \ge 2 T_{\text{prop}} = 2 \times 25.6\text{ }\mu\text{s} = 51.2\text{ }\mu\text{s}$.",
     r"Minimum bits $= R \times T_{\text{trans}} = 10 \times 10^6 \times 51.2 \times 10^{-6} = 512\text{ bits} = 64\text{ bytes}$."],
    "This exact calculation is why standard Ethernet's minimum frame size is $64$ bytes."),
]

replace(P, "5.2", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Using $2^k - 1$ for Selective Repeat window size.** SR max window is $2^{k-1}$; only Go-Back-N uses $2^k - 1$.",
  r"**Claiming Wi-Fi uses CSMA/CD.** Wireless cannot hear while transmitting and suffers hidden terminals, so 802.11 uses **CSMA/CA**.",
  r"**Forgetting to append $r$ zeros to $M(x)$ before CRC modulo-2 division.**",
 ],
 bigPicture=r"The Data Link Layer turns an unreliable physical wire or radio channel into a disciplined link: framing marks boundaries, CRC and Hamming codes defeat bit errors, sliding windows keep the pipe full, and MAC protocols referee who transmits next.",
 keyPoints=[
  r"HDLC bit stuffing inserts `0` after five `1`s; CRC uses modulo-2 polynomial division.",
  r"Hamming code: $2^r \ge m + r + 1$; $d_{\min}$ detects $d_{\min}-1$ and corrects $\lfloor(d_{\min}-1)/2\rfloor$ errors.",
  r"Sliding window ($k$-bit seq): GBN $W_s \le 2^k - 1, W_r = 1$; SR $W_s = W_r \le 2^{k-1}$.",
  r"ALOHA max throughput: Pure $18.4\%$ ($1/2e$), Slotted $36.8\%$ ($1/e$).",
  r"Ethernet 802.3 uses CSMA/CD ($T_{\text{trans}} \ge 2T_{\text{prop}}$, 64 B min); Wi-Fi 802.11 uses CSMA/CA + RTS/CTS.",
 ])

# ============================ 5.3 Network layer ============================
S = [
 sec("IPv4 addressing, CIDR subnetting and fragmentation", [
  r"While MAC addresses are flat and local to one LAN, **IP addresses** are hierarchical and globally routable. An **IPv4** address is 32 bits (four dotted-decimal octets). Historically addresses were split into fixed classes: **Class A** (`1–126`, `/8`, note `127.x.x.x` is reserved for loopback), **Class B** (`128–191`, `/16`), **Class C** (`192–223`, `/24`), **Class D** (`224–239`, multicast), and **Class E** (`240–255`, experimental). Private RFC 1918 ranges (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) are reused behind **NAT**.",
  r"Modern networks use **CIDR (Classless Inter-Domain Routing)** and **VLSM**, writing `IP/p` where $p$ bits form the network prefix and $h = 32 - p$ bits form the host ID. Since all-0s is the network address and all-1s is the broadcast address, the number of **usable host addresses** per subnet is:",
  r"$$\text{Usable hosts} = 2^h - 2, \qquad h = 32 - p \tag{5.5}$$",
  r"An **IPv4 header** is $20\text{ B}$ without options (up to $60\text{ B}$ with options; `IHL` counts 32-bit words). When a packet exceeds a link's **MTU**, routers split it via **fragmentation** using Identification, `DF`/`MF` flags, and **Fragment Offset** (measured in **8-byte units**, so every non-final fragment's payload must be a multiple of 8 bytes). **TTL** decrements by 1 at every router hop and triggers an **ICMP** Time Exceeded message at 0 (how `traceroute` works). **ARP** resolves a known IP to its local MAC address.",
 ], diagram="cidr_subnet"),

 sec("IPv6: 128-bit addressing and streamlined headers", [
  r"IPv4's $2^{32} \approx 4.3$ billion addresses ran out. **IPv6** expands addresses to **128 bits** (eight 16-bit hex groups separated by colons, with leading zeros omitted and one contiguous run of all-zero groups compressed to `::`). IPv6 fixes IPv4's bottlenecks: it uses a **fixed 40-byte header** (no header checksum — left to L2/L4; optional features move to chained extension headers), **forbids routers from fragmenting** (only the source fragments via Path MTU Discovery), **eliminates broadcast** (replaced by multicast and anycast), and replaces ARP with **NDP (Neighbor Discovery Protocol)** over ICMPv6.",
 ], table=tab("IPv4 vs IPv6", ["Feature", "IPv4", "IPv6"], [
   ["Address length", "32 bits (dotted decimal)", "128 bits (colon hex)"],
   ["Header size", "20–60 B (variable)", "40 B (fixed)"],
   ["Header checksum", "Yes (recomputed every hop)", "None"],
   ["Fragmentation", "Source and routers", "Source only"],
   ["Broadcast / ARP", "Yes / ARP", "No broadcast (multicast) / NDP"],
 ])),

 sec("Routing algorithms: Distance-Vector (RIP) vs Link-State (OSPF) vs BGP", [
  r"Routers populate their forwarding tables using **routing protocols**, split into **IGPs** (inside an Autonomous System: RIP, OSPF) and **EGPs** (between ASes: BGP).",
  r"**Distance-Vector (Bellman-Ford, e.g., RIP):** each router periodically shares its *entire distance table* only with its immediate **neighbours** ('routing by rumour'). Simple, but converges slowly and suffers the **count-to-infinity** problem (mitigated by split horizon, poison reverse, and **RIP's hop limit of 15** — $16 = \infty$ unreachable).",
  r"**Link-State (Dijkstra's shortest-path-first, e.g., OSPF):** every router floods compact Link-State Advertisements (LSAs) describing its direct links to *all* routers in the area, so every router builds the **complete network topology map** and runs Dijkstra locally. Fast convergence, loop-free, scales via hierarchical areas (Backbone Area 0), and uses bandwidth-based cost metrics.",
  r"**Path-Vector (BGP):** runs over **TCP port 179** between Autonomous Systems on the global Internet, advertising the full `AS_PATH` to prevent inter-AS loops and enforce commercial routing policies.",
 ], table=tab("Routing protocols compared", ["Protocol", "Algorithm", "Metric", "Transport / Limit"], [
   ["RIP", "Distance-Vector (Bellman-Ford)", "Hop count", r"UDP 520; max 15 hops ($16 = \infty$)"],
   ["OSPF", "Link-State (Dijkstra)", r"Cost ($\propto 1/\text{BW}$)", "IP proto 89; hierarchical areas"],
   ["BGP", "Path-Vector", "AS-path & policy", "TCP 179; inter-AS (Internet backbone)"],
 ])),
]

EX = [
 ex("CIDR subnetting a /24 block",
    r"Divide `192.168.10.0/24` into 4 equal subnets. Find the new prefix, subnet mask, usable hosts per subnet, and the range of Subnet 2 (0-based index 1).",
    [r"4 subnets require $\log_2 4 = 2$ borrowed host bits → new prefix $/24 + 2 = /26$, mask `255.255.255.192`.",
     r"Host bits $h = 32 - 26 = 6$ → block size $2^6 = 64$, usable hosts $= 64 - 2 = 62$ per subnet.",
     r"Subnets: `.0–.63`, **`.64–.127`**, `.128–.191`, `.192–.255`. Subnet 2 has network `.64`, usable `.65–.126`, broadcast `.127`."],
    "Block size = $2^{32-p}$; usable hosts = block size $- 2$."),
 ex("IPv4 fragmentation offsets",
    r"A 3000-byte IPv4 datagram (20 B header + 2980 B payload) enters a link with $\text{MTU} = 1500\text{ B}$. Find the payload sizes and Fragment Offset values of all fragments.",
    [r"Max payload per fragment $= 1500 - 20 = 1480\text{ B}$. Check divisibility by 8: $1480 / 8 = 185$ (exact!).",
     r"Frag 1: $1480\text{ B}$ payload, `MF = 1`, Offset $= 0 / 8 = 0$.",
     r"Frag 2: $1480\text{ B}$ payload, `MF = 1`, Offset $= 1480 / 8 = 185$.",
     r"Frag 3: $2980 - 2960 = 20\text{ B}$ payload, `MF = 0`, Offset $= 2960 / 8 = 370$."],
    "Always round max payload *down* to a multiple of 8 bytes before dividing by 8 for Fragment Offset."),
 ex("Class A loopback trap",
    r"Why is `127.0.0.1` excluded from usable Class A host networks?",
    [r"Although `127` starts with binary `0` (`01111111`), the entire `127.0.0.0/8` block is reserved for local **loopback** self-testing.",
     r"Thus usable Class A first octets span `1` to `126` only."],
    "Class A: 1–126; Loopback: 127; Class B: 128–191; Class C: 192–223."),
]

replace(P, "5.3", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Forgetting to subtract 2 for network and broadcast addresses** when counting usable hosts ($2^h - 2$).",
  r"**Reporting Fragment Offset in raw bytes instead of 8-byte units.** Always divide payload byte index by $8$.",
  r"**Thinking RIP uses TCP or allows 16 hops.** RIP runs over UDP 520 and treats $16$ as unreachable ($\infty$).",
 ],
 bigPicture=r"The Network Layer stitches millions of disparate LANs into one global Internet: hierarchical IPv4/IPv6 addressing and CIDR subnetting keep routing tables compact, while Bellman-Ford (RIP), Dijkstra (OSPF), and Path-Vector (BGP) continuously discover optimal paths across the globe.",
 keyPoints=[
  r"Usable hosts per subnet $= 2^{32-p} - 2$; Class A `1–126` (`127` loopback), B `128–191`, C `192–223`.",
  r"IPv4 header = 20–60 B (Fragment Offset in 8-B units); IPv6 header = 40 B fixed, 128-bit addr, no broadcast/ARP (uses NDP).",
  r"RIP = Distance-Vector (Bellman-Ford, max 15 hops); OSPF = Link-State (Dijkstra); BGP = Path-Vector (TCP 179).",
 ])
