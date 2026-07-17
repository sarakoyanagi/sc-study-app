# -*- coding: utf-8 -*-
"""
午前I・II 全55問の解説用図解を生成する。
出力: images/diagrams/am1_qN.png / am2_qN.png
"""
import os
from diagram_helpers import (
    flow_diagram, table_diagram, bar_chart, line_chart,
    quadrant_diagram, layered_diagram, stages_diagram,
    matrix_diagram, timeline_diagram, BLUE, GREEN, YELLOW, RED, GRAY,
)

OUT = "images/diagrams"
os.makedirs(OUT, exist_ok=True)


def p(name):
    return os.path.join(OUT, name)


# ===================== 午前I =====================

def am1_q1():
    line_chart(
        p("am1_q1.png"), "M/M/1 利用率と平均待ち時間の関係",
        x=[i / 100 for i in range(0, 96, 2)],
        y=[(u / (1 - u)) for u in [i / 100 for i in range(0, 96, 2)]],
        xlabel="利用率 ρ", ylabel="待ち時間 ÷ 平均サービス時間T",
        hline=1.0,
        annotate=[(0.5, 1.0, "ρ=0.5で\n待ち時間=T")],
    )


def am1_q2():
    table_diagram(
        p("am1_q2.png"), "混同行列と偽陽性率(FPR)",
        headers=["", "予測:正しい", "予測:間違い"],
        rows=[["実際:正しい", "TP", "FN"], ["実際:間違い", "FP (これを誤検出)", "TN"]],
        highlight=[(1, 1)],
        figsize=(6, 2.3),
    )


def am1_q3():
    flow_diagram(
        p("am1_q3.png"), "インデックス付き逐次探索(m個ごとのブロック)",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.2, "h": 1, "text": "①代表値(各ブロック末尾)を\nn/m個の中から線形探索", "color": BLUE, "fontsize": 10},
            {"x": 3.3, "y": 3, "w": 2.2, "h": 1, "text": "対象ブロックを特定\n平均 n/2m 回", "color": GREEN, "fontsize": 10},
            {"x": 6.3, "y": 3, "w": 2.2, "h": 1, "text": "②ブロック内をm個で\n線形探索 平均 m/2 回", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.5, 3.5, 3.3, 3.5), (5.5, 3.5, 6.3, 3.5)],
        figsize=(8, 3),
    )


def am1_q4():
    flow_diagram(
        p("am1_q4.png"), "VLIW:コンパイル時に複合命令へまとめる",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2, "h": 1.2, "text": "命令A\n命令B\n命令C", "color": BLUE, "fontsize": 11},
            {"x": 4, "y": 3.3, "w": 3, "h": 0.8, "text": "1つの複合命令(コンパイラが束ねる)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(2.3, 3.6, 4, 3.7, "コンパイル時に\nまとめる")],
        figsize=(7.5, 3),
    )


def am1_q5():
    line_chart(
        p("am1_q5.png"), "キャパシティプランニング:将来を見据えた監視",
        x=list(range(0, 13)),
        y=[10, 12, 13, 15, 16, 18, 20, 23, 25, 28, 31, 35, 40],
        xlabel="月", ylabel="必要処理能力",
        annotate=[(12, 40, "将来の需要を\n見越して維持")],
    )


def am1_q6():
    table_diagram(
        p("am1_q6.png"), "LRU:最終参照時刻が最も古いブロックを置換",
        headers=["ブロック", "ロード時刻", "最終参照時刻", "参照回数"],
        rows=[["C0", "0:00", "0:08", "10"], ["C1", "0:03", "0:06", "1"],
              ["C2", "0:04", "0:05 (最古)", "3"], ["C3", "0:05", "0:10", "5"]],
        highlight=[(2, 2)],
        figsize=(6.5, 2.6),
    )


def am1_q7():
    table_diagram(
        p("am1_q7.png"), "0→1への変化検出: a・(bの否定)",
        headers=["前回 b", "今回 a", "変化", "a・b゛"],
        rows=[["0", "0", "-", "0"], ["0", "1", "放された→押された ✓", "1"],
              ["1", "0", "-", "0"], ["1", "1", "-", "0"]],
        highlight=[(1, 3)],
        figsize=(6, 2.6),
    )


