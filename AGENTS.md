# AGENTS.md — NEC AEiE Practice & Study Book (`nec-aeie-practice`)

> Concise handoff guide for AI agents working on this repo so you can start immediately without re-scanning the entire project.

## 1. Project Overview
- **Location:** `/home/lynx/dumbshit/nec-license`
- **Stack:** React 19 + TypeScript + Vite 6 + Tailwind CSS v4 + KaTeX (`katex`) + `lucide-react`
- **Purpose:** Nepal Engineering Council (NEC) **AEiE** (Electronics, Communication & Information Engineering) licence exam preparation app — includes mock exams, practice sets, analytics, and an interactive **Study Book** covering all **10 chapters / 60 subtopics** (`1.1`–`10.6`).
- **Build & Dev:**
  - `npm run dev` — local Vite dev server
  - `npm run build` — runs `tsc -b && vite build` (must pass cleanly)
  - `python3 scripts/build_book.py` — validates and merges `scripts/book/ch01.json`–`ch10.json` into `public/study/syllabus.json`

## 2. Key Architecture & Files
### Frontend (`src/`)
- `src/types.ts` — Core types including `BookTable`, `BookCodeBlock` (`{ language?, caption?, snippet }`), `BookSection` (`{ heading, body[], analogy?, diagram?, table?, code? }`), `WorkedExample`, `StudySubtopic`, `StudyChapter`.
- `src/router.ts` — Zero-dependency History API router (`TAB_PATHS`, `slugifyChapter`, `getStudyPath`, `parsePathname`, `resolveStudyTarget`, `isPlainLeftClick`). Routes: `/` (Overview), `/mock-exam`, `/practice-sets`, `/study/<chapter-slug>/<subtopic-id>` (e.g. `/study/basic-electrical-and-electronics/1.1`), `/performance` (aliases `/analytics`, `/mock`, `/sets`, `/study/<chapter-slug>`).
- `src/components/StudyHubView.tsx` — Textbook-style Study Book reader: URL-synced chapter/subtopic routing, desktop sticky collapsible TOC + **mobile slide-over left drawer** (floating/header `Contents` button + touch swipe-right from left edge to open / swipe-left to close), **clickable chapters** (clicking a chapter jumps directly to its first subtopic while the chevron toggles expand/collapse), progress tracking, prev/next nav, search, "Big Picture", numbered sections (`{id}.{n}`), **per-section SVG diagrams rendered directly under each section heading (above prose)**, tables, code blocks, analogies, worked examples, common mistakes, formula sheet, key points & exam tips.
- `src/components/MathText.tsx` — Renders KaTeX inline (`$...$`, wraps cleanly at operators on mobile), block (`$$...$$` with non-overlapping `\tag{}` and contained horizontal scroll on mobile), `**bold**`, and inline `` `code` ``.
- `src/components/SyllabusDiagram.tsx` — Primary SVG diagram registry (`DIAGRAMS`), merges `EXTRA_DIAGRAMS` via `DIAGRAMS[id] ?? EXTRA_DIAGRAMS[id]`, and includes a **tap-to-expand fullscreen zoom lightbox** for inspecting detailed diagrams on mobile. Contains Chapter 1–2 diagrams (`drift, source, vi, mpt, bands, series_parallel, kirchhoff, star_delta`) plus legacy keys (`1.1, 1.2, 1.4, 1.6, 2.2, 2.3, 4.1, 4.5, 5.1, 6.3, 6.4, 6.6, 7.1, 9.1`).
- `src/components/diagramsExtra.tsx` — Extended SVG diagram registry (`EXTRA_DIAGRAMS`) with **62 custom diagrams** spanning Chapters 1–10:
  - Ch 1–2: `kmap, bus8085, mux, superposition, thevenin, power_triangle, sine, phasor, three_phase, rectifier, bjt_curves, mosfet, barkhausen, schmitt, opamp_inv, amp_classes, integrator`
  - Ch 3: `c_memory, pointer_struct, diamond, vtable`
  - Ch 4: `cache_addr, dma_io, nre_cost`
  - Ch 5: `cidr_subnet, tcp_handshake, rsa_sig`
  - Ch 6: `em_wave, s_to_z`
  - Ch 7: `acid_2pl, os_states, paging_tlb`
  - Ch 8: `chomsky, cohen_suth, proj_3d`
  - Ch 9: `telecom_timeline, mobile_gens, fading_map, diversity_comb, gsm_call_flow, tst_switch, ipv4_header, mpls_shim, softswitch, sip_call_flow, adsl_spectrum`
  - Ch 10: `draw_lettering, draw_pencils, draw_lines, draw_dimensioning, proj_taxonomy, proj_axonometric, proj_oblique, proj_perspective, ortho_proj, econ_cfd, econ_cashflows, econ_payback, econ_equiv_worth, econ_irr_profile, cpm_network, ohs_hierarchy`
