import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch05.json"


# ============================ 5.4 Transport layer ============================
S = [
 sec("Process-to-process delivery: ports, sockets, TCP vs UDP", [
  r"IP delivers packets from *host* to *host*, but a single server may simultaneously run a web server, SSH daemon, and DNS resolver. The **Transport Layer** adds **16-bit port numbers** ($0\text{–}65535$: well-known $0\text{–}1023$, registered $1024\text{–}49151$, ephemeral $49152\text{–}65535$). Pairing an IP address with a port forms a **socket** (`IP:Port`); a TCP connection is uniquely identified by the 4-tuple `(src IP, src port, dst IP, dst port)`.",
  r"Two transport protocols serve opposite needs. **UDP** is connectionless, unreliable, and message-oriented with a minimal **8-byte fixed header** (Src Port, Dst Port, Length, Checksum) — ideal for real-time VoIP, DNS, DHCP, and streaming where retransmitting stale packets hurts more than dropping them. **TCP** is connection-oriented, reliable, full-duplex, and byte-stream-oriented with a **20–60 byte header**, guaranteeing in-order, lossless delivery via sequence numbers, cumulative ACKs, checksums, and timers.",
 ], table=tab("TCP vs UDP compared", ["Feature", "TCP", "UDP"], [
   ["Connection", "Connection-oriented (3-way handshake)", "Connectionless"],
   ["Reliability / Order", "Guaranteed (ACK, retransmit, reorder)", "Best-effort (unreliable)"],
   ["Header size", "20–60 bytes", "8 bytes (fixed)"],
   ["Flow & Congestion control", "Yes (`rwnd` + `cwnd`)", "None"],
   ["Typical uses", "HTTP/S, FTP, SMTP, SSH, BGP", "DNS, DHCP, VoIP, SNMP, QUIC"],
 ])),

 sec("TCP 3-way handshake and graceful teardown", [
  r"Before exchanging data, TCP synchronizes Initial Sequence Numbers (ISNs) using a **3-way handshake**: (1) Client sends `SYN` (`seq = x`); (2) Server replies `SYN-ACK` (`seq = y`, `ack = x + 1`); (3) Client replies `ACK` (`seq = x + 1`, `ack = y + 1`). Both sides now enter `ESTABLISHED`.",
  r"Because TCP is full-duplex, closing a connection cleanly takes a **4-way teardown** (`FIN` → `ACK`, then the other side sends `FIN` → `ACK`). The active closer waits in `TIME_WAIT` for $2\,\text{MSL}$ (Maximum Segment Lifetime) so delayed duplicate segments vanish before the port is reused.",
 ], diagram="tcp_handshake"),

 sec("Flow control vs congestion control and QoS traffic shaping", [
  r"Do not confuse **flow control** with **congestion control**. **Flow control** is end-to-end: the receiver advertises its remaining buffer space `rwnd` in every TCP header so the sender never overflows the receiver. **Congestion control** protects the *intermediate routers* across the network using the sender's **congestion window (`cwnd`)**. At any moment, the sender's unacknowledged bytes in flight cannot exceed:",
  r"$$W_{\text{eff}} = \min(\text{cwnd},\; \text{rwnd}) \tag{5.6}$$",
  r"TCP adjusts `cwnd` via **AIMD** (Additive Increase, Multiplicative Decrease): during **Slow Start**, `cwnd` doubles every RTT (exponentially: $1, 2, 4, 8, \dots$ MSS) until hitting `ssthresh`; during **Congestion Avoidance**, `cwnd` grows by $+1\text{ MSS}$ per RTT (linearly). On a **timeout**, `ssthresh = cwnd / 2` and `cwnd` resets to $1\text{ MSS}$ (Slow Start). On **3 duplicate ACKs** (Fast Retransmit / Fast Recovery in TCP Reno), `ssthresh = cwnd / 2` and `cwnd = ssthresh` (skipping Slow Start).",
  r"**Traffic shaping (QoS):** the **Leaky Bucket** algorithm enforces a strictly constant output rate (smoothing away all bursts; excess packets drop when the bucket overflows). The **Token Bucket** accumulates tokens at rate $r$ up to capacity $B$, permitting controlled short bursts while bounding the long-term average rate.",
 ]),
]