def am1_q8():
    timeline_diagram(
        p("am1_q8.png"), "BASE特性:結果整合性(Eventually Consistent)",
        events=[(0.05, "更新発生", "#c00"), (0.4, "一時的に\n不整合あり", "#e69138"), (0.9, "最終的に\n全ノードへ反映", "#38761d")],
        figsize=(7, 2.8),
    )


def am1_q9():
    flow_diagram(
        p("am1_q9.png"), "ビュー:列名を変えて定義できる",
        boxes=[
            {"x": 0.3, "y": 3, "w": 3, "h": 1.2, "text": "基の表\n列名:emp_name", "color": BLUE, "fontsize": 11},
            {"x": 5, "y": 3, "w": 3, "h": 1.2, "text": "ビュー\n列名:氏名 (別名でOK)", "color": GREEN, "fontsize": 11},
        ],
        arrows=[(3.3, 3.6, 5, 3.6, "SELECT emp_name\nAS 氏名")],
        figsize=(8.5, 3),
    )


def am1_q10():
    table_diagram(
        p("am1_q10.png"), "100M vs 1G LAN 送信時間の差",
        headers=["LAN", "1回の送信時間", "送信間隔", "1回あたり計"],
        rows=[["100Mbps", "0.1ms", "1ms", "1.1ms"], ["1Gbps", "0.01ms", "1ms", "1.01ms"]],
        figsize=(6.5, 2.3),
    )


def am1_q11():
    flow_diagram(
        p("am1_q11.png"), "リバースプロキシ:外部→内部への中継",
        boxes=[
            {"x": 0.3, "y": 2, "w": 2.3, "h": 1, "text": "インターネット", "color": BLUE},
            {"x": 3.5, "y": 2, "w": 2.8, "h": 1, "text": "リバースプロキシ", "color": GREEN},
            {"x": 7.1, "y": 2, "w": 2.6, "h": 1, "text": "公開Webサーバ\n(内部)", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.6, 2.5, 3.5, 2.5, "要求"), (6.3, 2.5, 7.1, 2.5, "中継")],
        figsize=(8.5, 3),
    )


def am1_q12():
    stages_diagram(
        p("am1_q12.png"), "サイバーキルチェーン(一部)",
        ["偵察", "武器化", "配送", "エクスプロイト", "インストール"], highlight_idx=3, figsize=(9, 2.3),
    )


def am1_q13():
    flow_diagram(
        p("am1_q13.png"), "コードサイニング証明書:発行元を保証",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.5, "h": 1, "text": "ソフトウェア\n開発元", "color": BLUE, "fontsize": 11},
            {"x": 3.5, "y": 3, "w": 2.8, "h": 1, "text": "コードサイニング\n証明書で署名", "color": GREEN, "fontsize": 10},
            {"x": 7, "y": 3, "w": 2.5, "h": 1, "text": "利用者が\n発行元を確認", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.8, 3.5, 3.5, 3.5), (6.3, 3.5, 7, 3.5)],
        figsize=(8.5, 3),
    )


def am1_q14():
    table_diagram(
        p("am1_q14.png"), "JIS Q 27000: 真正性と信頼性",
        headers=["用語", "定義"],
        rows=[["真正性 (b)", "エンティティは主張どおりのものという特性"],
              ["信頼性 (a)", "意図する行動と結果が一貫している特性"],
              ["可用性 (c)", "認可されたら使用可能という特性(参考)"],
              ["機密性 (d)", "認可されない者に使用・開示させない特性(参考)"]],
        highlight=[(0, 0), (1, 0)],
        figsize=(7, 2.8),
    )


def am1_q15():
    flow_diagram(
        p("am1_q15.png"), "DKIM:送信側で署名、受信側で検証",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1, "text": "送信側メールサーバ\nデジタル署名を付与", "color": BLUE, "fontsize": 9},
            {"x": 3.4, "y": 3, "w": 2.2, "h": 1, "text": "メール送信", "color": GREEN, "fontsize": 10},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1, "text": "受信側メールサーバ\n署名を検証", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.8, 3.5, 3.4, 3.5), (5.6, 3.5, 6.2, 3.5)],
        figsize=(8.5, 3),
    )


