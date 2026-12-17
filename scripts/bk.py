"""Helpers for rewriting subtopics in textbook style."""
import json


def sec(heading, body, diagram=None, analogy=None, table=None, code=None):
    x = {"heading": heading, "body": body}
    if diagram:
        x["diagram"] = diagram
    if analogy:
        x["analogy"] = analogy
    if table:
        x["table"] = table
    if code:
        x["code"] = code
    return x


def ex(title, problem, steps, takeaway=None):
    x = {"title": title, "problem": problem, "steps": steps}
    if takeaway:
        x["takeaway"] = takeaway
    return x


def tab(caption, headers, rows):
    return {"caption": caption, "headers": headers, "rows": rows}


def replace(path, sid, **fields):
    d = json.load(open(path))
    for s in d["subtopics"]:
        if s["id"] == sid:
            s.update(fields)
            break
    else:
        raise SystemExit("no subtopic " + sid)
    json.dump(d, open(path, "w"), indent=2, ensure_ascii=False)
    s = next(x for x in d["subtopics"] if x["id"] == sid)
    words = sum(len(" ".join(z["body"]).split()) for z in s["sections"])
    print(sid, len(s["sections"]), "sections", words, "body words,", len(s["workedExamples"]), "examples")