EX = [
 ex("TCP effective window and AIMD reaction",
    r"A TCP sender has `cwnd = 16 MSS`, `rwnd = 24 MSS`, and `ssthresh = 16 MSS`. (a) What is $W_{\text{eff}}$? (b) If a timeout occurs, what are the new `ssthresh` and `cwnd`? (c) What if 3 duplicate ACKs arrive instead (TCP Reno)?",
    [r"(a) $W_{\text{eff}} = \min(16, 24) = 16\text{ MSS}$.",
     r"(b) On timeout: `ssthresh` $= 16 / 2 = 8\text{ MSS}$, `cwnd` $= 1\text{ MSS}$ (enters Slow Start).",
     r"(c) On 3 duplicate ACKs (Reno): `ssthresh` $= 8\text{ MSS}$, `cwnd` $= 8\text{ MSS}$ (Fast Recovery, avoiding Slow Start)."],
    "Timeout is severe (reset `cwnd = 1`); 3 duplicate ACKs mean packets are still getting through (halve `cwnd`)."),
 ex("TCP handshake sequence and ACK numbers",
    r"Client picks ISN $x = 1000$ and Server picks ISN $y = 5000$. After the 3-way handshake, the client sends $200$ bytes of HTTP request. What are the `seq` and `ack` numbers of the client's HTTP segment and the server's ACK?",
    [r"Handshake consumes 1 sequence number for each `SYN`: Client's first data byte is `seq = 1001`, `ack = 5001`.",
     r"Server receives bytes $1001 \dots 1200$ and replies with `seq = 5001`, `ack = 1201` (next expected byte)."],
    "SYN and FIN each consume 1 phantom sequence number; TCP `ack` always names the *next* byte expected."),
 ex("Token bucket burst duration",
    r"A token bucket has capacity $B = 2\text{ MB}$, token fill rate $r = 1\text{ MB/s}$, and maximum line rate $M = 5\text{ MB/s}$. For how long $t$ can a full bucket transmit at peak rate $M$?",
    [r"During a burst at rate $M$, tokens drain at net rate $M - r = 5 - 1 = 4\text{ MB/s}$.",
     r"Time until bucket empties: $t = \frac{B}{M - r} = \frac{2}{5 - 1} = 0.5\text{ s}$ (sending $2.5\text{ MB}$ total)."],
    "Maximum burst duration formula: $t = B / (M - r)$ for $M > r$."),
]

replace(P, "5.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Swapping flow control and congestion control.** Flow control = receiver buffer (`rwnd`); congestion control = network routers (`cwnd`).",
  r"**Thinking Leaky Bucket allows bursts.** Leaky Bucket outputs at a strictly constant rate; *Token Bucket* allows controlled bursts.",
  r"**Thinking UDP header is 20 bytes.** UDP is always 8 bytes fixed; TCP is 20–60 bytes.",
 ],
 bigPicture=r"The Transport Layer bridges raw packet forwarding and real applications: ports multiplex processes, UDP gives low-latency simplicity, and TCP layers reliable streams, flow control, and AIMD congestion control on top of an unreliable Internet.",
 keyPoints=[
  r"Ports are 16-bit ($0\text{–}65535$); TCP header = 20–60 B (reliable stream); UDP header = 8 B (connectionless).",
  r"TCP 3-way handshake: `SYN` → `SYN-ACK` → `ACK`; teardown uses 4-way `FIN`/`ACK` + `TIME_WAIT`.",
  r"$W_{\text{eff}} = \min(\text{cwnd}, \text{rwnd})$; Slow Start doubles `cwnd` per RTT; Congestion Avoidance adds $+1\text{ MSS}$/RTT.",
  r"Leaky Bucket = strict constant output; Token Bucket = permits bursts up to $t = B/(M-r)$.",
 ])