def am1_q16():
    table_diagram(
        p("am1_q16.png"), "UMLダイアグラム:クラス図 vs オブジェクト図",
        headers=["図", "表現対象"],
        rows=[["クラス図", "クラス(型)間の関係"], ["オブジェクト図", "インスタンス間の関係(実行時点)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6.5, 2),
    )


def am1_q17():
    flow_diagram(
        p("am1_q17.png"), "著作者人格権を行使しない特約の目的",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "委託先開発者が\n著作者人格権を保持", "color": RED, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "委託元は無断で\n修正・改変できない", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(3.2, 3.6, 4, 3.6, "→これを防ぐ\nための特約")],
        figsize=(8, 3),
    )


def am1_q18():
    stages_diagram(
        p("am1_q18.png"), "タックマンモデル",
        ["成立期\nForming", "動乱期\nStorming", "統一期\nNorming", "機能期\nPerforming"],
        highlight_idx=1, figsize=(9, 2.4),
    )


def am1_q19():
    timeline_diagram(
        p("am1_q19.png"), "増員スケジュール(4人→引継ぎ→5人)",
        events=[(0.05, "4月\n元4人稼働", BLUE), (0.55, "7月半ば\n引継ぎ開始\n(0.5か月)", "#e69138"),
                (0.75, "8月\n5人稼働", GREEN), (0.98, "9月末\n完了", "#38761d")],
        figsize=(8, 2.8),
    )


def am1_q20():
    table_diagram(
        p("am1_q20.png"), "問題管理 vs 他プロセス",
        headers=["プロセス", "活動"],
        rows=[["問題管理", "根本原因の特定(恒久対策)"], ["インシデント管理", "サービス要求の優先度付け"],
              ["変更管理", "変更要求の記録"], ["リリース管理", "リリースの検証"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.6),
    )


def am1_q21():
    flow_diagram(
        p("am1_q21.png"), "独立性:不当な影響・圧力を受けない",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.6, "h": 1.2, "text": "監査人", "color": GREEN, "fontsize": 12},
            {"x": 4.5, "y": 3, "w": 3, "h": 1.2, "text": "第三者からの\n不当な影響・圧力", "color": RED, "fontsize": 10},
        ],
        arrows=[(4.5, 3.6, 2.9, 3.6, "受けない=独立性")],
        figsize=(8.5, 3),
    )


def am1_q22():
    layered_diagram(
        p("am1_q22.png"), "監査の3視点:ガバナンス・マネジメント・コントロール",
        ["ガバナンス視点(経営戦略・投資判断)", "マネジメント視点(PDCA管理)", "コントロール視点(個別業務の統制活動)"],
        highlight_idx=2, figsize=(6, 3.2), fontsize=10,
    )


