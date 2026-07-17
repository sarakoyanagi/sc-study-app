#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
情報処理安全確保支援士試験 過去5期分のデータを、スマホ学習アプリ(app/)用の
単一JSON(app/data/questions.json)にまとめる。
"""
import json

with open("data/categories.json", encoding="utf-8") as f:
    CATEGORIES = json.load(f)

PERIODS = [
    {
        "code": "r03h", "label": "R3春",
        "sessions": {
            "am1": {"json": "data/r03h_am1.json", "expl": "data/r03h_am1_explanations.json",
                     "diagram_prefix": "r03h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r03h_am2.json", "expl": "data/r03h_am2_explanations.json",
                     "diagram_prefix": "r03h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r04h", "label": "R4春",
        "sessions": {
            "am1": {"json": "data/r04h_am1.json", "expl": "data/r04h_am1_explanations.json",
                     "diagram_prefix": "r04h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r04h_am2.json", "expl": "data/r04h_am2_explanations.json",
                     "diagram_prefix": "r04h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r06a", "label": "R6秋",
        "sessions": {
            "am1": {"json": "data/r06a_am1.json", "expl": "data/r06a_am1_explanations.json",
                     "diagram_prefix": "r06a_am1", "session_label": "午前I"},
            "am2": {"json": "data/r06a_am2.json", "expl": "data/r06a_am2_explanations.json",
                     "diagram_prefix": "r06a_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r07h", "label": "R7春",
        "sessions": {
            "am1": {"json": "data/r07h_am1.json", "expl": "data/r07h_am1_explanations.json",
                     "diagram_prefix": "r07h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r07h_am2.json", "expl": "data/r07h_am2_explanations.json",
                     "diagram_prefix": "r07h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r07a", "label": "R7秋",
        "sessions": {
            "am1": {"json": "data/am1_r07aki.json", "expl": "data/am1_explanations.json",
                     "diagram_prefix": "am1", "session_label": "午前I"},
            "am2": {"json": "data/am2_r07aki.json", "expl": "data/am2_explanations.json",
                     "diagram_prefix": "am2", "session_label": "午前II"},
        },
    },
]


def main():
    items = []
    for period in PERIODS:
        for session_key, sess in period["sessions"].items():
            with open(sess["json"], encoding="utf-8") as f:
                questions = json.load(f)
            with open(sess["expl"], encoding="utf-8") as f:
                explanations = json.load(f)

            for q in questions:
                cat_key = q.get("category")
                items.append({
                    "id": f"{period['code']}_{session_key}_{q['no']}",
                    "period_code": period["code"],
                    "period_label": period["label"],
                    "session": session_key,
                    "session_label": sess["session_label"],
                    "no": q["no"],
                    "category": cat_key,
                    "category_label": CATEGORIES.get(cat_key, cat_key or "未分類"),
                    "question": q["question"],
                    "choices": q["choices"],
                    "answer": q["answer"],
                    "explanation": explanations.get(str(q["no"]), ""),
                    "diagram": f"images/diagrams/{sess['diagram_prefix']}_q{q['no']}.png",
                })

    out = {
        "categories": CATEGORIES,
        "periods": [{"code": p["code"], "label": p["label"]} for p in PERIODS],
        "questions": items,
    }

    with open("app/data/questions.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=0)

    print(f"Wrote app/data/questions.json ({len(items)} questions)")


if __name__ == "__main__":
    main()