- `src/components/TopNav.tsx` & `src/components/OverviewView.tsx` — Navigation labeled **Study book**; desktop top bar (`lg:`) + clean mobile single-row header with right-side **hamburger button** opening a slide-over right drawer (nav links, Add custom set, Export/Restore backup, Theme switcher, swipe-right to close).

### Book Content Pipeline (`scripts/` & `public/study/`)
- `scripts/book/ch01.json` … `ch10.json` — **Source of truth** for all 10 chapters (60 subtopics total).
- `scripts/book_base/ch01.json` … `ch10.json` — Original backup before the textbook rewrite (do not overwrite).
- `scripts/bk.py` — Helper library (`sec`, `ex`, `tab`, `replace`) used by chapter rewrite scripts. `replace(path, sid, **fields)` updates a subtopic in-place while preserving `id`, `code`, `title`, `summary`, `formulas`, and `examTips` unless explicitly overridden.
- `scripts/build_book.py` — Validates every subtopic (`>= 3` sections, `>= 1` body paragraph, `>= 2` worked examples, balanced `$`) and outputs `public/study/syllabus.json` (currently ~770.6 KB, ~80,021 words, 84 diagram embeds).
- Chapter rewrite scripts:
  - Ch 1: `scripts/rewrite_ch01_basic.py`, `scripts/ch01_2.py` … `scripts/ch01_6.py`
  - Ch 2–10: `scripts/ch02_a.py`, `scripts/ch02_b.py` … `scripts/ch10_a.py`, `scripts/ch10_b.py`
  - **DO NOT RUN `scripts/enhance_ch01_rest.py`** — obsolete, non-idempotent early script.

## 3. Current Status & Deep Expansion Log
- **Baseline complete:** All **60 / 60 subtopics** (Chapters 1–10) are written in textbook style and pass `python3 scripts/build_book.py` with 0 errors.
- **User-guided deep expansions completed:**
  - **9.1–9.6 Telecommunication & Soft Switching (Presentation & Comprehension Overhaul):** Preserved 100% of user-expanded syllabus coverage across all 6 subtopics (`9.1`–`9.6`), refactored dense paragraphs into crisp 1–2 sentence intros + structured `• **Label:**` bullets + 30 centered numbered display equations (`\tag{9.1}`–`\tag{9.30}`), converted `9.1` historical milestones into a dedicated chronological timeline section with visual SVG timeline, expanded `9.1.2` Mobile Wireless Generations (1G–6G) with full acronym expansions, core switching evolution, and visual chart, fixed raw/Unicode KaTeX glitches, added 9 intuitive analogies, synced `scripts/ch09_a.py` & `scripts/ch09_b.py` with `ch09.json`, and added 8 custom SVG diagrams (`telecom_timeline`, `mobile_gens`, `fading_map`, `diversity_comb`, `gsm_call_flow`, `ipv4_header`, `sip_call_flow`, `adsl_spectrum`).
  - **10.1 Engineering Drawing:** Added ISO 3098 lettering, 9H–9B pencils, ISO 128 lines & precedence, ISO 129 dimensioning, projection taxonomy, orthographic (4 quadrants, 1st vs 3rd angle), axonometric (isometric/dimetric/trimetric), oblique (cavalier/cabinet), and perspective (1/2/3-point) + 8 custom SVG diagrams.
  - **10.2 Engineering Economics:** Added Cash Flow Diagrams & interest rates, all standard cash-flow types & factor notation (`(F/P)`, `(P/F)`, `(F/A)`, `(A/F)`, `(P/A)`, `(A/P)`, arithmetic/geometric gradients, capitalized cost) with centered numbered equations, Payback Period (simple & discounted), Equivalent Worth (PW/FW/AW), IRR (interpolation) & ERR, Conventional/Modified B/C ratio, Mutually Exclusive Alternative comparison (minimum payback, LCM/AW for unequal lives, incremental $\Delta\text{IRR}$ & $\Delta B/C$), plus 5 custom SVG diagrams.

