#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
情報処理安全確保支援士試験 令和7年秋期 午前I・II
IPA公式PDF(問題冊子・解答例)から作成した問題データをAnki用.apkgファイルに変換する。
"""
import glob
import html
import json
import genanki

MODEL_ID = 1957483044  # Diagramフィールドの中身をimgタグに変更したためIDを再度変更
DECK_ID_AM1 = 1957483101
DECK_ID_AM2 = 1957483102

model = genanki.Model(
    MODEL_ID,
    "SC試験 四択モデル(解説付き)",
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
                "<div style='font-size:11px; color:#888;'>わからない点があれば、問題番号(例:午前I 問1)を控えてClaudeに追加で質問してください。</div>"
            ),
        },
    ],
)


def build_deck(json_path, explanation_path, deck_id, deck_name, diagram_prefix):
    deck = genanki.Deck(deck_id, deck_name)
    with open(json_path, encoding="utf-8") as f:
        questions = json.load(f)
    with open(explanation_path, encoding="utf-8") as f:
        explanations = json.load(f)

    for q in questions:
        choices = q["choices"]
        answer_letter = q["answer"]
        answer_text = choices.get(answer_letter, "")
        explanation = explanations.get(str(q["no"]), "")
        diagram_file = f"<img src=\"{diagram_prefix}_q{q['no']}.png\">"

        def esc(s):
            return html.escape(s).replace("\n", "<br>")

        note = genanki.Note(
            model=model,
            fields=[
                esc(f"問{q['no']}　{q['question']}"),
                esc(choices.get("ア", "")),
                esc(choices.get("イ", "")),
                esc(choices.get("ウ", "")),
                esc(choices.get("エ", "")),
                answer_letter,
                esc(answer_text),
                esc(explanation),
                diagram_file,
            ],
        )
        deck.add_note(note)
    return deck


def main():
    am1_deck = build_deck(
        "data/am1_r07aki.json",
        "data/am1_explanations.json",
        DECK_ID_AM1,
        "情報処理安全確保支援士::令和7年秋期::午前I",
        "am1",
    )
    am2_deck = build_deck(
        "data/am2_r07aki.json",
        "data/am2_explanations.json",
        DECK_ID_AM2,
        "情報処理安全確保支援士::令和7年秋期::午前II",
        "am2",
    )

    media_files = sorted(glob.glob("images/diagrams/am1_q*.png") + glob.glob("images/diagrams/am2_q*.png"))

    package = genanki.Package([am1_deck, am2_deck])
    package.media_files = media_files
    package.write_to_file("output/sc_r07aki_am.apkg")
    print("Wrote output/sc_r07aki_am.apkg")
    print(f"AM1: {len(am1_deck.notes)} notes")
    print(f"AM2: {len(am2_deck.notes)} notes")
    print(f"Media files bundled: {len(media_files)}")


if __name__ == "__main__":
    main()
