import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch10.json"


# ============================ 10.4 Project management ============================
S = [
 sec("Project lifecycle, organization structures and leadership", [
  r"Every engineering project moves through five PMI process groups: **Initiation** (charter, feasibility), **Planning** (WBS, schedule, budget, risk), **Execution**, **Monitoring & Controlling**, and **Closure** (handover, lessons learned). How authority is shared depends on the **organization structure**: in a **Functional** org, the department head holds power; in a **Projectized** org, the Project Manager (PM) has full authority; in a **Matrix** org (Weak, Balanced, Strong), staff report to both a functional manager and a PM.",
  r"Project teams also require **Risk Management** (Identify → Assess probability × impact → Respond via **Avoid, Transfer, Mitigate, Accept**) and **Quality Management** (**QA** = process-oriented defect prevention; **QC** = product-oriented defect inspection, ISO 9001).",
 ]),

 sec("Contracts, tendering, bonds and liquidated damages", [
  r"Engineering procurement in Nepal (governed by the **Public Procurement Act 2063**) uses competitive **tendering** (Open National/International Bidding, Sealed Quotation, Direct Procurement) and standard contract types: **Lump-Sum (Fixed Price)** (risk on contractor), **Unit-Rate / BOQ** (paid per measured quantity — common in civil/telecom builds), **Cost-Plus** (risk on owner, used for uncertain R&D), and **Turnkey / EPC** (single contractor designs, procures, and builds).",
  r"Contracts protect the owner through financial securities and delay clauses:",
  r"$$\text{Bid Bond} = 2\text{–}3\%, \quad \text{Performance Bond} = 5\%, \quad \text{Liquidated Damages} = 0.05\%/\text{day}\;(\max 10\%) \tag{10.8}$$",
  r"A **Bid Bond (Bid Security)** applies *before* contract award (forfeited if the winning bidder walks away); a **Performance Bond** applies *after* award (guarantees completion). **Retention Money** ($5\%$) is withheld from interim bills until the Defect Liability Period expires. **Liquidated Damages (LD)** are a pre-agreed genuine estimate of daily delay loss (not an arbitrary penalty). **CAR (Contractor's All Risks)** insurance covers physical loss/damage to works and third-party liability on site.",
 ], table=tab("Contract securities and risk clauses", ["Instrument", "Typical Rate", "When Applied", "Purpose"], [
   ["**Bid Bond**", "$2\\text{–}3\\%$", "Before award (with bid)", "Prevents winning bidder from backing out"],
   ["**Performance Bond**", "$5\\%$", "After award (at signing)", "Guarantees satisfactory completion"],
   ["**Liquidated Damages**", "$0.05\\%$/day ($\\max 10\\%$)", "During contractor delay", "Pre-agreed compensation for delay"],
   ["**CAR Insurance**", "Project-specific", "Construction phase", "Covers site damage & third-party liability"],
 ])),

 sec("Dispute resolution: negotiation, mediation and arbitration", [
  r"Construction and engineering disputes escalate cleanly through four tiers: **Negotiation** (direct between parties, cheapest and fastest) → **Mediation / Conciliation** (neutral facilitator, non-binding) → **Arbitration** (independent arbitrator(s) issue a legally **binding** award, faster and private compared to court) → **Litigation** (formal court trial, slowest and costliest).",
 ]),
]

EX = [
 ex("Liquidated damages calculation",
    r"A Rs. $20\text{ million}$ telecom tower contract specifies LD at $0.05\%$ per day (capped at $10\%$). If the contractor finishes $40$ days late, calculate the LD deducted.",
    [r"Daily LD $= 0.05\% \times 20{,}000{,}000 = 0.0005 \times 20{,}000{,}000 = \text{Rs. }10{,}000$/day.",
     r"For $40$ days: $40 \times 10{,}000 = \text{Rs. }400{,}000$ ($2\%$ of contract value, well below the $10\%$ cap of Rs. $2\text{ M}$)."],
    r"Check the $10\%$ ceiling (reached at $200$ days of delay at $0.05\%$/day)."),
 ex("Bid Bond vs Performance Bond timing",
    r"A contractor wins a tender but refuses to sign the contract agreement. Which security does the owner forfeit?",
    [r"Since the contract has not yet been signed, the contractor has submitted a **Bid Bond ($2\text{–}3\%$)**, NOT a Performance Bond.",
     r"The owner forfeits the **Bid Bond** and moves to the second-lowest responsive bidder."],
    "Bid Bond = pre-award; Performance Bond = post-award."),
 ex("Choosing contract type for incomplete scope",
    r"An emergency post-earthquake power restoration must start immediately before full drawings or quantities are finalized. Which contract type fits best?",
    [r"Lump-sum fails because scope is unknown; **Cost-Plus** (or Unit-Rate with provisional sums) allows immediate mobilization while reimbursing actual verified costs plus a fixed fee."],
    "Fixed price = well-defined scope (risk on contractor); Cost-Plus = urgent/uncertain scope (risk on owner)."),
]

