import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch09.json"


# ============================ 9.4 Data communication switching techniques ============================
S = [
 sec("Circuit, message, packet switching and ATM fixed-size cells", [
  r"Data networks move traffic via three switching paradigms. **Circuit switching** follows three strict phases — **Circuit Establishment, Data Transfer, Circuit Disconnection** — reserving dedicated bandwidth end-to-end. **Message switching** stores and forwards entire messages hop-by-hop (obsolete due to huge disk buffers). **Packet switching** chops data into small packets for pipelined statistical sharing, either **Datagram** (connectionless, each packet routed independently, e.g., IP) or **Virtual Circuit** (connection-oriented path setup using VCIs, in-order delivery, e.g., X.25, Frame Relay, ATM).",
  r"**ATM (Asynchronous Transfer Mode)** bridges voice and data with tiny, **fixed 53-byte cells** (**5-byte header + 48-byte payload**) identified by VPI/VCI labels. Fixed short cells allow deterministic hardware switching and tiny packetization delay for voice/video.",
 ]),

 sec("ISDN: BRI vs PRI and digital hierarchies (E1 / T1)", [
  r"**ISDN (Integrated Services Digital Network)** digitized the last mile to carry voice, data, and video simultaneously over copper phone lines using **B (Bearer) channels** (always **$64\text{ kbps}$** for user voice/data) and a **D (Delta) channel** (for out-of-band signaling and control):",
  r"$$\text{BRI} = 2B + D = 2(64) + 16 = 144\text{ kbps} \quad (\text{line rate } 192\text{ kbps}) \tag{9.7}$$",
  r"$$\text{PRI (E1, Europe/Nepal)} = 30B + D = 2.048\text{ Mbps}, \qquad \text{PRI (T1, North America)} = 23B + D = 1.544\text{ Mbps} \tag{9.8}$$",
  r"Note that BRI uses a **$16\text{ kbps}$** D-channel, whereas PRI uses a **$64\text{ kbps}$** D-channel.",
 ]),

 sec("Spread spectrum: DSSS, FHSS and processing gain", [
  r"**Spread Spectrum** intentionally expands a narrowband signal ($R_b$) across a much wider RF bandwidth ($W_{\text{ss}}$) using a pseudo-random noise (**PN**) code — conferring jamming resistance, low probability of intercept, multipath rejection, and **CDMA** multi-user sharing. In **DSSS (Direct Sequence)**, data bits are XORed with high-rate PN *chips* (chip duration $T_c \ll T_b$). In **FHSS (Frequency Hopping)**, the carrier rapidly hops across pseudorandom frequencies (Bluetooth). The interference rejection advantage is the **Processing Gain**:",
  r"$$\text{PG} = \frac{W_{\text{ss}}}{R_b} = \frac{T_b}{T_c}, \qquad \text{PG}_{\text{dB}} = 10\log_{10}(\text{PG}) \tag{9.9}$$",
 ], table=tab("Switching & access technologies summary", ["Technology", "Unit / Channels", "Rate / Key Number", "Mode"], [
   ["ISDN BRI", "$2B + D$", r"$144\text{ kbps}$ ($192\text{ kbps}$ line)", "Circuit + Signaling"],
   ["ISDN PRI (E1 / T1)", "$30B+D$ / $23B+D$", r"$2.048$ / $1.544\text{ Mbps}$", "TDM Digital Trunk"],
   ["ATM", "Fixed cell", "**53 B** (5 B hdr + 48 B payload)", "Virtual Circuit"],
   ["DSSS / CDMA", "Chips per bit", r"$\text{PG} = W_{\text{ss}}/R_b = T_b/T_c$", "Spread Spectrum"],
 ])),
]

EX = [
 ex("ISDN BRI vs E1 PRI channel rates",
    r"Verify the total user payload and line rate of an E1 (32-timeslot) trunk used in Nepal and Europe.",
    [r"E1 has $32$ timeslots of $64\text{ kbps}$ each: $32 \times 64\text{ kbps} = 2048\text{ kbps} = 2.048\text{ Mbps}$.",
     r"Slot 0 = framing/sync, Slot 16 = $64\text{ kbps}$ D-channel signaling, remaining $30$ slots = $30B$ user channels ($30 \times 64 = 1920\text{ kbps}$)."],
    "Nepal/ITU-T uses E1 ($30B+D = 2.048\text{ Mbps}$); North America uses T1 ($23B+D = 1.544\text{ Mbps}$)."),
 ex("DSSS Processing Gain in dB",
    r"A DSSS system transmits data at $R_b = 10\text{ kbps}$ using a PN chip rate of $1.28\text{ Mcps}$. Find the processing gain in linear and dB.",
    [r"$\text{PG} = \frac{1.28 \times 10^6}{10 \times 10^3} = 128$ chips/bit.",
     r"$\text{PG}_{\text{dB}} = 10\log_{10}(128) \approx 21.07\text{ dB}$."],
    "Higher processing gain allows signals to be recovered even *below* the thermal noise floor!"),
 ex("ATM cell overhead percentage",
    r"Calculate the header overhead percentage of an ATM 53-byte cell.",
    [r"Header $= 5\text{ B}$, total cell $= 53\text{ B}$.",
     r"Overhead $= \frac{5}{53} \times 100\% \approx 9.43\%$ (payload efficiency $= 48/53 \approx 90.57\%$)."],
    "ATM's 53-byte size was a famous ITU compromise between Europe's 32-byte and US's 64-byte payload proposals."),
]

