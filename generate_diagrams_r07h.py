# -*- coding: utf-8 -*-
"""
令和7年度春期 午前I・II 全55問の解説用図解を生成する。
出力: images/diagrams/r07h_am1_qN.png / r07h_am2_qN.png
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
        p("r07h_am1_q1.png"), "二分探索:区間幅は反復ごとに半減(約10回で収束)",
        x=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        y=[1, 0.5, 0.25, 0.125, 0.0625, 0.031, 0.0156, 0.0078, 0.0039, 0.002, 0.001],
        xlabel="実行回数", ylabel="区間幅(x1-x)", figsize=(7, 3.5),
        hline=0.001,
    )


def am1_q2():
    table_diagram(
        p("r07h_am1_q2.png"), "過学習の解消:訓練データを加工し量を増やす",
        headers=["対応", "適否"],
        rows=[["訓練データをテストに流用", "不適切(評価が歪む)"],
              ["データ拡張で訓練データ量を増やす(イ)", "適切"],
              ["モデルをより複雑にする", "不適切(悪化)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(8, 2.6),
    )


def am1_q3():
    table_diagram(
        p("r07h_am1_q3.png"), "スタック出力順列:カタラン数C3=5通り",
        headers=["項目", "値"],
        rows=[["入力順序", "A, B, C"], ["出力可能な順列数(ウ)", "5通り(カタラン数)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6.5, 2.2),
    )


def am1_q4():
    table_diagram(
        p("r07h_am1_q4.png"), "CPI×クロック周期=1命令の処理時間、A/B=2倍",
        headers=["コンピュータ", "クロック周期", "CPI", "1命令の時間"],
        rows=[["A", "1ナノ秒", "4.0", "4ナノ秒"], ["B", "4ナノ秒", "0.5", "2ナノ秒(ウ:A/B=2倍)"]],
        highlight=[(1, 3)],
        figsize=(8.5, 2.6),
    )


def am1_q5():
    table_diagram(
        p("r07h_am1_q5.png"), "稼働率が等しい⇒MTTR/MTBFの比が等しい",
        headers=["条件", "常に成り立つ関係"],
        rows=[["α_A = α_B", "MTTR_A/MTBF_A = MTTR_B/MTBF_B(イ)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2),
    )


def am1_q6():
    stages_diagram(
        p("r07h_am1_q6.png"), "LRU参照列:最後の4は6000番地に置換",
        stages=["1,2,3,4", "→2(hit)", "→5(miss:1を置換)", "→3(hit)", "→1(miss:4を置換)",
                "→6(miss:2を置換)", "→5(hit)", "→4(miss:3=6000番地を置換)"],
        figsize=(11, 2.4), highlight_idx=7,
    )


def am1_q7():
    flow_diagram(
        p("r07h_am1_q7.png"), "IoT間欠動作:平均電流≦1μAとなる待機時間≧111.1秒",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "動作10ミリ秒\n10mA", "color": RED, "fontsize": 10},
            {"x": 3.6, "y": 3, "w": 4, "h": 1.2, "text": "待機時間t\n0.1μA", "color": BLUE, "fontsize": 10},
            {"x": 8, "y": 3, "w": 3.5, "h": 1.2, "text": "平均電流≦1μA\n⇒t≧111.1秒(ウ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(3.2, 3.6, 3.6, 3.6), (7.6, 3.6, 8, 3.6)],
        figsize=(12, 3),
    )


def am1_q8():
    table_diagram(
        p("r07h_am1_q8.png"), "SVG:XML形式で図形をベクター記述",
        headers=["フォーマット", "特徴"],
        rows=[["SVG(ウ)", "W3C標準、XMLで図形記述、ベクター形式"],
              ["PNG/TIFF", "ラスター(ビットマップ)形式"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.4),
    )


def am1_q9():
    flow_diagram(
        p("r07h_am1_q9.png"), "第2正規形→第3正規形:候補キー外の推移的関数従属を分解",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "候補キー以外の属性間に\n関数従属性がある(イ)", "color": YELLOW, "fontsize": 10},
            {"x": 5, "y": 3, "w": 4, "h": 1.4, "text": "その関係を分解し\n第3正規形へ", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(10, 3),
    )


def am1_q10():
    flow_diagram(
        p("r07h_am1_q10.png"), "ON DELETE CASCADE:親削除で子行も自動削除",
        boxes=[
            {"x": 0.3, "y": 3, "w": 3.5, "h": 1.2, "text": "商品表の行を削除", "color": RED, "fontsize": 10},
            {"x": 4.3, "y": 3, "w": 3.5, "h": 1.2, "text": "CASCADE(ア)", "color": YELLOW, "fontsize": 10},
            {"x": 8.3, "y": 3, "w": 3.5, "h": 1.2, "text": "受注表の該当行も\n自動削除", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(3.8, 3.6, 4.3, 3.6), (7.8, 3.6, 8.3, 3.6)],
        figsize=(12.5, 3),
    )


def am1_q11():
    table_diagram(
        p("r07h_am1_q11.png"), "PoE:LANケーブルでデータと電力を同時供給",
        headers=["用語", "説明"],
        rows=[["PoE(イ)", "LANケーブルでAP/IP電話機に給電"],
              ["PLC/UPS/USB", "電力線通信/無停電電源/周辺機器接続"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.4),
    )


def am1_q12():
    table_diagram(
        p("r07h_am1_q12.png"), "CRYPTREC暗号リストの区分",
        headers=["リスト", "内容"],
        rows=[["電子政府推奨暗号リスト(ウ)", "安全性・実装性能確認済、利用実績十分/普及見込みで推奨"],
              ["推奨候補暗号リスト", "将来的に推奨リスト入りが見込まれる技術"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.6),
    )


def am1_q13():
    flow_diagram(
        p("r07h_am1_q13.png"), "SBOM管理ツール:構成部品を把握し脆弱性を管理",
        boxes=[
            {"x": 0.3, "y": 3, "w": 3.8, "h": 1.4, "text": "ソフトウェアの\n構成部品一覧(SBOM)", "color": BLUE, "fontsize": 10},
            {"x": 4.6, "y": 3, "w": 4.5, "h": 1.4, "text": "既知の脆弱性情報と\n突合し脆弱性管理(イ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.1, 3.7, 4.6, 3.7)],
        figsize=(10.5, 3),
    )


def am1_q14():
    table_diagram(
        p("r07h_am1_q14.png"), "OSコマンドインジェクション対策",
        headers=["対策", "適否"],
        rows=[["シェル起動機能を利用した実装を避ける(イ)", "適切"],
              ["SQL文プレースホルダ化", "SQLインジェクション対策"],
              ["メモリ直接アクセス回避", "バッファオーバフロー対策"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.8),
    )


def am1_q15():
    layered_diagram(
        p("r07h_am1_q15.png"), "VPNプロトコルの層関係:TLS→IPsec→L2TP(ウ)",
        layers=["アプリケーション層(上位)", "TLS", "IPsec", "L2TP", "物理層(下位)"],
        highlight_idx=1,
        figsize=(6, 4.5),
    )


def am1_q16():
    flow_diagram(
        p("r07h_am1_q16.png"), "デザインレビュー:設計工程内で成果物の問題点を発見",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "設計工程の成果物\n(設計書など)", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 4.5, "h": 1.4, "text": "設計工程内で\n問題点を発見(ア)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(10.5, 3),
    )


def am1_q17():
    stages_diagram(
        p("r07h_am1_q17.png"), "スクラムイベント:スプリントレビュー(イ)",
        stages=["スプリントプランニング", "デイリースクラム", "スプリントレビュー(イ)", "レトロスペクティブ"],
        highlight_idx=2,
        figsize=(10, 2.3),
    )


def am1_q18():
    table_diagram(
        p("r07h_am1_q18.png"), "EVM: CPI0.9(超過)/SPI1.1(余裕)/TCPI1.2(効率向上要)",
        headers=["指標", "値", "意味"],
        rows=[["CPI", "0.9", "コスト予算超過"],
              ["SPI", "1.1", "スケジュールに余裕"],
              ["TCPI", "1.2", "残作業の効率向上が必要"],
              ["対策(イ)", "-", "コンティンジェンシー予備費の使用検討"]],
        highlight=[(3, 0), (3, 1), (3, 2)],
        figsize=(9.5, 3.2),
    )


def am1_q19():
    table_diagram(
        p("r07h_am1_q19.png"), "クラッシング:外部要員をクリティカルパスへ投入",
        headers=["技法", "内容"],
        rows=[["クラッシング(エ)", "外部から要員調達しクリティカルパス作業に投入"],
              ["ファストトラッキング", "並行実施できる部分を同時に実施"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.4),
    )


def am1_q20():
    bar_chart(
        p("r07h_am1_q20.png"), "月間300時間中、目標停止1.5h・実績停止2.1h→差0.6h(イ)",
        labels=["目標(99.5%)", "実績(99.3%)"],
        values=[1.5, 2.1],
        ylabel="停止時間(h)", highlight_idx=1, unit="h",
        figsize=(6, 3.5),
    )


def am1_q21():
    table_diagram(
        p("r07h_am1_q21.png"), "ウォークスルー法:実取引を追跡しコントロールを検証",
        headers=["選択肢", "ウォークスルー法固有の説明か"],
        rows=[["ア:資料・文書の点検", "実施手段として可"],
              ["イ:関係者への口頭質問", "実施手段として可"],
              ["ウ:プロセス全体を包括的に確認(不適切)", "個別取引の追跡という核心とずれる"],
              ["エ:テストデータ法での確認", "実施手段として可"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(10, 3.2),
    )


def am1_q22():
    flow_diagram(
        p("r07h_am1_q22.png"), "監査手続:十分かつ適切な監査証拠の入手",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "監査項目", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 4.5, "h": 1.4, "text": "十分かつ適切な\n証拠を入手する手続(ウ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(10.5, 3),
    )


def am1_q23():
    table_diagram(
        p("r07h_am1_q23.png"), "DX認定制度の認定基準",
        headers=["基準", "内容"],
        rows=[["認定基準に含まれる(イ)", "経営ビジョン実現のためのDX戦略策定・公表"],
              ["含まれない", "成果目標の達成/中小企業限定/全項目対応"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.4),
    )


def am1_q24():
    flow_diagram(
        p("r07h_am1_q24.png"), "プロビジョニング:需要予測に基づく計画的なリソース調達",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "利用者の需要を予測", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "設備・リソースを計画的に\n調達・強化(エ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am1_q25():
    table_diagram(
        p("r07h_am1_q25.png"), "モデル契約:内部設計と運用テストが準委任型",
        headers=["フェーズ", "契約形態"],
        rows=[["要件定義(a)/システム結合(c)", "状況により準委任又は請負"],
              ["システム内部設計(b)", "準委任型"],
              ["運用テスト(d)", "準委任型"],
              ["答え", "b, d(エ)"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(9.5, 3),
    )


def am1_q26():
    quadrant_diagram(
        p("r07h_am1_q26.png"), "PPM:市場成長率×市場シェアで資源配分を検討",
        xlabel="市場シェア:低←→高", ylabel="市場成長率:低←→高",
        quadrant_labels=["問題児\n(成長率高・シェア低)", "花形\n(成長率高・シェア高)",
                          "負け犬\n(成長率低・シェア低)", "金のなる木\n(成長率低・シェア高)"],
        highlight_idx=None, figsize=(6.5, 6),
    )


def am1_q27():
    stages_diagram(
        p("r07h_am1_q27.png"), "エッジAI:クラウドで学習→エッジで推論(イ)",
        stages=["クラウドで学習\n(教師データで訓練)", "学習済みモデルを配布", "エッジデバイスで推論(イ)\n実データを識別"],
        highlight_idx=2,
        figsize=(9.5, 2.4),
    )


def am1_q28():
    flow_diagram(
        p("r07h_am1_q28.png"), "マシンビジョン:AIが目視検査を代替",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "カメラ画像を\nAIが解析", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "人間の目視検査を代替し\n検査効率を向上(エ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am1_q29():
    line_chart(
        p("r07h_am1_q29.png"), "損益分岐点分析:変動費率0.6、売上8,000万円で変動費4,800万円",
        x=[7000, 8000, 9000],
        y=[-200, 200, 600],
        xlabel="売上高(万円)", ylabel="利益(万円)", figsize=(7, 3.5),
        annotate=[(8000, 200, "変動費率0.6\n変動費4,800万円")],
    )


def am1_q30():
    table_diagram(
        p("r07h_am1_q30.png"), "生成AIと著作権:類似性・依拠性があれば侵害の可能性",
        headers=["状況", "著作権侵害の可能性"],
        rows=[["生成画像が既存著作物に類似し公開(イ)", "侵害となる可能性がある"],
              ["「いかなる場合も」侵害/非侵害と断定", "誤り(個別判断が必要)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(10, 2.4),
    )


# ===================== 午前II =====================

def am2_q1():
    flow_diagram(
        p("r07h_am2_q1.png"), "DRDoS攻撃:送信元偽装+応答増幅で標的に集中",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "攻撃者が送信元を\n標的に偽装した問合せ", "color": RED, "fontsize": 9},
            {"x": 3.6, "y": 3, "w": 3, "h": 1.2, "text": "多数のDNSサーバ\n(踏み台)", "color": YELLOW, "fontsize": 9},
            {"x": 7, "y": 3, "w": 3.3, "h": 1.2, "text": "増幅された大量応答が\n標的に集中(ウ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 3.6, 3.6), (6.6, 3.6, 7, 3.6)],
        figsize=(11.5, 3),
    )


def am2_q2():
    flow_diagram(
        p("r07h_am2_q2.png"), "SAML:IdPが認証しアサーションをSPが検証",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.4, "text": "IdPが\n利用者認証", "color": BLUE, "fontsize": 10},
            {"x": 3.6, "y": 3, "w": 3.5, "h": 1.4, "text": "認証成功後に\nアサーション発行", "color": YELLOW, "fontsize": 10},
            {"x": 7.5, "y": 3, "w": 3.5, "h": 1.4, "text": "SPがアサーションを\n検証しアクセス許可(ア)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(3.2, 3.7, 3.6, 3.7), (7.1, 3.7, 7.5, 3.7)],
        figsize=(12, 3),
    )


def am2_q3():
    flow_diagram(
        p("r07h_am2_q3.png"), "SHA-512/256:512ビット出力を256ビットに切り詰め",
        boxes=[
            {"x": 0.3, "y": 3, "w": 3.5, "h": 1.4, "text": "入力データに\nSHA-512を1回適用", "color": BLUE, "fontsize": 10},
            {"x": 4.3, "y": 3, "w": 3, "h": 1.4, "text": "512ビット\nの値を出力", "color": YELLOW, "fontsize": 10},
            {"x": 7.8, "y": 3, "w": 3.5, "h": 1.4, "text": "256ビットに\n切り詰めて出力(ウ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(3.8, 3.7, 4.3, 3.7), (7.3, 3.7, 7.8, 3.7)],
        figsize=(12, 3),
    )


def am2_q4():
    table_diagram(
        p("r07h_am2_q4.png"), "カミンスキー攻撃対策:送信元ポート番号のランダム化",
        headers=["対策", "効果"],
        rows=[["送信元ポート番号のランダム化(エ)", "偽応答の一致確率を大幅に低減"],
              ["トランザクションID固定/推測容易", "キャッシュポイズニングされやすい"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.4),
    )


def am2_q5():
    flow_diagram(
        p("r07h_am2_q5.png"), "クリプトジャッキング:PCに不正侵入しリソースでマイニング",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "PCに不正アクセス", "color": RED, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "リソースを無断利用し\n暗号資産をマイニング(ア)", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am2_q6():
    table_diagram(
        p("r07h_am2_q6.png"), "TLSデジタル証明書:鍵交換と通信相手認証に利用",
        headers=["記述", "適否"],
        rows=[["TLSで鍵交換・相手認証に利用(イ)", "適切"],
              ["X.400で標準化", "誤り(実際はX.509)"],
              ["申請者の秘密鍵にCAが署名", "誤り(公開鍵に署名)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.8),
    )


def am2_q7():
    flow_diagram(
        p("r07h_am2_q7.png"), "Mirai:ランダムIPに感染拡大しC&C指令でDDoS",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3.5, "h": 1.4, "text": "ランダムな宛先IPで\nIoT機器に感染拡大", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.4, "text": "C&Cサーバから\n指令を受信", "color": YELLOW, "fontsize": 9},
            {"x": 7.5, "y": 3, "w": 3.2, "h": 1.4, "text": "標的にDDoS攻撃(エ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.7, 3.7, 4, 3.7), (7.2, 3.7, 7.5, 3.7)],
        figsize=(11, 3),
    )


def am2_q8():
    flow_diagram(
        p("r07h_am2_q8.png"), "コネクトバック:侵害システムから攻撃者サーバへ通信開始",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "侵害されたシステム", "color": RED, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "攻撃者のサーバへ\n自ら通信を開始(ウ)", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am2_q9():
    table_diagram(
        p("r07h_am2_q9.png"), "CPS:認証局の認証業務運用に関する規定文書",
        headers=["用語", "説明"],
        rows=[["CPS(ウ)", "認証局の認証業務の運用などに関する詳細規定"],
              ["CP", "証明書ポリシ(適用範囲・信頼度の規定)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.4),
    )


def am2_q10():
    table_diagram(
        p("r07h_am2_q10.png"), "JIS Q 27000:2019 リスク特定の定義",
        headers=["用語", "定義"],
        rows=[["リスク特定(エ)", "リスクを発見・認識・記述するプロセス"],
              ["脅威/脆弱性/リスク対応", "他の用語の定義(混同注意)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.4),
    )


def am2_q11():
    flow_diagram(
        p("r07h_am2_q11.png"), "ISMAP:クラウドサービスを事前評価・登録",
        boxes=[
            {"x": 0.3, "y": 3, "w": 4, "h": 1.4, "text": "政府のセキュリティ\n要件を満たすか評価", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "登録済クラウドを\n政府調達で活用(ウ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am2_q12():
    layered_diagram(
        p("r07h_am2_q12.png"), "NIST CSF 2.0の6機能:GOVERNが追加(ウ)",
        layers=["GOVERN(統治)", "IDENTIFY(特定)", "PROTECT(防御)", "DETECT(検知)", "RESPOND(対応)", "RECOVER(復旧)"],
        highlight_idx=0,
        figsize=(6, 5),
    )


def am2_q13():
    table_diagram(
        p("r07h_am2_q13.png"), "IoC:侵害の痕跡情報(C&C通信履歴など)",
        headers=["情報", "IoCに該当するか"],
        rows=[["C&Cサーバとの通信履歴(ウ)", "該当する(侵害の痕跡)"],
              ["脆弱性情報/失効リスト/FWルール", "該当しない"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.4),
    )


def am2_q14():
    table_diagram(
        p("r07h_am2_q14.png"), "タイミング攻撃対策:処理時間を秘密情報によらず一定に",
        headers=["対策", "対象攻撃"],
        rows=[["演算処理時間を一定化(ア)", "タイミング攻撃"],
              ["電力消費を平滑化", "電力解析攻撃"],
              ["異常検出で秘密情報破壊", "故障利用攻撃"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.8),
    )


def am2_q15():
    stages_diagram(
        p("r07h_am2_q15.png"), "証拠保全の優先順:揮発性の高い情報から",
        stages=["ARPキャッシュ", "動的ルーティングテーブル(ア)", "メモリ内容", "HDD上のファイル", "リモートログ"],
        highlight_idx=1,
        figsize=(11, 2.3),
    )


def am2_q16():
    flow_diagram(
        p("r07h_am2_q16.png"), "OAuth2.0:認可サーバがクライアントに権限付与",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3.3, "h": 1.4, "text": "リソースオーナーが\n許可を与える", "color": BLUE, "fontsize": 9},
            {"x": 3.8, "y": 3, "w": 3.3, "h": 1.4, "text": "認可サーバが\nトークンを発行", "color": YELLOW, "fontsize": 9},
            {"x": 7.4, "y": 3, "w": 3.3, "h": 1.4, "text": "クライアントに適切な\n権限を付与(イ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.5, 3.7, 3.8, 3.7), (7.1, 3.7, 7.4, 3.7)],
        figsize=(11, 3),
    )


def am2_q17():
    flow_diagram(
        p("r07h_am2_q17.png"), "OP25B:管理下→管理外への直接25番ポート送信を制限",
        boxes=[
            {"x": 0.2, "y": 3, "w": 4, "h": 1.4, "text": "ISP管理下ネットワーク\n(感染端末含む)", "color": RED, "fontsize": 9},
            {"x": 4.6, "y": 3, "w": 4.5, "h": 1.4, "text": "25番ポート直接送信を制限(イ)\n→管理外へのスパム拡散を防止", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(4.3, 3.7, 4.6, 3.7)],
        figsize=(10.5, 3),
    )


def am2_q18():
    table_diagram(
        p("r07h_am2_q18.png"), "ルータ接続時:コリジョン非伝搬・ブロードキャスト非中継",
        headers=["項目", "ルータ間セグメント"],
        rows=[["コリジョンの伝搬", "伝搬しない"],
              ["ブロードキャストフレームの中継", "中継しない"],
              ["答え", "ア(伝搬しない/中継しない)"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(9.5, 2.8),
    )


def am2_q19():
    flow_diagram(
        p("r07h_am2_q19.png"), "スパニングツリー:ブリッジ間で情報交換しループ回避",
        boxes=[
            {"x": 0.2, "y": 3, "w": 4, "h": 1.4, "text": "複数ブリッジ間で\nBPDU交換", "color": BLUE, "fontsize": 10},
            {"x": 5, "y": 3, "w": 5, "h": 1.4, "text": "ループ検出・障害時の\n迂回ルート決定(エ)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4.3, 3.7, 5, 3.7)],
        figsize=(11, 3),
    )


def am2_q20():
    table_diagram(
        p("r07h_am2_q20.png"), "GET/POST:GETはリクエスト行、POSTはメッセージボディ",
        headers=["メソッド", "入力データの格納位置"],
        rows=[["GET", "リクエスト行(クエリ文字列)"],
              ["POST", "メッセージボディ"],
              ["答え", "イ"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(8.5, 2.6),
    )


def am2_q21():
    table_diagram(
        p("r07h_am2_q21.png"), "NOT EXISTS:誰の上司でもない従業員=S002,S004,S007",
        headers=["従業員コード", "上司として参照されているか"],
        rows=[["S001, S003, S005, S006", "されている(除外)"],
              ["S002, S004, S007(ウ)", "されていない(抽出対象)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(9.5, 2.6),
    )


def am2_q22():
    table_diagram(
        p("r07h_am2_q22.png"), "SonarQube:静的解析でバグ・重複・脆弱性を自動検出",
        headers=["OSS", "主な用途"],
        rows=[["SonarQube(エ)", "コード品質・脆弱性の静的解析"],
              ["Git/Jenkins/Snort", "バージョン管理/CI/IDS"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.4),
    )


def am2_q23():
    stages_diagram(
        p("r07h_am2_q23.png"), "KPT:Keep, Problem, Try(イ)",
        stages=["Keep(継続)", "Problem(課題)", "Try(次に試す)"],
        highlight_idx=None,
        figsize=(8, 2.2),
    )


def am2_q24():
    table_diagram(
        p("r07h_am2_q24.png"), "可用性計算:提供時間420h、対象内停止7hのみ→98.3%",
        headers=["項目", "時間"],
        rows=[["月間サービス提供時間(14h×30日)", "420時間"],
              ["提供時間内の障害停止", "7時間"],
              ["提供時間外の復旧・保守(対象外)", "3時間+8時間"],
              ["可用性=(420-7)/420(ウ)", "98.3%"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(10, 3),
    )


def am2_q25():
    table_diagram(
        p("r07h_am2_q25.png"), "内部統制ITの統制目標:記録の網羅性・正確性=信頼性",
        headers=["統制目標", "内容"],
        rows=[["信頼性(エ)", "記録された取引に漏れ・重複がないこと"],
              ["可用性/機密性/準拠性", "継続利用/秘匿/法令遵守"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9.5, 2.6),
    )


AM1_FUNCS = {i: f for i, f in enumerate(
    [am1_q1, am1_q2, am1_q3, am1_q4, am1_q5, am1_q6, am1_q7, am1_q8, am1_q9, am1_q10,
     am1_q11, am1_q12, am1_q13, am1_q14, am1_q15, am1_q16, am1_q17, am1_q18, am1_q19, am1_q20,
     am1_q21, am1_q22, am1_q23, am1_q24, am1_q25, am1_q26, am1_q27, am1_q28, am1_q29, am1_q30],
    start=1)}

AM2_FUNCS = {i: f for i, f in enumerate(
    [am2_q1, am2_q2, am2_q3, am2_q4, am2_q5, am2_q6, am2_q7, am2_q8, am2_q9, am2_q10,
     am2_q11, am2_q12, am2_q13, am2_q14, am2_q15, am2_q16, am2_q17, am2_q18, am2_q19, am2_q20,
     am2_q21, am2_q22, am2_q23, am2_q24, am2_q25],
    start=1)}


def main():
    print("Generating r07h AM1 diagrams...")
    for i, f in AM1_FUNCS.items():
        f()
        print(f"  am1_q{i} done")
    print("Generating r07h AM2 diagrams...")
    for i, f in AM2_FUNCS.items():
        f()
        print(f"  am2_q{i} done")
    print("All r07h diagrams generated.")


if __name__ == "__main__":
    main()