def am1_q23():
    flow_diagram(
        p("am1_q23.png"), "プログラムマネジメント:複数プロジェクトの結合体",
        boxes=[
            {"x": 0.3, "y": 3.2, "w": 2, "h": 1, "text": "プロジェクトA", "color": BLUE, "fontsize": 9},
            {"x": 2.6, "y": 3.2, "w": 2, "h": 1, "text": "プロジェクトB", "color": BLUE, "fontsize": 9},
            {"x": 4.9, "y": 3.2, "w": 2, "h": 1, "text": "プロジェクトC", "color": BLUE, "fontsize": 9},
            {"x": 2.2, "y": 1.2, "w": 3.2, "h": 1, "text": "組織戦略の実現(プログラム)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(1.3, 3.2, 3, 2.2), (3.6, 3.2, 3.8, 2.2), (5.9, 3.2, 4.6, 2.2)],
        figsize=(8, 4.2),
    )


def am1_q24():
    flow_diagram(
        p("am1_q24.png"), "SOA:機能を部品化して連携を容易に",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2, "h": 1, "text": "サービス1", "color": BLUE, "fontsize": 10},
            {"x": 2.5, "y": 3, "w": 2, "h": 1, "text": "サービス2", "color": BLUE, "fontsize": 10},
            {"x": 4.8, "y": 3, "w": 2, "h": 1, "text": "サービス3", "color": BLUE, "fontsize": 10},
            {"x": 2, "y": 1.2, "w": 3.5, "h": 1, "text": "組合せ・連携が容易", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(1.2, 3, 3, 2.2), (3.5, 3, 3.7, 2.2), (5.8, 3, 4.5, 2.2)],
        figsize=(7.5, 4),
    )


def am1_q25():
    line_chart(
        p("am1_q25.png"), "PBP法:投資回収期間だけに着目",
        x=[0, 1, 2, 3, 4, 5],
        y=[-1000, -600, -200, 200, 600, 1000],
        xlabel="経過年数", ylabel="累積キャッシュフロー",
        hline=0,
        annotate=[(2.5, 0, "回収期間\n(PBP)")],
    )


def am1_q26():
    table_diagram(
        p("am1_q26.png"), "バランススコアカードの4視点(戦略マップ)",
        headers=["視点", "内容"],
        rows=[["財務", "収益性・成長性の目標"], ["顧客", "顧客満足・シェア"],
              ["内部プロセス", "業務品質・効率"], ["学習と成長", "人材・組織能力"]],
        figsize=(6.5, 2.8),
    )


def am1_q27():
    quadrant_diagram(
        p("am1_q27.png"), "アンゾフの成長マトリックス",
        xlabel="製品:既存 ← → 新規", ylabel="市場:新規 ← → 既存",
        quadrant_labels=["新市場開拓戦略", "多角化戦略", "市場浸透戦略", "新製品開発戦略"],
        highlight_idx=2,
    )


def am1_q28():
    layered_diagram(
        p("am1_q28.png"), "生産システムの3階層とMES",
        ["計画層(生産計画)", "実行層 = MES(工程・製造管理)", "制御層(機械・機器の制御)"],
        highlight_idx=1, figsize=(6, 3.2), fontsize=11,
    )


def am1_q29():
    bar_chart(
        p("am1_q29.png"), "機械時間あたり限界利益:A=1,500円 > B=1,250円",
        labels=["製品A", "製品B"], values=[1500, 1250], ylabel="時間あたり限界利益(円)",
        highlight_idx=0, unit="円",
    )


def am1_q30():
    flow_diagram(
        p("am1_q30.png"), "意匠法の保護対象:デザイン(GUIを含む)",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.3, "h": 1, "text": "GUI\n(画面デザイン)", "color": GREEN, "fontsize": 10},
            {"x": 3, "y": 3, "w": 2.3, "h": 1, "text": "アルゴリズム", "color": GRAY, "fontsize": 10},
            {"x": 5.7, "y": 3, "w": 2.3, "h": 1, "text": "通信プロトコル", "color": GRAY, "fontsize": 10},
            {"x": 8.4, "y": 3, "w": 2.3, "h": 1, "text": "(枠外)ビジネス\nモデル", "color": GRAY, "fontsize": 9},
        ],
        arrows=[],
        figsize=(9, 3),
    )


# ===================== 午前II =====================

def am2_q1():
    layered_diagram(
        p("am2_q1.png"), "CRYPTREC暗号リストの3分類",
        ["電子政府推奨暗号リスト(確立・推奨)", "推奨候補暗号リスト(安全性確認済・今後掲載可能性)", "運用監視暗号リスト(互換性維持のみ・新規非推奨)"],
        highlight_idx=1, figsize=(6.5, 3.2), fontsize=9,
    )


def am2_q2():
    flow_diagram(
        p("am2_q2.png"), "Pass the Hash攻撃",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "パスワードハッシュ値\nを窃取", "color": RED, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3, "h": 1.2, "text": "ハッシュ値のまま\n認証を突破", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(3, 3.6, 4, 3.6, "平文化せず\nそのまま悪用")],
        figsize=(8, 3),
    )