replace(P, "9.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing BRI D-channel ($16\text{ kbps}$) with PRI D-channel ($64\text{ kbps}$).**",
  r"**Mixing up E1 ($30B+D$, $2.048\text{ Mbps}$) and T1 ($23B+D$, $1.544\text{ Mbps}$).**",
  r"**Forgetting ATM cell breakdown: 5 B header + 48 B payload = 53 B total.**",
 ],
 bigPicture=r"Data switching bridged legacy voice trunks and modern broadband: ISDN digitized copper access, ATM proved fast fixed-cell virtual-circuit switching, and spread spectrum unlocked jam-resistant CDMA wireless.",
 keyPoints=[
  r"Circuit switching 3 phases: Establishment, Data Transfer, Disconnection; ATM = 53 B cells (5 hdr + 48 payload).",
  r"ISDN B-channel = $64\text{ kbps}$; BRI = $2B+D$ ($144\text{ kbps}$); PRI E1 = $30B+D$ ($2.048\text{ Mbps}$), T1 = $23B+D$ ($1.544\text{ Mbps}$).",
  r"Spread spectrum Processing Gain: $\text{PG} = W_{\text{ss}}/R_b = T_b/T_c$, $\text{PG}_{\text{dB}} = 10\log_{10}(\text{PG})$.",
 ])

# ============================ 9.5 IP switching ============================
S = [
 sec("IPv4 header mechanics and why IP switching emerged", [
  r"Traditional Layer-3 IP routers perform **longest-prefix-match** lookup in software/TCAM on every packet, decrement `TTL`, and recompute the **IPv4 header checksum** (validating *only* the $20\text{–}60\text{ B}$ IP header, length $= \text{IHL}\times 4$, never the payload). In the 1990s, ATM hardware switches forwarded fixed labels orders of magnitude faster than IP routers — motivating **IP Switching** (Ipsilon) to marry IP routing intelligence with fast Layer-2 label switching.",
 ]),

 sec("Ipsilon IP Switching: IFMP and GSMP", [
  r"Ipsilon's IP Switch stacked an IP routing controller directly atop an ATM switch fabric using two protocols: **IFMP (Ipsilon Flow Management Protocol)** detects long-lived IP flows (e.g., FTP/video streams) and maps them onto dedicated ATM Virtual Circuits (`VPI/VCI`) so subsequent packets bypass the slow IP router completely; **GSMP (General Switch Management Protocol)** is the master–slave control protocol letting the IP controller configure switch port tables, statistics, and multicast directly on the ATM hardware.",
 ]),

 sec("MPLS (Multiprotocol Label Switching): Layer 2.5 forwarding", [
  r"IETF generalized IP switching across *all* link layers (Ethernet, SONET, ATM, PPP) as **MPLS** — operating at **Layer 2.5** by inserting a **32-bit (4-byte) MPLS shim header** between L2 and L3:",
  r"$$\text{MPLS Shim (32 bits)} = \text{20-bit Label} + \text{3-bit TC (QoS)} + \text{1-bit S (Bottom of Stack)} + \text{8-bit TTL} \tag{9.10}$$",
  r"At the network edge, an **Ingress LER (Label Edge Router)** classifies the packet into a **FEC (Forwarding Equivalence Class)** and **PUSHes** a label. Inside the ISP backbone, **Core LSRs (Label Switch Routers)** never inspect the IP header — they do an $O(1)$ exact-match **SWAP** of the 20-bit label along a **Label Switched Path (LSP)** (distributed via LDP or RSVP-TE). At the exit, the **Egress LER** **POPs** the label (or the penultimate router does via **PHP**). MPLS powers ISP Traffic Engineering, Fast Reroute, and Layer-3 MPLS VPNs.",
 ], diagram="mpls_shim", table=tab("MPLS router roles and label actions", ["Router", "Location", "Label Action", "Lookup performed"], [
   ["**Ingress LER**", "Edge (entry)", "**PUSH** label", "IP routing / FEC classification"],
   ["**Core LSR**", "Backbone core", "**SWAP** label", "Fast exact-match LFIB label lookup"],
   ["**Egress LER**", "Edge (exit)", "**POP** label", "Forward native IP packet to customer"],
 ])),
]