replace(P, "10.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing Bid Bond (before award, $2\text{–}3\%$) with Performance Bond (after award, $5\%$).**",
  r"**Calling Liquidated Damages a 'penalty'.** Legally, LD is a pre-agreed *genuine pre-estimate of loss*, capped at $10\%$.",
  r"**Confusing QA (process-focused prevention) with QC (product-focused inspection).**",
 ],
 bigPicture=r"Project management bridges engineering design and real-world delivery — structuring teams, allocating financial risk cleanly through contracts and bonds, insuring works via CAR, and resolving disputes before they stall execution.",
 keyPoints=[
  r"Bid Bond $= 2\text{–}3\%$ (pre-award); Performance Bond $= 5\%$ (post-award); LD $= 0.05\%$/day ($\max 10\%$).",
  r"CAR = Contractor's All Risks insurance; QA prevents defects (process), QC detects defects (product).",
  r"Dispute escalation: Negotiation → Mediation (non-binding) → Arbitration (binding) → Litigation.",
 ])

# ============================ 10.5 Engineering professional practice ============================
S = [
 sec("Professional ethics, liability and intellectual property", [
  r"Engineering is a **profession**, not merely a trade, because public safety, health, and welfare rest on every bridge, grid, and medical device engineers sign off. Core **engineering ethics** hold public safety paramount, mandate practicing strictly within one's area of competence, require disclosing **conflicts of interest**, and forbid bribery, plagiarism, or falsifying test data. **Professional negligence** (breach of the duty of care causing foreseeable harm) creates civil **tort liability** (and criminal liability in gross negligence).",
  r"**Intellectual Property (IP)** protects engineering innovation: **Patents** protect novel technical inventions (typically 20 years globally), **Copyright** protects software code/manuals/drawings, **Trademarks** protect brand marks, and **Trade Secrets** protect undisclosed proprietary formulas/processes.",
 ]),

 sec("Business entities in Nepal and engineering institutions (NEA vs NEC)", [
  r"Under Nepal's **Companies Act 2063 (as amended)**, engineering firms incorporate as **Sole Proprietorship**, **Partnership**, **Private Limited Company** (**$1\text{–}101$ shareholders** — amended up from the older cap of 50; shares not offered to the public), or **Public Limited Company** (**$\ge 7$ shareholders**, no upper limit, can issue IPO shares).",
  r"Never confuse Nepal's two apex engineering bodies: the **Nepal Engineers' Association (NEA)**, established in **2024 BS (1968 AD)**, is a **voluntary professional association** promoting engineers' welfare and continuing education (governed by a **25-member Executive Committee** elected every 2 years). By contrast, the **Nepal Engineering Council (NEC)**, established under the **NEC Act 2055 (1999 AD)**, is the **statutory government regulatory body** that licenses engineers and accredits colleges (Section 10.6).",
 ], table=tab("NEA vs NEC in Nepal", ["Feature", "NEA (Nepal Engineers' Association)", "NEC (Nepal Engineering Council)"], [
   ["Established", "**2024 BS (1968 AD)**", "**2055 BS (1999 AD)** (Act)"],
   ["Legal nature", "Voluntary professional association", "**Statutory regulatory body**"],
   ["Core mandate", "Member welfare, CPD, advocacy", "Licensing, exam, accreditation, discipline"],
   ["Governing body", "25-member Executive Committee", "Statutory Council (Chair, VC, Registrar, members)"],
 ])),

 sec("Occupational Health and Safety (OHS) and Hierarchy of Controls", [
  r"Every workplace hazard — high-voltage panels, RF radiation, chemical solder fumes, working at heights — must be controlled using the internationally standardized **5-tier OHS Hierarchy of Controls**, ordered strictly from **most effective** to **least effective**:",
  r"$$\text{1. Elimination} \to \text{2. Substitution} \to \text{3. Engineering Controls} \to \text{4. Administrative Controls} \to \text{5. PPE} \tag{10.9}$$",
  r"**PPE (Personal Protective Equipment)** — helmets, insulated gloves, goggles — is ALWAYS the **last resort**, because it does not remove the hazard and fails instantly if worn improperly. **EIA (Environmental Impact Assessment)** and **IEE (Initial Environmental Examination)** evaluate environmental impacts before major infrastructure projects proceed.",
 ], diagram="ohs_hierarchy"),
]