# ============================ 5.5 Application layer ============================
S = [
 sec("Well-known application protocols and port numbers", [
  r"The **Application Layer** is where user protocols live, typically following either a **client–server** model (always-on server with fixed IP/port, e.g., Web, Email, DNS) or a **peer-to-peer (P2P)** model (peers act as both clients and servers, scaling capacity with user count). Memorizing the standard transport protocols and well-known ports is guaranteed exam marks:",
 ], table=tab("Essential Application Layer protocols & ports", ["Protocol", "Transport", "Port(s)", "Role"], [
   ["FTP", "TCP", "**21** (control), **20** (data)", "File transfer (out-of-band control)"],
   ["SSH / Telnet", "TCP", "**22** / **23**", "Encrypted remote shell / plaintext shell"],
   ["SMTP", "TCP", "**25** (587 submit)", "Push email (client→MTA & MTA→MTA)"],
   ["DNS", "UDP (TCP)", "**53**", "Domain name ↔ IP resolution (TCP for zone transfer / >512 B)"],
   ["DHCP", "UDP", "67 (srv) / 68 (cli)", "Dynamic IP, mask, gateway, DNS assignment (DORA)"],
   ["HTTP / HTTPS", "TCP", "**80** / **443**", "Web request/response (HTTPS = HTTP over TLS)"],
   ["POP3 / IMAP", "TCP", "**110** / **143**", "Pull email (POP3 downloads; IMAP syncs server folders)"],
   ["SNMP", "UDP", "**161** / **162** (trap)", "Network device monitoring and management"],
 ])),

 sec("DNS: hierarchical name resolution", [
  r"Humans remember `nec.gov.np`, routers need `IP` addresses. **DNS** is a globally distributed, hierarchical database organized as an inverted tree: **Root servers** (`.`) → **Top-Level Domain (TLD)** servers (`.com`, `.org`, `.np`) → **Authoritative** domain servers. A Fully Qualified Domain Name (FQDN) is limited to **255 characters total** and **63 characters per label**.",
  r"When your browser queries a name, your local **recursive resolver** checks its cache first, then performs **iterative queries** (root → TLD → authoritative) and caches the result for its **TTL** seconds. Key DNS resource records: **`A`** (IPv4), **`AAAA`** (IPv6), **`NS`** (authoritative nameserver), **`MX`** (mail exchanger), **`CNAME`** (canonical alias), and **`PTR`** (reverse IP→name lookup). DNS uses **UDP 53** for ordinary queries and switches to **TCP 53** for zone transfers (AXFR) or responses exceeding $512\text{ B}$.",
 ]),

 sec("Web (HTTP/HTTPS), Email (SMTP/POP3/IMAP) and File Transfer (FTP)", [
  r"**HTTP** is a stateless text/binary request–response protocol (methods: `GET`, `POST`, `PUT`, `DELETE`, `HEAD`; status codes: `2xx` OK, `3xx` Redirect, `4xx` Client Error like `404`, `5xx` Server Error). **HTTP/1.1** introduced **persistent connections** (`Keep-Alive`) to reuse one TCP socket; **HTTP/2** added binary framing and multiplexed streams; **HTTP/3** runs over **QUIC (UDP)** to eliminate TCP head-of-line blocking. **Cookies** and tokens maintain user session state across stateless HTTP requests.",
  r"**Email** separates *push* from *pull*: **SMTP** (TCP 25) *pushes* mail from sender's client to outgoing mail server and across servers to the recipient's server; **POP3** (TCP 110, downloads and typically deletes) or **IMAP** (TCP 143, keeps mail synced across folders and devices) *pulls* mail to the recipient's client. **MIME** encodes non-ASCII attachments (images, PDFs) into 7-bit ASCII text.",
  r"**FTP** uniquely separates **control** (TCP port 21, stays open for commands) from **data** (TCP port 20 in active mode, opened per file transfer) — known as **out-of-band control**.",
 ]),
]

EX = [
 ex("Active email protocol roles",
    r"Alice sends an email with a PDF attachment to Bob, who reads it on both his phone and laptop. Name every protocol involved at each hop.",
    [r"Attachment encoding: **MIME** encodes the binary PDF into ASCII text.",
     r"Alice's client → Alice's mail server → Bob's mail server: **SMTP** (TCP port 25/587).",
     r"Bob's phone & laptop reading from Bob's mail server (staying synced): **IMAP** (TCP port 143/993), rather than POP3."],
    "SMTP pushes mail *out*; POP3/IMAP pulls mail *in*."),
 ex("Why DNS uses both UDP and TCP",
    r"Why does a normal web lookup use UDP port 53 while a secondary DNS server syncing a zone file uses TCP port 53?",
    [r"Ordinary queries fit in one tiny packet ($<512\text{ B}$), so UDP avoids the 3-way handshake RTT overhead.",
     r"Zone transfers (AXFR) and large DNSSEC replies exceed $512\text{ B}$ and require guaranteed, ordered delivery → TCP port 53."],
    "UDP 53 = fast single-packet lookup; TCP 53 = large replies & zone transfers."),
 ex("DHCP DORA handshake",
    r"A newly plugged-in laptop has no IP address yet. List the 4 DHCP messages it exchanges to obtain one.",
    [r"**D**iscover (client broadcasts `255.255.255.255` from `0.0.0.0`, UDP 68 → 67).",
     r"**O**ffer (DHCP server offers a free IP + lease time).",
     r"**R**equest (client broadcasts acceptance of the offered IP).",
     r"**A**cknowledge (server confirms lease + subnet mask, default gateway, DNS server)."],
    "Remember DHCP with the acronym **DORA** (Discover, Offer, Request, Acknowledge)."),
]