EX = [
 ex("MPLS shim header field decoding",
    r"An MPLS shim header is 32 bits wide. What is the maximum number of distinct labels in a single shim, and what does `S = 1` indicate?",
    [r"The Label field is $20$ bits wide $\implies 2^{20} = 1{,}048{,}576$ possible labels ($0\text{–}15$ are reserved).",
     r"`S = 1` (**Bottom of Stack**) signals that this is the innermost MPLS label and the native IP payload follows immediately (MPLS supports stacked labels for VPNs!)."],
    "Shim = 20 Label + 3 TC + 1 S + 8 TTL = 32 bits."),
 ex("IPv4 IHL and header checksum behavior",
    r"An IPv4 packet arrives with `IHL = 7` and `TTL = 10`. Find the header length in bytes, options length, and state what changes at the next router.",
    [r"Header length $= \text{IHL} \times 4 = 7 \times 4 = 28\text{ bytes}$ ($20\text{ B}$ mandatory + $8\text{ B}$ options).",
     r"At the next router, `TTL` decrements to $9$, so the **IPv4 Header Checksum MUST be recomputed** (payload is untouched)."],
    "Valid `IHL` spans $5$ ($20\text{ B}$) to $15$ ($60\text{ B}$)."),
 ex("IFMP vs GSMP roles",
    r"In an Ipsilon IP Switch, which protocol binds an IP flow to an ATM VCI, and which protocol programs the ATM switch hardware?",
    [r"**IFMP (Flow Management)** associates IP flows with ATM VCs between adjacent nodes.",
     r"**GSMP (Switch Management)** controls the underlying ATM switch fabric (port/table setup)."],
    "F = Flow (IFMP); S = Switch hardware (GSMP)."),
]

replace(P, "9.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Swapping IFMP (flow-to-VC mapping) and GSMP (ATM switch control).**",
  r"**Claiming MPLS core LSRs do IP longest-prefix lookup.** LSRs only **SWAP** fixed 20-bit labels; only edge LERs do IP lookup.",
  r"**Thinking IPv4 header checksum covers TCP/UDP payload.** It protects *only* the IPv4 header.",
 ],
 bigPicture=r"IP Switching and MPLS combine the global intelligence of IP routing with the blazing speed and traffic-engineering precision of fixed-label switching — forming the Layer-2.5 backbone of modern telecom carriers.",
 keyPoints=[
  r"IPv4 header $= \text{IHL}\times 4$ ($20\text{–}60\text{ B}$); header checksum covers header only and updates every hop.",
  r"Ipsilon IP Switching: IFMP (Flow Management) + GSMP (Switch Management).",
  r"MPLS = Layer 2.5; 32-bit shim = 20 Label + 3 TC + 1 S + 8 TTL; LER = Push/Pop, LSR = Swap.",
 ])

# ============================ 9.6 Soft switching ============================
S = [
 sec("NGN and Softswitch architecture: separating control from media", [
  r"Legacy PSTN switches fused call-control software and TDM switching hardware inside one proprietary monolithic box. **Next-Generation Networks (NGN)** and **Softswitches** break that monolith into clean open layers: the **Media Gateway Controller (MGC / Softswitch / Call Agent)** runs call intelligence, routing, and billing on commodity servers, while the **Media Gateway (MG)** converts TDM voice trunks into IP packets, and the **Signaling Gateway (SG)** bridges legacy SS7 to IP (**SIGTRAN**). The MGC commands the MG over **MGCP** or **Megaco / H.248**.",
 ], diagram="softswitch"),

 sec("VoIP protocols: SIP, H.323, RTP/RTCP and ENUM", [
  r"Real-time **VoIP** separates **signaling** (setting up and tearing down calls) from **media transport** (carrying voice samples). Signaling uses **SIP (Session Initiation Protocol)** — lightweight, HTTP-like text messages (`INVITE`, `200 OK`, `ACK`, `BYE` on UDP/TCP 5060) — or legacy ITU-T **H.323** (binary). Voice media ALWAYS runs over **UDP + RTP (Real-time Transport Protocol)** (never TCP, because TCP retransmissions destroy real-time audio with jitter/latency!), paired with **RTCP** for QoS feedback (packet loss, jitter). Per **ITU-T G.114**, one-way VoIP delay must stay **$< 150\text{ ms}$** for crisp toll-quality conversation (acceptable up to $400\text{ ms}$).",
  r"To route a standard telephone number (E.164 like `+977-1-4251234`) directly to a SIP/IP URI over the Internet, **ENUM (RFC 6116)** reverses the digits, separates them with dots under `e164.arpa`, and queries DNS **NAPTR** records.",
 ]),

 sec("Broadband access: xDSL (ADSL / VDSL) and DMT modulation", [
  r"**xDSL** unlocks megabits per second over ordinary copper twisted-pair phone lines by using frequencies *above* the $0\text{–}4\text{ kHz}$ POTS voice band (separated by a low-pass **splitter**). **ADSL** is *asymmetric* (much faster downstream than upstream, matching web browsing), using **$25\text{ kHz–}1.1\text{ MHz}$** ($2.2\text{ MHz}$ in ADSL2+) via **DMT (Discrete Multi-Tone)** — an OFDM-like scheme dividing spectrum into $4.3125\text{ kHz}$ subchannels loaded with adaptive QAM bits. **VDSL / VDSL2** pushes $50\text{–}100+\text{ Mbps}$ by shortening the copper loop to **$< 1.2\text{ km}$** (Fiber-to-the-Cabinet, FTTC), while **FTTH/GPON** brings optical fiber all the way to the subscriber.",
 ], table=tab("VoIP & NGN protocol roles", ["Protocol", "Layer / Transport", "Primary Role"], [
   ["**SIP**", "UDP/TCP 5060", "Text-based VoIP call setup (`INVITE`/`ACK`/`BYE`)"],
   ["**RTP / RTCP**", "UDP (even/odd ports)", "Real-time voice/video delivery & QoS stats"],
   ["**MGCP / H.248**", "UDP/TCP/SCTP", "MGC (Softswitch) controlling Media Gateway"],
   ["**ENUM**", "DNS (NAPTR)", r"Maps E.164 phone number $\to$ SIP/IP URI (`e164.arpa`)"],
 ])),
]