EX = [
 ex("Applying the OHS Hierarchy of Controls",
    r"An electronics factory uses a toxic lead-based solder paste. Rank these actions from most to least effective: (a) giving workers respirators, (b) switching to RoHS lead-free solder, (c) installing fume-extraction hoods, (d) rotating worker shifts.",
    [r"1. Switch to lead-free solder → **Substitution** (most effective here).",
     r"2. Fume-extraction hoods → **Engineering Control**.",
     r"3. Rotating shifts → **Administrative Control**.",
     r"4. Respirators → **PPE** (least effective / last resort)."],
    "Always push controls as high up the inverted pyramid as practical before relying on PPE."),
 ex("Nepal Private Ltd vs Public Ltd shareholder limits",
    r"A tech startup in Kathmandu has 65 engineer-shareholders and wants to remain a Private Limited company without going public. Is this legal under Nepal's amended Companies Act?",
    [r"Yes! Nepal's Companies Act amended the Private Limited shareholder ceiling from $50$ up to **$101$** ($1\text{–}101$ shareholders).",
     r"A Public Limited company requires **at least $7$** shareholders with no upper limit."],
    r"Private Ltd: $1\text{–}101$; Public Ltd: $\ge 7$ (unlimited)."),
 ex("NEA vs NEC exam distinction",
    r"Which organization legally grants an engineering license to practice in Nepal and can strike an engineer off the register for misconduct?",
    [r"**NEC (Nepal Engineering Council)** — statutory regulator under NEC Act 2055.",
     r"NEA is a voluntary professional society and has no statutory licensing or deregistration power."],
    "NEA = Association (2024 BS); NEC = Council / Regulator (2055 BS)."),
]

replace(P, "10.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Confusing NEA (2024 BS, voluntary association) with NEC (2055 BS, statutory regulator).**",
  r"**Using the outdated Private Ltd cap of 50 shareholders.** Under Nepal's amended Companies Act, the cap is **$101$**.",
  r"**Picking PPE as the primary safety control.** PPE is strictly the **last resort** in the OHS Hierarchy of Controls.",
 ],
 bigPicture=r"Technical mastery alone does not make a licensed engineer: professional ethics, legal literacy, Nepal's corporate and institutional frameworks, and systematic OHS safety engineering protect both the public and your career.",
 keyPoints=[
  r"Nepal Companies Act: Private Ltd $= 1\text{–}101$ shareholders; Public Ltd $\ge 7$ (no upper limit).",
  r"NEA = voluntary association (est. 2024 BS / 1968 AD, 25-member EC); NEC = statutory regulator (2055 BS / 1999 AD).",
  r"OHS Hierarchy: Elimination $\to$ Substitution $\to$ Engineering $\to$ Administrative $\to$ PPE (last resort).",
 ])