## 4. Mandatory Working Rules for AI Agents
- **Scope:** Focus strictly on **Study Book content** (`scripts/chXX_*.py` / `scripts/book/chXX.json`) and custom SVG diagrams in `src/components/diagramsExtra.tsx`. **Do NOT touch frontend/UI code** (`StudyHubView.tsx`, `MathText.tsx`, etc.) unless the user explicitly asks.
- **No `npm run build`:** **Do NOT run `npm run build`** unless explicitly requested. Validate changes with:
  - `python3 -W error::SyntaxWarning scripts/chXX_*.py && python3 scripts/build_book.py`
- **Formatting & Readability (Anti-Wall-of-Text):**
  - Keep section intros to 1–2 crisp sentences; avoid dense, over-paragraphized prose.
  - Break sub-topics, rules, and subtypes into separate `body[]` items prefixed with `• **Label:** ...` or `1. **Label:** ...` (`MathText` does not parse markdown bullet lists, so each bullet/step must be its own `body` string).
  - Put key formulas as **centered, numbered display equations** (`$$... \tag{ch.n}$$`) in their own `body[]` entry directly beneath the item/concept they define — never bunch heavy equations inline inside prose.
  - Don't repeat table contents in prose; use `analogy` callouts and custom SVG diagrams in `diagramsExtra.tsx` (theme-aware via `ink`, `mut`, `acc`, `warn`, `MONO`, `var(--bg-surface)`) whenever visuals help.
- **AUTO-UPDATE `AGENTS.md` (REQUIRED):** At the end of every task that adds/expands Study Book content, adds SVG diagrams, or introduces new user preferences, **automatically update this `AGENTS.md` file** (diagram registry list & counts, `syllabus.json` size/word count, Deep Expansion Log, and any new conventions) before finishing your turn.

## 5. Important Domain & Technical Conventions
- **Nepal-specific exam facts to preserve:**
  - Mains power: **50 Hz**, **230 V** phase / **400 V** line; telecom trunk: **E1** (`30B+D = 2.048 Mbps`); projection: **First-Angle (ISO)**.
  - **10.6 (NEC Act 2055 & First Amendment 2079):** Effective `2056-06-01` / Amendment `2079-06-04`; Sec 4 autonomous corporate body; Chair $\ge 15$ yrs, VC/Registrar $\ge 10$ yrs (Registrar via open competition, 4-yr term), Provincial (7, $\ge 3$ women) + Nominated (2, $\ge 1$ woman) = min 4 women; meetings $\ge 4$/yr, quorum $> 50\%$; Sec 14 license exam $\ge 2$/yr; Sec 21A prior college recognition; Sec 18 $\frac{2}{3}$ removal + Sec 19 hearing + Sec 20 re-register $\ge 1$ yr; Sec 30 penalties (unregistered $\le$ Rs. 10,000 and/or 3 mo jail; other violations $\le$ Rs. 25,000); Sec 30A High Court appeal within 35 days; Sec 36 Physical Infrastructure Ministry; Sec 37A annual report by Ashoj; Sec 31 new Council in 3 months.
- **Python authoring trap:** Always use **raw strings (`r"..."`)** for any string containing LaTeX (`\text`, `\times`, `\frac`, `\log`, `\sigma`, etc.) and run scripts with `python3 -W error::SyntaxWarning` — watch especially for `\t` in `\text`/`\times`, which Python silently turns into a tab character without warning!

## 6. Potential Next Improvements
- Continue user-guided deep topic expansions across remaining chapters/subtopics.
- Visual spot-check in browser (`npm run dev`) across dark/paper themes for new SVG diagrams in `diagramsExtra.tsx`.
- Remove obsolete `scripts/enhance_ch01_rest.py` if cleanup is desired.
