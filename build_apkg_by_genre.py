#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
情報処理安全確保支援士試験 過去5期分(R3春/R4春/R6秋/R7春/R7秋) 午前I・II
問題データを解説・図解付きでジャンル別にまとめたAnki用.apkgファイルに変換する。
"""
import glob
import html
import json
import zlib

import genanki

MODEL_ID = 1957483300
DECK_NAME_ROOT = "情報処理安全確保支援士(ジャンル別)"

with open("data/categories.json", encoding="utf-8") as f:
    CATEGORIES = json.load(f)

PERIODS = [
    {
        "code": "r03h",
        "label": "R3春",
        "sessions": {
            "am1": {"json": "data/r03h_am1.json", "expl": "data/r03h_am1_explanations.json",
                     "diagram_prefix": "r03h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r03h_am2.json", "expl": "data/r03h_am2_explanations.json",
                     "diagram_prefix": "r03h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r04h",
        "label": "R4春",
        "sessions": {
            "am1": {"json": "data/r04h_am1.json", "expl": "data/r04h_am1_explanations.json",
                     "diagram_prefix": "r04h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r04h_am2.json", "expl": "data/r04h_am2_explanations.json",
                     "diagram_prefix": "r04h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r06a",
        "label": "R6秋",
        "sessions": {
            "am1": {"json": "data/r06a_am1.json", "expl": "data/r06a_am1_explanations.json",
                     "diagram_prefix": "r06a_am1", "session_label": "午前I"},
            "am2": {"json": "data/r06a_am2.json", "expl": "data/r06a_am2_explanations.json",
                     "diagram_prefix": "r06a_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r07h",
        "label": "R7春",
        "sessions": {
            "am1": {"json": "data/r07h_am1.json", "expl": "data/r07h_am1_explanations.json",
                     "diagram_prefix": "r07h_am1", "session_label": "午前I"},
            "am2": {"json": "data/r07h_am2.json", "expl": "data/r07h_am2_explanations.json",
                     "diagram_prefix": "r07h_am2", "session_label": "午前II"},
        },
    },
    {
        "code": "r07a",
        "label": "R7秋",
        "sessions": {
            "am1": {"json": "data/am1_r07aki.json", "expl": "data/am1_explanations.json",
                     "diagram_prefix": "am1", "session_label": "午前I"},
            "am2": {"json": "data/am2_r07aki.json", "expl": "data/am2_explanations.json",
                     "diagram_prefix": "am2", "session_label": "午前II"},
        },
    },
]

model = genanki.Model(
    MODEL_ID,
    "SC試験 四択モデル(ジャンル別・解説付き)",
    fields=[
        {"name": "Question"},
        {"name": "ChoiceA"},
        {"name": "ChoiceI"},
        {"name": "ChoiceU"},
        {"name": "ChoiceE"},
        {"name": "Answer"},
        {"name": "AnswerText"},
        {"name": "Explanation"},
        {"name": "Diagram"},
    ],
    templates=[
        {
            "name": "Card 1",
            "qfmt": (
                "<div style='font-size:16px; white-space:pre-wrap;'>{{Question}}</div>"
                "<br>"
                "<div>ア　{{ChoiceA}}</div>"
                "<div>イ　{{ChoiceI}}</div>"
                "<div>ウ　{{ChoiceU}}</div>"
                "<div>エ　{{ChoiceE}}</div>"
            ),
            "afmt": (
                "{{FrontSide}}"
                "<hr id='answer'>"
                "<div style='font-size:20px; color:green; font-weight:bold;'>正解: {{Answer}}　{{AnswerText}}</div>"
                "<br>"
                "<div style='font-size:14px; text-align:left; white-space:pre-wrap;'>{{Explanation}}</div>"
                "<br>"
                "{{#Diagram}}<div style='text-align:center;'>{{Diagram}}</div>{{/Diagram}}"
                "<br>"
                "<div style='font-size:11px; color:#888;'>わからない点があれば、問題番号(例:R7秋 午前I 問1)を控えてClaudeに追加で質問してください。</div>"
            ),
        },
    ],
)


def esc(s):
    return html.escape(s).replace("\n", "<br>")


def deck_id_for(category_key):
    return 1957490000 + (zlib.crc32(category_key.encode()) % 100000)


def main():
    decks = {
        cat_key: genanki.Deck(deck_id_for(cat_key), f"{DECK_NAME_ROOT}::{cat_label}")
        for cat_key, cat_label in CATEGORIES.items()
    }
    counts = {cat_key: 0 for cat_key in CATEGORIES}
    media_files = set()
    warnings = []

    for period in PERIODS:
        for session_key, sess in period["sessions"].items():
            with open(sess["json"], encoding="utf-8") as f:
                questions = json.load(f)
            with open(sess["expl"], encoding="utf-8") as f:
                explanations = json.load(f)

            for q in questions:
                cat_key = q.get("category")
                if cat_key not in decks:
                    warnings.append(f"{sess['json']} no={q['no']}: unknown category {cat_key!r}")
                    continue

                choices = q["choices"]
                answer_letter = q["answer"]
                answer_text = choices.get(answer_letter, "")
                explanation = explanations.get(str(q["no"]), "")
                diagram_name = f"{sess['diagram_prefix']}_q{q['no']}.png"
                diagram_field = f"<img src=\"{diagram_name}\">"
                media_files.add(f"images/diagrams/{diagram_name}")

                header = f"[{period['label']} {sess['session_label']} 問{q['no']}]"
                note = genanki.Note(
                    model=model,
                    fields=[
                        esc(f"{header} {q['question']}"),
                        esc(choices.get("ア", "")),
                        esc(choices.get("イ", "")),
                        esc(choices.get("ウ", "")),
                        esc(choices.get("エ", "")),
                        answer_letter,
                        esc(answer_text),
                        esc(explanation),
                        diagram_field,
                    ],
                    tags=[period["code"], session_key, cat_key],
                )
                decks[cat_key].add_note(note)
                counts[cat_key] += 1

    package = genanki.Package(list(decks.values()))
    package.media_files = sorted(media_files)
    package.write_to_file("output/sc_5years_by_genre.apkg")

    print("Wrote output/sc_5years_by_genre.apkg")
    total = 0
    for cat_key, label in CATEGORIES.items():
        print(f"  {label}: {counts[cat_key]} notes")
        total += counts[cat_key]
    print(f"Total notes: {total}")
    print(f"Media files bundled: {len(media_files)}")
    if warnings:
        print("Warnings:")
        for w in warnings:
            print(f"  {w}")


if __name__ == "__main__":
    main()