# ============================ 10.6 Engineering Regulatory Body — NEC Act 2055 (First Amendment, 2079) ============================
S = [
 sec("Legal status, key dates and statutory mandate of NEC", [
  r"The **Nepal Engineering Council (NEC)** was enacted by Parliament under the **Nepal Engineering Council Act, 2055 BS (1999 AD)**, coming into force on **2056-06-01 BS**, and substantially modernized by the **First Amendment, 2079 BS**, effective **2079-06-04 BS**. Under **Section 4**, NEC is an **autonomous corporate body with perpetual succession** and its own corporate seal (it can sue, be sued, and hold property independently). Under **Section 3**, its central office sits in the **Kathmandu Valley** with authority to establish **provincial offices**; its liaison ministry with the Government of Nepal (GoN) is the **Ministry of Physical Infrastructure and Transport** (**Section 36**).",
  r"NEC's four core statutory pillars are: (1) maintaining the national register of qualified engineers, (2) conducting mandatory national **licensing examinations**, (3) enforcing the **professional code of conduct** and disciplinary sanctions, and (4) granting **prior recognition/accreditation** to engineering academic programs.",
 ]),

 sec("Council composition, qualifications, tenure and disqualifications", [
  r"Key Council leadership serves a **$4$-year term**. Under the 2079 First Amendment, the **Chairperson** (appointed by GoN, **$\ge 15$ years** engineering experience), **Vice-Chairperson** (appointed by GoN, **$\ge 10$ years** experience), and **Registrar** (appointed by GoN through **open competition**, **$\ge 10$ years** experience, **$4$-year term**, serving as Member-Secretary) lead the Council.",
  r"Broader Council membership guarantees federal, gender (**minimum $4$ women** across the Council!), academic, and professional representation: **$7$ provincial members** appointed by GoN ($\ge 7$ years exp, **$\ge 3$ women**), **$2$ Council-nominated members** ($\ge 7$ years exp, **$\ge 1$ woman**), **$5$ NEA-elected members**, the **NEA President** (ex-officio), an **IOE representative**, a **campus chief**, and a **university representative**.",
  r"**Disqualifications:** a person cannot serve on the Council if they are a **non-Nepali citizen**, hold **foreign Permanent Residency (PR)**, are **insolvent (bankrupt)**, or have been convicted and sentenced to **$\ge 3$ years imprisonment**. Missing **$3$ consecutive Council meetings** without valid notice terminates membership.",
 ], table=tab("NEC Council Composition & Experience (2079 Amendment)", ["Role / Category", "Count", "Appointed / Elected By", "Min. Exp & Special Rules"], [
   ["Chairperson", "1", "Government of Nepal", r"$\ge 15\text{ yrs}$ exp; $4\text{-yr}$ term; casting vote"],
   ["Vice-Chairperson", "1", "Government of Nepal", r"$\ge 10\text{ yrs}$ exp; $4\text{-yr}$ term"],
   ["Registrar (Member-Sec.)", "1", "GoN (**open competition**)", r"$\ge 10\text{ yrs}$ exp; $4\text{-yr}$ term"],
   ["Provincial Members", "7", "Government of Nepal", r"$\ge 7\text{ yrs}$ exp; **$\ge 3$ women**"],
   ["Nominated Members", "2", "Council", r"$\ge 7\text{ yrs}$ exp; **$\ge 1$ woman** (total min women = 4)"],
   ["NEA Elected + President", "5 + 1", "NEA elections / ex-officio", "Professional representation"],
   ["Academic Representatives", "3", "IOE, Campus Chief, University", "Academic quality oversight"],
 ])),

 sec("Governance, licensing exams (Sec 14), prior recognition (Sec 21A) and penalties (Sec 30)", [
  r"**Meetings & Accountability:** the Council must convene **at least $4$ times per year** with a **quorum of more than $50\%$** ($> 50\%$) of total members; decisions pass by simple majority, with the Chairperson exercising a **casting vote** on a tie. Under **Section 37A**, NEC submits its **annual report** to GoN by the **end of Ashoj** each year. If GoN ever dissolves a failing Council (**Section 31**), a new Council must be constituted within **$3$ months**.",
  r"**Licensing Exam & Prior Accreditation:** the 2079 Amendment made passing the national **NEC licensing examination** mandatory before registration, requiring NEC to conduct the exam **at least $2$ times per year** (**Section 14**). Under **Section 21A**, every university or college **MUST obtain NEC recognition BEFORE admitting students or teaching engineering programs** (closing the historical loophole of unrecognized graduates).",
  r"**Discipline, Appeals & Section 30 Penalties:** striking an engineer off the register requires a **$\frac{2}{3}$ majority** (**Section 18**) after granting a fair **right to defend** (**Section 19**); a removed engineer may apply for **re-registration after $\ge 1$ year** (**Section 20**). Under **Section 30A**, any aggrieved party may file an **appeal to the High Court within $35$ days**. **Section 30** enforces two distinct penalties:",
  r"$$\text{Unregistered practice: } \le \text{Rs. }10{,}000 \text{ or } 3\text{ mo jail (or both)}; \qquad \text{Other Act violations: } \le \text{Rs. }25{,}000 \text{ fine} \tag{10.10}$$",
 ], table=tab("Quick-Reference Statutory Numbers (NEC Act 2055 / 2079)", ["Provision", "Section", "Exact Legal Rule / Threshold"], [
   ["Autonomous corporate body", "Sec 4", "Perpetual succession & separate seal"],
   ["Meetings & Quorum", "Act", r"$\ge 4$/year; Quorum $> 50\%$; Chair has casting vote"],
   ["Licensing examination", "Sec 14", r"Mandatory; conducted **$\ge 2$ times/year**"],
   ["Prior college recognition", "Sec 21A", "Must obtain NEC recognition **before** teaching"],
   ["Removal from register", "Sec 18 / 19", r"**$\frac{2}{3}$ majority** + right to defend"],
   ["Re-registration wait", "Sec 20", r"After **$\ge 1$ year** from removal"],
   ["Unregistered practice penalty", "Sec 30", r"Up to **Rs. 10,000** and/or **3 months** jail"],
   ["Other violations penalty", "Sec 30", r"Up to **Rs. 25,000** fine"],
   ["Judicial appeal", "Sec 30A", "**High Court** within **35 days**"],
   ["Dissolution / Annual report", "Sec 31 / 37A", "New Council in **3 months**; report by **end of Ashoj**"],
 ])),
]