replace(P, "5.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Saying SMTP is used to download emails from a mailbox.** SMTP only *sends/pushes*; POP3 or IMAP *retrieves*.",
  r"**Forgetting FTP uses TWO ports (21 control, 20 data).**",
  r"**Confusing `A` and `AAAA` DNS records** (`A` = 32-bit IPv4, `AAAA` = 128-bit IPv6) or `MX` (mail server).",
 ],
 bigPicture=r"The Application Layer turns raw TCP/UDP byte pipes into the Internet we experience daily: DNS translates names, HTTP powers the Web, SMTP/IMAP move mail, FTP transfers files, and DHCP automates host configuration.",
 keyPoints=[
  r"Ports: FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, HTTP 80, POP3 110, IMAP 143, SNMP 161/162, HTTPS 443.",
  r"DNS hierarchy: Root → TLD → Authoritative; FQDN $\le 255$ chars ($\le 63$/label); records A, AAAA, NS, MX, CNAME, PTR.",
  r"HTTP is stateless (cookies add state); FTP uses out-of-band control (port 21) + data (port 20).",
  r"Email: SMTP pushes; POP3/IMAP pull; MIME encodes attachments.",
 ])

# ============================ 5.6 Network security ============================
S = [
 sec("Security goals (CIA triad) and symmetric cryptography (DES vs AES)", [
  r"Network security rests on the **CIA triad** — **Confidentiality** (preventing eavesdropping via encryption), **Integrity** (detecting tampering via cryptographic hashes/MACs), and **Availability** (preventing DoS) — plus **Authentication** (proving identity) and **Non-repudiation** (preventing a sender from denying a signed message).",
  r"In **symmetric (secret-key) cryptography**, sender and receiver share one identical secret key $K$ — blazingly fast for bulk data, but requires a secure way to share $K$ ($n$ users need $n(n-1)/2$ pairwise keys). Two landmark block ciphers:",
  r"**DES** (obsolete): **64-bit block**, **56-bit effective key** (64 bits with 8 parity bits), 16 Feistel rounds — easily brute-forced today (3DES applies DES three times). **AES (Rijndael)** (current global standard): **128-bit block**, key sizes of **128, 192, or 256 bits** (10, 12, or 14 substitution–permutation rounds).",
 ]),

 sec("Asymmetric cryptography (RSA), Diffie-Hellman and digital signatures", [
  r"**Asymmetric (public-key) cryptography** solves key distribution by giving each user a mathematically linked pair: a **Public Key** (published openly) and a **Private Key** (kept strictly secret). Only $2n$ keys are needed for $n$ users. In **RSA**, pick two large primes $p, q$, compute modulus $n = pq$ and Euler's totient $\phi(n) = (p-1)(q-1)$, pick public exponent $e$ coprime to $\phi(n)$, and find private exponent $d$ such that $ed \equiv 1 \pmod{\phi(n)}$:",
  r"$$C = M^e \bmod n, \qquad M = C^d \bmod n \tag{5.7}$$",
  r"Because RSA is computationally heavy, real protocols (TLS/HTTPS) use **hybrid cryptography**: asymmetric crypto exchanges a short **session key**, and AES encrypts the bulk stream. **Diffie-Hellman** lets two parties agree on a shared secret key over a public wire using modular exponentiation ($A = g^a \bmod p$, $B = g^b \bmod p$, shared $K = B^a \bmod p = A^b \bmod p = g^{ab} \bmod p$).",
  r"A **Digital Signature** proves authentication, integrity, and non-repudiation: the sender computes a one-way cryptographic hash $H(M)$ (**SHA-256**; MD5/SHA-1 are broken) and encrypts the digest with the **sender's PRIVATE key**; anyone verifies it with the **sender's PUBLIC key**. **X.509 Digital Certificates** issued by a trusted **Certificate Authority (CA)** bind a public key to an identity to defeat Man-in-the-Middle (MitM) attacks.",
 ], diagram="rsa_sig", table=tab("Symmetric vs Asymmetric cryptography", ["Property", "Symmetric (AES, DES)", "Asymmetric (RSA, ECC)"], [
   ["Keys used", "1 shared secret key", "Public key + Private key pair"],
   ["Speed", "Very fast (bulk data)", r"Slow ($100\text{–}1000\times$ slower)"],
   ["Key distribution", "Hard ($n(n-1)/2$ keys)", "Easy ($2n$ keys + PKI/CA)"],
   ["Primary role", "Bulk encryption", "Key exchange & digital signatures"],
 ])),

 sec("Network security protocols: IPsec, TLS/SSL, Firewalls and IDS", [
  r"Security can be enforced at different layers of the stack:",
  r"**IPsec (Layer 3 — Network):** secures all IP packets transparently (backbone of VPNs). It offers two protocols: **AH (Authentication Header)** provides integrity and authentication *only* (**NO encryption/confidentiality**), whereas **ESP (Encapsulating Security Payload)** provides **encryption + integrity + authentication**. Both run in **Transport mode** (protects payload only, host-to-host) or **Tunnel mode** (encrypts the entire original IP packet inside a new IP header, gateway-to-gateway VPN).",
  r"**TLS/SSL (between Transport & Application):** powers HTTPS, FTPS, SMTPS. Performs a handshake to authenticate the server via X.509 certificates, negotiates a symmetric session key (ECDHE/RSA), and protects all application records with AEAD (e.g., AES-GCM).",
  r"**Firewalls & IDS/IPS:** a **packet-filtering firewall** inspects L3/L4 headers (IP/port); a **stateful firewall** tracks active TCP/UDP sessions; a **proxy/application firewall** inspects L7 payloads. An **IDS** (Intrusion Detection System) passively alerts on signature/anomaly matches; an **IPS** sits inline and actively drops malicious traffic.",
 ]),
]

