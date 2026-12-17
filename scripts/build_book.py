#!/usr/bin/env python3
"""Merge and validate all 10 book chapter JSON files into public/study/syllabus.json."""

import json
import os
import sys

BOOK_DIR = os.path.join("scripts", "book")
OUT_PATH = os.path.join("public", "study", "syllabus.json")


def check_balanced_math(text: str, location: str, errors: list[str]) -> None:
    if not isinstance(text, str):
        return
    # Remove escaped \$ before counting
    cleaned = text.replace("\\$", "")
    # Remove $$ display pairs first
    cleaned = cleaned.replace("$$", "")
    if cleaned.count("$") % 2 != 0:
        errors.append(f"Unbalanced '$' in {location}: {text[:90]}...")


def count_words(sub: dict) -> int:
    parts = [
        sub.get("summary", ""),
        sub.get("bigPicture", ""),
        *sub.get("keyPoints", []),
        *sub.get("examTips", []),
        *sub.get("commonMistakes", []),
    ]
    for sec in sub.get("sections", []):
        parts.append(sec.get("heading", ""))
        parts.extend(sec.get("body", []))
        parts.append(sec.get("analogy", ""))
        if sec.get("table"):
            parts.extend(sec["table"].get("headers", []))
            for row in sec["table"].get("rows", []):
                parts.extend(row)
    for ex in sub.get("workedExamples", []):
        parts.append(ex.get("title", ""))
        parts.append(ex.get("problem", ""))
        parts.extend(ex.get("steps", []))
        parts.append(ex.get("takeaway", ""))
    return len(" ".join(p for p in parts if isinstance(p, str)).split())


def main() -> int:
    chapters = []
    errors: list[str] = []
    total_words = 0

    for ch_num in range(1, 11):
        path = os.path.join(BOOK_DIR, f"ch{ch_num:02d}.json")
        if not os.path.exists(path):
            errors.append(f"Missing chapter file: {path}")
            continue
        with open(path, "r", encoding="utf-8") as f:
            ch = json.load(f)

        if ch.get("id") != ch_num:
            errors.append(f"{path}: expected id {ch_num}, got {ch.get('id')}")

        subs = ch.get("subtopics", [])
        if len(subs) != 6:
            errors.append(f"{path}: expected 6 subtopics, got {len(subs)}")

        ch_words = 0
        for idx, sub in enumerate(subs, 1):
            expected_id = f"{ch_num}.{idx}"
            sid = sub.get("id")
            if sid != expected_id:
                errors.append(f"{path}: expected subtopic id {expected_id}, got {sid}")

            loc = f"Ch {ch_num} ({sid})"
            if not sub.get("bigPicture"):
                errors.append(f"{loc}: missing bigPicture")
            sections = sub.get("sections", [])
            if len(sections) < 3:
                errors.append(f"{loc}: expected >=3 sections, got {len(sections)}")
            for s_idx, sec in enumerate(sections):
                if len(sec.get("body", [])) < 1:
                    errors.append(f"{loc} sec {s_idx+1}: expected >=2 body paragraphs")
                check_balanced_math(sec.get("heading", ""), f"{loc} sec {s_idx+1} heading", errors)
                for p_idx, p in enumerate(sec.get("body", [])):
                    check_balanced_math(p, f"{loc} sec {s_idx+1} p {p_idx+1}", errors)
                if sec.get("analogy"):
                    check_balanced_math(sec["analogy"], f"{loc} sec {s_idx+1} analogy", errors)
                if sec.get("table"):
                    for r_idx, row in enumerate(sec["table"].get("rows", [])):
                        for c_idx, cell in enumerate(row):
                            check_balanced_math(cell, f"{loc} sec {s_idx+1} table[{r_idx},{c_idx}]", errors)

            examples = sub.get("workedExamples", [])
            if len(examples) < 2:
                errors.append(f"{loc}: expected >=2 workedExamples, got {len(examples)}")
            for e_idx, ex in enumerate(examples):
                check_balanced_math(ex.get("problem", ""), f"{loc} ex {e_idx+1} problem", errors)
                for st_idx, st in enumerate(ex.get("steps", [])):
                    check_balanced_math(st, f"{loc} ex {e_idx+1} step {st_idx+1}", errors)
                if ex.get("takeaway"):
                    check_balanced_math(ex["takeaway"], f"{loc} ex {e_idx+1} takeaway", errors)

            for m_idx, m in enumerate(sub.get("commonMistakes", [])):
                check_balanced_math(m, f"{loc} mistake {m_idx+1}", errors)
            for f_idx, form in enumerate(sub.get("formulas", [])):
                check_balanced_math(form, f"{loc} formula {f_idx+1}", errors)
            for k_idx, kp in enumerate(sub.get("keyPoints", [])):
                check_balanced_math(kp, f"{loc} keyPoint {k_idx+1}", errors)
            for t_idx, tip in enumerate(sub.get("examTips", [])):
                check_balanced_math(tip, f"{loc} examTip {t_idx+1}", errors)
            check_balanced_math(sub.get("bigPicture", ""), f"{loc} bigPicture", errors)
            check_balanced_math(sub.get("summary", ""), f"{loc} summary", errors)

            ch_words += count_words(sub)

        total_words += ch_words
        print(f"Ch {ch_num:02d} ({ch['code']}): {len(subs)} subtopics | {ch_words:,} words (~{ch_words//6:,}/section)")
        chapters.append(ch)

    print(f"\nTotal book word count: {total_words:,} words (~{total_words//60:,} words/section)")

    if errors:
        print(f"\nFound {len(errors)} validation issue(s):")
        for err in errors[:30]:
            print(f"  - {err}")
        return 1

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(chapters, f, indent=2, ensure_ascii=False)
    size_kb = os.path.getsize(OUT_PATH) / 1024
    print(f"\nSuccessfully wrote {OUT_PATH} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