def am2_q3():
    table_diagram(
        p("am2_q3.png"), "PQC:量子コンピュータによる攻撃への耐性",
        headers=["攻撃側", "対象暗号", "PQCの目的"],
        rows=[["量子コンピュータ", "PQC(耐量子暗号)", "解読されない安全性を確保"],
              ["従来型コンピュータ", "従来暗号", "(通常の計算量的安全性)"]],
        highlight=[(0, 2)],
        figsize=(7.5, 2.3),
    )


def am2_q4():
    flow_diagram(
        p("am2_q4.png"), "PKI:RAは本人確認と承認/却下",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.2, "h": 1, "text": "申請者", "color": BLUE, "fontsize": 10},
            {"x": 2.9, "y": 3, "w": 2.6, "h": 1, "text": "RA\n本人確認・承認/却下", "color": GREEN, "fontsize": 9},
            {"x": 6, "y": 3, "w": 2.6, "h": 1, "text": "CA\n証明書発行・署名", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.4, 3.5, 2.9, 3.5), (5.5, 3.5, 6, 3.5)],
        figsize=(8.5, 3),
    )


def am2_q5():
    flow_diagram(
        p("am2_q5.png"), "モデルインバージョン攻撃",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1.2, "text": "入力を調整しながら\nAIモデルに問い合わせ", "color": BLUE, "fontsize": 9},
            {"x": 3.5, "y": 3, "w": 2.6, "h": 1.2, "text": "出力結果を解析", "color": GREEN, "fontsize": 10},
            {"x": 6.7, "y": 3, "w": 2.8, "h": 1.2, "text": "学習に使った\n元データを推定", "color": RED, "fontsize": 9},
        ],
        arrows=[(2.8, 3.6, 3.5, 3.6), (6.1, 3.6, 6.7, 3.6)],
        figsize=(9, 3),
    )