EX = [
 ex("ENUM phone-to-DNS domain conversion",
    r"Convert the Nepali E.164 number `+977-1-4251234` into its ENUM DNS query domain.",
    [r"Strip `+` and hyphens: `97714251234`.",
     r"Reverse all digits and insert dots: `4.3.2.1.5.2.4.1.7.7.9`.",
     r"Append `.e164.arpa` → **`4.3.2.1.5.2.4.1.7.7.9.e164.arpa`** (queried for `NAPTR` record)."],
    "ENUM = strip non-digits, reverse digits with dots, append `.e164.arpa`."),
 ex("Why VoIP rejects TCP for voice media",
    r"Why does VoIP send voice frames over UDP + RTP rather than TCP?",
    [r"TCP enforces strict ordered delivery via retransmission; a single lost voice packet stalls all subsequent packets (head-of-line blocking), pushing latency past ITU-T G.114's $150\text{ ms}$ budget.",
     r"UDP + RTP delivers fresh audio immediately and lets the codec conceal an occasional $20\text{ ms}$ lost packet cleanly."],
    "In real-time audio, a *late* packet is worse than a *dropped* packet."),
 ex("ADSL DMT subchannel count",
    r"Standard ADSL spans roughly $1.104\text{ MHz}$ with DMT subchannel spacing $\Delta f = 4.3125\text{ kHz}$. How many total subchannels fit in this band?",
    [r"$\text{Subchannels} = \frac{1{,}104\text{ kHz}}{4.3125\text{ kHz}} = 256$ subchannels (channels 0–5 reserved for POTS voice/guard; 6–31 upstream; 32–255 downstream)."],
    r"Remember $\Delta f = 4.3125\text{ kHz}$ and asymmetric channel allocation in ADSL."),
]

replace(P, "9.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Saying VoIP voice media runs over TCP.** Media runs over **UDP + RTP**; SIP signaling may use UDP or TCP.",
  r"**Confusing MGCP/H.248 (MGC↔MG) with SIP (end-to-end call signaling).**",
  r"**Forgetting ITU-T G.114 delay limit ($<150\text{ ms}$ preferred, $400\text{ ms}$ max).**",
 ],
 bigPicture=r"Softswitching completed telecom's leap from circuit-switched copper to all-IP Next-Generation Networks: decoupling call control (MGC) from media (MG), carrying toll-quality voice over SIP + RTP/UDP, and turning legacy phone wires into broadband via DMT xDSL.",
 keyPoints=[
  r"Softswitch (MGC) controls Media Gateway via MGCP / H.248 (Megaco); SIGTRAN bridges SS7 over IP.",
  r"VoIP uses SIP/H.323 for signaling and UDP + RTP/RTCP for media; ITU-T G.114 one-way delay $< 150\text{ ms}$.",
  r"ENUM maps E.164 numbers to SIP URIs via DNS NAPTR under `e164.arpa`.",
  r"ADSL: POTS $0\text{–}4\text{ kHz}$, data $25\text{ kHz–}1.1\text{ MHz}$ via DMT ($\Delta f = 4.3125\text{ kHz}$); VDSL = $50\text{–}100+\text{ Mbps}$ over $<1.2\text{ km}$.",
 ])