EX = [
 ex("Section 30 penalty distinction trap",
    r"An unregistered graduate signs official engineering drawings in Nepal, while a separate college violates another provision of the NEC Act. What are the maximum statutory penalties under Section 30?",
    [r"Practicing engineering without NEC registration: fine up to **Rs. 10,000**, imprisonment up to **3 months**, or **both**.",
     r"Violating other provisions of the Act: fine up to **Rs. 25,000**."],
    "Don't swap them! Unregistered practice = Rs. 10,000 / 3 mo jail; Other violations = Rs. 25,000."),
 ex("Council quorum and register removal majority",
    r"If the Council has 20 active members, what is the minimum attendance for a valid quorum, and how many votes are needed to remove an engineer from the register under Section 18?",
    [r"Quorum requires **more than $50\%$** ($> 10$) → at least **$11$ members**.",
     r"Register removal (Sec 18) requires a **$\frac{2}{3}$ majority** of total members → $\lceil \frac{2}{3}\times 20 \rceil = 14$ votes."],
    r"Quorum is strictly $> 50\%$ (not $\ge 50\%$); removal is $\frac{2}{3}$ majority after Section 19 hearing."),
 ex("2079 First Amendment key changes",
    r"List four major reforms introduced by the First Amendment (2079-06-04 BS) to the NEC Act 2055.",
    [r"1. Mandatory national **licensing exam** held **$\ge 2$ times/year** (Sec 14).",
     r"2. **Registrar** appointed via **open competition** ($\ge 10\text{ yrs}$ exp, $4$-yr term).",
     r"3. **Prior NEC recognition** required *before* colleges teach engineering courses (Sec 21A).",
     r"4. **Minimum $4$ women** on Council ($3$ provincial + $1$ nominated) and **High Court appeal within $35$ days** (Sec 30A)."],
    "These 2079 Amendment provisions are the highest-yield legal questions on the NEC AEiE exam!"),
]

replace(P, "10.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Swapping Section 30 fines.** Unregistered practice is up to **Rs. 10,000** (and/or 3 months jail); *other* violations are up to **Rs. 25,000**.",
  r"**Saying appeals go to the Supreme Court or within 30 days.** Section 30A specifies the **High Court within $35$ days**.",
  r"**Forgetting the experience ladder:** Chair $\ge 15\text{ yrs}$, Vice-Chair & Registrar $\ge 10\text{ yrs}$, Provincial/Nominated $\ge 7\text{ yrs}$.",
 ],
 bigPicture=r"The NEC Act 2055 and its landmark 2079 First Amendment form the legal backbone of engineering in Nepal — governing the Council that licenses you, the exam you are preparing for right now, college accreditation, and professional accountability.",
 keyPoints=[
  r"NEC Act 2055 (effective 2056-06-01), 1st Amendment 2079 (effective 2079-06-04); autonomous corporate body (Sec 4); liaison = Physical Infrastructure Ministry (Sec 36).",
  r"Officials ($4$-yr term): Chair ($\ge 15$ yrs), VC ($\ge 10$ yrs), Registrar (open competition, $\ge 10$ yrs); Provincial ($7$, $\ge 7$ yrs, $\ge 3$ women) + Nominated ($2$, $\ge 1$ woman) $\implies$ min $4$ women.",
  r"Meetings $\ge 4$/yr, quorum $> 50\%$, Chair casting vote; License exam $\ge 2$/yr (Sec 14); Prior college recognition (Sec 21A).",
  r"Removal = $\frac{2}{3}$ majority (Sec 18), right to defend (Sec 19), re-register $\ge 1$ yr (Sec 20), High Court appeal $35$ days (Sec 30A).",
  r"Sec 30 penalties: unregistered practice $\le$ Rs. 10,000 and/or 3 mo jail; other violations $\le$ Rs. 25,000; annual report by Ashoj (Sec 37A); new Council in 3 mo (Sec 31).",
 ])