EX = [
 ex("Complete RSA key generation and encryption",
    r"Using $p = 3$, $q = 11$, and public exponent $e = 7$, find the private key $d$ and encrypt message $M = 2$, then decrypt $C$ to verify.",
    [r"$n = pq = 3 \times 11 = 33$; $\phi(n) = (3-1)(11-1) = 20$.",
     r"Find $d$ such that $7d \equiv 1 \pmod{20}$: $7 \times 3 = 21 \equiv 1 \pmod{20} \implies d = 3$.",
     r"Encrypt: $C = M^e \bmod n = 2^7 \bmod 33 = 128 \bmod 33 = 29$.",
     r"Decrypt: $M = 29^3 \bmod 33 = (-4)^3 \bmod 33 = -64 \bmod 33 = 2$ ✓."],
    r"Always verify $ed \bmod \phi(n) = 1$, NOT $ed \bmod n = 1$!"),
 ex("Diffie-Hellman shared secret exchange",
    r"Alice and Bob agree on $p = 23$, $g = 5$. Alice picks secret $a = 6$, Bob picks secret $b = 15$. Compute the public values $A, B$ and the shared secret $K$.",
    [r"Alice sends $A = 5^6 \bmod 23 = 15625 \bmod 23 = 8$.",
     r"Bob sends $B = 5^{15} \bmod 23 = 19$.",
     r"Alice computes $K = B^a \bmod 23 = 19^6 \bmod 23 = 2$; Bob computes $K = A^b \bmod 23 = 8^{15} \bmod 23 = 2$ ✓."],
    r"Both arrive at $g^{ab} \bmod p$ without ever transmitting $a$, $b$, or $K$."),
 ex("Choosing AH vs ESP in IPsec",
    r"A company wants a site-to-site VPN between Kathmandu and Pokhara branch routers that hides both internal IP addresses and payload contents. Which IPsec protocol and mode should it use?",
    [r"Confidentiality (encryption) is required → must use **ESP** (AH does *not* encrypt).",
     r"Hiding internal IP addresses between two gateway routers → **Tunnel mode** (encapsulates the entire original IP packet)."],
    "ESP + Tunnel mode is the standard site-to-site VPN configuration."),
]

replace(P, "5.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Reversing public/private keys for encryption vs signing.** Encrypt with *receiver's public* key; sign with *sender's private* key.",
  r"**Thinking IPsec AH encrypts traffic.** AH only authenticates; **ESP** provides encryption.",
  r"**Using $n$ instead of $\phi(n) = (p-1)(q-1)$** when computing RSA's private exponent $d$.",
 ],
 bigPicture=r"Cryptography and security protocols turn a hostile, eavesdropped public Internet into a trustworthy medium: AES protects bulk confidentiality, RSA and Diffie-Hellman solve key exchange and digital signatures, PKI binds identities, and TLS/IPsec/Firewalls defend every layer.",
 keyPoints=[
  r"DES = 64-bit block / 56-bit key; AES = 128-bit block / 128, 192, or 256-bit key.",
  r"RSA: $n = pq$, $\phi(n) = (p-1)(q-1)$, $ed \equiv 1 \pmod{\phi(n)}$, $C = M^e \bmod n$, $M = C^d \bmod n$.",
  r"Diffie-Hellman: $K = g^{ab} \bmod p$; Digital signature = encrypt hash with sender's PRIVATE key.",
  r"IPsec: AH (auth only, no encryption), ESP (encryption + auth); Tunnel mode encrypts full IP packet (VPNs).",
 ])