def am2_q6():
    table_diagram(
        p("am2_q6.png"), "XML署名の種類",
        headers=["種類", "署名対象の位置"],
        rows=[["エンベロープド署名", "署名対象XML文書の内部に署名を格納"],
              ["エンベロッピング署名(イ)", "署名情報が署名対象を包み込む"],
              ["デタッチ署名", "署名対象は署名情報の外部(別ファイル等)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q7():
    flow_diagram(
        p("am2_q7.png"), "IPスプーフィングによるバックスキャッター(DDoS)",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "攻撃者", "color": RED, "fontsize": 11},
            {"x": 3, "y": 3, "w": 2.6, "h": 1.2, "text": "多数のホストへ\nSYN(送信元=A詐称)", "color": YELLOW, "fontsize": 9},
            {"x": 6, "y": 3, "w": 2.8, "h": 1.2, "text": "IPアドレスA\n(SYN/ACK集中で妨害)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.6, 3.6, 6, 3.6, "応答が集中")],
        figsize=(9, 3),
    )


def am2_q8():
    flow_diagram(
        p("am2_q8.png"), "ドメインフロンティング",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "マルウェア", "color": RED, "fontsize": 10},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "CDN\n(正規ドメインでSNI偽装)", "color": YELLOW, "fontsize": 9},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "攻撃者サーバ\n(実際の接続先)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6, "正規に見せる"), (5.8, 3.6, 6.2, 3.6, "実際の通信")],
        figsize=(9, 3),
    )


def am2_q9():
    table_diagram(
        p("am2_q9.png"), "情報理論的安全性 vs 計算量的安全性",
        headers=["方式", "安全性の根拠"],
        rows=[["ワンタイムパッド", "情報理論的安全性(解読が理論上不可能)"],
              ["RSA・DH・楕円曲線", "計算量的安全性(計算コストが莫大)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am2_q10():
    table_diagram(
        p("am2_q10.png"), "認証デバイスの特性比較",
        headers=["方式", "特徴"],
        rows=[["虹彩認証(成人)", "経年変化がほぼなく更新不要 ✓"],
              ["指静脈認証", "近赤外光利用、照明の影響を受けにくい"],
              ["接触型ICカード", "接触端子から給電(誘導起電力ではない)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q11():
    flow_diagram(
        p("am2_q11.png"), "Identity Proofing(身元確認)= 登録時の確認",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1.2, "text": "利用者登録\n申請", "color": BLUE, "fontsize": 10},
            {"x": 3.3, "y": 3, "w": 3, "h": 1.2, "text": "写真付き身分証と\n本人を照合", "color": GREEN, "fontsize": 9},
            {"x": 6.8, "y": 3, "w": 2.6, "h": 1.2, "text": "登録完了", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.8, 3.6, 3.3, 3.6), (6.3, 3.6, 6.8, 3.6)],
        figsize=(9, 3),
    )


def am2_q12():
    table_diagram(
        p("am2_q12.png"), "MITREの役割",
        headers=["組織", "役割"],
        rows=[["MITRE", "CVE事務局、ATT&CK等の攻撃ナレッジベース公開"],
              ["NIST等", "ガイドライン・技術仕様の発行"],
              ["ENISA", "EU加盟国のセキュリティレベル向上支援"],
              ["JPCERT/CC", "国内インシデント対応の技術支援"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 3),
    )


def am2_q13():
    table_diagram(
        p("am2_q13.png"), "CSIRT / PSIRT / SOC の違い",
        headers=["組織", "担当範囲"],
        rows=[["CSIRT", "自組織の情報システム全般のインシデント対応"],
              ["PSIRT", "自社が開発・提供する製品自体の脆弱性対応 ✓"],
              ["SOC", "monitoring:ログ監視が主体"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q14():
    flow_diagram(
        p("am2_q14.png"), "UEBA:普段の挙動から逸脱した異常を検知",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "利用者・機器の\n普段の挙動を学習", "color": BLUE, "fontsize": 9},
            {"x": 3.8, "y": 3, "w": 3, "h": 1.2, "text": "逸脱する異常な\n振る舞いを検知", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 3.8, 3.6)],
        figsize=(8, 3),
    )


def am2_q15():
    flow_diagram(
        p("am2_q15.png"), "CSPM:クラウド設定の継続監視",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "クラウド環境の\n設定を継続監視", "color": BLUE, "fontsize": 9},
            {"x": 3.8, "y": 3, "w": 3, "h": 1.2, "text": "誤設定・過剰な\nアクセス権限を検知", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 3.8, 3.6)],
        figsize=(8, 3),
    )


def am2_q16():
    table_diagram(
        p("am2_q16.png"), "CSRF対策 vs XSS対策",
        headers=["対策", "効果"],
        rows=[["重要操作時に再認証", "CSRF対策として有効"],
              ["秘密トークンの照合", "CSRF対策として有効"],
              ["Refererの確認", "CSRF対策として有効"],
              ["特殊文字のエスケープ", "XSS対策(CSRFには無効)"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(7.5, 2.8),
    )


def am2_q17():
    flow_diagram(
        p("am2_q17.png"), "IEEE 802.1X:EAPによる認証の枠組み",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "クライアント\n(サプリカント)", "color": BLUE, "fontsize": 9},
            {"x": 3, "y": 3, "w": 2.6, "h": 1.2, "text": "アクセスポイント\nEAPで中継", "color": GREEN, "fontsize": 9},
            {"x": 6, "y": 3, "w": 2.6, "h": 1.2, "text": "認証サーバ\n許可を判断", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.6, 3.6, 6, 3.6)],
        figsize=(9, 3),
    )


def am2_q18():
    table_diagram(
        p("am2_q18.png"), "Ajax:非同期通信で再読込みなしに更新",
        headers=["従来", "Ajax"],
        rows=[["ページ全体を再読込み", "必要な部分だけ非同期通信"], ["応答を待つ間操作不可", "サーバ応答を待たず操作継続"]],
        figsize=(6.5, 2.2),
    )


def am2_q19():
    table_diagram(
        p("am2_q19.png"), "OSPF vs RIP-2",
        headers=["特徴", "RIP-2", "OSPF"],
        rows=[["方式", "距離ベクトル型", "リンクステート型 ✓"],
              ["更新間隔", "30秒ごと", "変化時のみ(トリガー)"],
              ["可変長サブネット", "対応(v2)", "対応"]],
        highlight=[(0, 2)],
        figsize=(7, 2.6),
    )


def am2_q20():
    table_diagram(
        p("am2_q20.png"), "HTTPステータスコード体系",
        headers=["範囲", "意味"],
        rows=[["1xx", "情報:処理継続中"], ["2xx", "成功"],
              ["3xx", "リダイレクトなど追加動作が必要 ✓"], ["4xx", "クライアント側エラー"], ["5xx", "サーバ側エラー"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(6, 3),
    )


def am2_q21():
    flow_diagram(
        p("am2_q21.png"), "コミット完了のタイミング=ログファイル書込み完了時",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1, "text": "更新命令実行", "color": BLUE, "fontsize": 9},
            {"x": 3.1, "y": 3, "w": 2.6, "h": 1, "text": "ログバッファへ\n書込み", "color": BLUE, "fontsize": 9},
            {"x": 6, "y": 3, "w": 3, "h": 1, "text": "ログファイルへ\n書込み完了=コミット確定", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(2.8, 3.5, 3.1, 3.5), (5.7, 3.5, 6, 3.5)],
        figsize=(9.5, 3),
    )


def am2_q22():
    layered_diagram(
        p("am2_q22.png"), "サンドイッチテスト = トップダウン+ボトムアップ",
        ["アプリケーション層(単体テスト済)", "ミドルウェア層(単体テスト済)", "デバイスドライバ層(単体テスト済)", "ハードウェア"],
        figsize=(6.5, 3.4), fontsize=10,
    )


def am2_q23():
    flow_diagram(
        p("am2_q23.png"), "請負契約:取決めがなければ著作権は請負人(開発者)に帰属",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.6, "h": 1.2, "text": "請負人\n(開発者)", "color": GREEN, "fontsize": 10},
            {"x": 5, "y": 3, "w": 2.6, "h": 1.2, "text": "注文者\n(委託元)", "color": GRAY, "fontsize": 10},
        ],
        arrows=[],
        figsize=(8, 3),
    )


def am2_q24():
    table_diagram(
        p("am2_q24.png"), "可用性の計算:2100時間中10時間停止",
        headers=["項目", "時間"],
        rows=[["全体期間(4/1〜6/30)", "2,184時間"], ["バージョンアップ停止(除外)", "-84時間"],
              ["サービス提供時間", "2,100時間"], ["ハードウェア故障停止", "10時間"],
              ["可用性", "(2100-10)/2100 = 99.52%"]],
        highlight=[(4, 0), (4, 1)],
        figsize=(7, 3.2),
    )


def am2_q25():
    flow_diagram(
        p("am2_q25.png"), "監査計画はリスク評価に基づき随時見直す",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "組織内外の環境変化\nでリスクが変化", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3, "h": 1.2, "text": "監査計画を\n見直し・変更", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8, 3),
    )


AM1_FUNCS = {i: f for i, f in enumerate(
    [am1_q1, am1_q2, am1_q3, am1_q4, am1_q5, am1_q6, am1_q7, am1_q8, am1_q9, am1_q10,
     am1_q11, am1_q12, am1_q13, am1_q14, am1_q15, am1_q16, am1_q17, am1_q18, am1_q19, am1_q20,
     am1_q21, am1_q22, am1_q23, am1_q24, am1_q25, am1_q26, am1_q27, am1_q28, am1_q29, am1_q30], start=1)}

AM2_FUNCS = {i: f for i, f in enumerate(
    [am2_q1, am2_q2, am2_q3, am2_q4, am2_q5, am2_q6, am2_q7, am2_q8, am2_q9, am2_q10,
     am2_q11, am2_q12, am2_q13, am2_q14, am2_q15, am2_q16, am2_q17, am2_q18, am2_q19, am2_q20,
     am2_q21, am2_q22, am2_q23, am2_q24, am2_q25], start=1)}


def main():
    print("Generating AM1 diagrams...")
    for no, func in AM1_FUNCS.items():
        func()
        print(f"  am1_q{no} done")
    print("Generating AM2 diagrams...")
    for no, func in AM2_FUNCS.items():
        func()
        print(f"  am2_q{no} done")
    print("All diagrams generated.")


if __name__ == "__main__":
    main()
