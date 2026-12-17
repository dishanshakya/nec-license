#!/usr/bin/env python3
"""
Validates all 10 chapter MCQ files, checks for cross-chapter duplicates,
embeds chapter IDs (hidden during exams, used for stratified mock sampling
and chapter analytics), shuffles all 1,000 questions, and outputs:
  - public/sets/set-01.json .. set-10.json
  - public/sets/index.json
"""

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_DIR = ROOT / "scripts" / "chapters"
OUT_DIR = ROOT / "public" / "sets"

CHAPTER_META = [
    {"id": 1, "code": "AExE01", "shortTitle": "Basic Electrical & Electronics", "title": "Concept of Basic Electrical and Electronics Engineering"},
    {"id": 2, "code": "AExE02", "shortTitle": "Digital Logic & Microprocessor", "title": "Digital Logic and Microprocessor"},
    {"id": 3, "code": "ACtE03", "shortTitle": "C & C++ Programming", "title": "Programming Language and Its Applications"},
    {"id": 4, "code": "ACtE04", "shortTitle": "Comp. Org. & Embedded", "title": "Computer Organization and Embedded System"},
    {"id": 5, "code": "ACtE05", "shortTitle": "Networks & Security", "title": "Concept of Computer Network and Network Security System"},
    {"id": 6, "code": "AEiE06", "shortTitle": "EM, Comm. & DSP", "title": "Electromagnetic and Communication System"},
    {"id": 7, "code": "AEiE07", "shortTitle": "DSA, DBMS & OS", "title": "Data Structures, Database and Operating System"},
    {"id": 8, "code": "AEiE08", "shortTitle": "TOC & Computer Graphics", "title": "Theory of Computation and Computer Graphics"},
    {"id": 9, "code": "AEiE09", "shortTitle": "Telecom & Soft Switching", "title": "Telecommunication and Soft Switching"},
    {"id": 10, "code": "AALL10", "shortTitle": "Project Mgmt & NEC Act", "title": "Project Planning, Design and Implementation"},
]


def normalize_q(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    all_questions = []
    seen_exact = set()
    seen_norm = {}
    duplicates = []

    for ch in range(1, 11):
        path = CHAPTERS_DIR / f"ch{ch:02d}.json"
        if not path.exists():
            raise FileNotFoundError(f"Missing {path}")
        with path.open("r", encoding="utf-8") as f:
            items = json.load(f)
        if not isinstance(items, list) or len(items) != 100:
            raise ValueError(f"{path.name}: expected 100 questions, got {len(items)}")

        for idx, item in enumerate(items, 1):
            q = item["q"].strip()
            opts = [o.strip() for o in item["options"]]
            ans = item["answer"]
            exp = item["explanation"].strip()

            assert q, f"{path.name} #{idx}: empty q"
            assert len(opts) == 4 and all(opts) and len(set(opts)) == 4, (
                f"{path.name} #{idx}: invalid options"
            )
            assert ans in (0, 1, 2, 3), f"{path.name} #{idx}: invalid answer {ans}"
            assert exp, f"{path.name} #{idx}: empty explanation"

            norm = normalize_q(q)
            if q in seen_exact or norm in seen_norm:
                duplicates.append((path.name, idx, q, seen_norm.get(norm)))
            seen_exact.add(q)
            seen_norm[norm] = (path.name, idx, q)

            all_questions.append(
                {
                    "q": q,
                    "options": opts,
                    "answer": ans,
                    "explanation": exp,
                    "chapter": ch,
                }
            )

    print(f"Loaded {len(all_questions)} total questions across 10 chapters.")
    if duplicates:
        print(f"WARNING: Found {len(duplicates)} duplicate questions:")
        for d in duplicates:
            print("  DUP:", d)
        raise SystemExit(1)
    else:
        print("Global duplicate check PASSED: 0 duplicates across all 1,000 questions!")

    rng = random.Random(20552079)
    rng.shuffle(all_questions)

    manifest_sets = []
    for set_num in range(1, 11):
        chunk = all_questions[(set_num - 1) * 100 : set_num * 100]
        set_id = f"set-{set_num:02d}"
        filename = f"{set_id}.json"

        numbered = []
        for i, q in enumerate(chunk, 1):
            numbered.append(
                {
                    "id": i,
                    "q": q["q"],
                    "options": q["options"],
                    "answer": q["answer"],
                    "explanation": q["explanation"],
                    "chapter": q["chapter"],
                }
            )

        payload = {
            "id": set_id,
            "title": f"Practice Set {set_num}",
            "description": "100 mixed NEC AEiE exam-style MCQs",
            "questions": numbered,
        }

        with (OUT_DIR / filename).open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

        manifest_sets.append(
            {
                "id": set_id,
                "title": f"Practice Set {set_num}",
                "description": "100 mixed NEC AEiE exam-style MCQs",
                "file": filename,
                "questionCount": len(numbered),
            }
        )

    manifest = {
        "version": 2,
        "examName": "NEC AEiE Registration Examination",
        "passMarkPercent": 50,
        "durationMinutes": 120,
        "chapters": CHAPTER_META,
        "sets": manifest_sets,
    }
    with (OUT_DIR / "index.json").open("w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"Wrote {OUT_DIR / 'index.json'} with {len(manifest_sets)} sets and 10 chapter buckets.")


if __name__ == "__main__":
    main()
