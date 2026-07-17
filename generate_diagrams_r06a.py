# -*- coding: utf-8 -*-
"""
令和6年秋期 午前I・II 全55問の解説用図解を生成する。
出力: images/diagrams/r06a_am1_qN.png / r06a_am2_qN.png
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
    stages_diagram(
        p("r06a_am1_q1.png"), "交差検証:学習用と評価用を入れ替えながら繰り返す",
        ["分割1: 評価", "分割2: 評価", "分割3: 評価", "分割4: 評価"],
        highlight_idx=None, figsize=(8.5, 2),
    )


def am1_q2():
    flow_diagram(
        p("r06a_am1_q2.png"), "逆ポーランド表記法: A+B×C → ABC×+",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.6, "h": 1, "text": "① B×C\n→ BC×", "color": BLUE, "fontsize": 11},
            {"x": 3.5, "y": 3, "w": 2.6, "h": 1, "text": "② A + (BC×)\n→ ABC×+", "color": GREEN, "fontsize": 11},
        ],
        arrows=[(2.9, 3.5, 3.5, 3.5)],
        figsize=(7.5, 3),
    )


def am1_q3():
    table_diagram(
        p("r06a_am1_q3.png"), "ハッシュ衝突条件: a-bがnの倍数",
        headers=["条件", "意味"],
        rows=[["h(a) = h(b)", "a mod n = b mod n"], ["a - bがnの倍数(イ)", "衝突が発生する"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6.5, 2),
    )


def am1_q4():
    table_diagram(
        p("r06a_am1_q4.png"), "実効メモリアクセス時間の計算",
        headers=["項目", "値"],
        rows=[["ヒット率", "95%"], ["キャッシュ時間", "1/30"], ["主記憶時間", "1"],
              ["実効時間", "0.95×1/30+0.05×1≒0.08"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(6.5, 2.6),
    )


def am1_q5():
    table_diagram(
        p("r06a_am1_q5.png"), "セッション共有クラスタ:1台障害でも継続",
        headers=["構成", "サービス", "トランザクション"],
        rows=[["コールドスタンバイ", "中断する", "継続できない"],
              ["セッション非共有クラスタ", "継続できない", "継続できる"],
              ["セッション共有クラスタ(エ)", "継続できる", "継続できる"]],
        highlight=[(2, 1), (2, 2)],
        figsize=(8, 2.6),
    )


def am1_q6():
    table_diagram(
        p("r06a_am1_q6.png"), "ページング方式の長所:外部断片化なし",
        headers=["方式", "単位", "外部断片化"],
        rows=[["セグメンテーション", "可変長", "発生する"], ["ページング(エ)", "固定長", "発生しない"]],
        highlight=[(1, 1), (1, 2)],
        figsize=(6.5, 2.2),
    )


def am1_q7():
    stages_diagram(
        p("r06a_am1_q7.png"), "コンパイラの処理順序(コード生成前)",
        ["字句解析", "構文解析", "意味解析", "最適化"], highlight_idx=3, figsize=(9, 2.2),
    )


def am1_q8():
    table_diagram(
        p("r06a_am1_q8.png"), "アクチュエーター:エネルギー→動きに変換",
        headers=["用語", "役割"],
        rows=[["アクチュエーター(ウ)", "エネルギーを回転・直進などの動きに変換"],
              ["センサー", "物理量を電気信号に変換"],
              ["コントローラ", "目標値と制御量を比較し操作量を出力"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am1_q9():
    table_diagram(
        p("r06a_am1_q9.png"), "動画配信の帯域幅計算",
        headers=["項目", "値"],
        rows=[["解像度", "800×600"], ["色深度", "24ビット"], ["フレームレート", "30fps"],
              ["帯域幅", "800×600×24×30≒350Mbps"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(6.5, 2.8),
    )


def am1_q10():
    table_diagram(
        p("r06a_am1_q10.png"), "3表から得られない情報",
        headers=["表", "含む情報"],
        rows=[["販売代理店別日別販売", "代理店ID・日付・商品ID・数量"],
              ["商品購入", "顧客ID・代理店ID・商品ID(日付なし)"],
              ["→ 代理店ごとの購入者数の日別差異(ウ)", "算出不可(顧客×日付の紐付けなし)"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(8.5, 2.8),
    )


def am1_q11():
    table_diagram(
        p("r06a_am1_q11.png"), "DNS:正引きと逆引き",
        headers=["用語", "内容"],
        rows=[["正引き", "ホスト名→IPアドレス"], ["逆引き(ウ)", "IPアドレス→ホスト名"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6, 2),
    )


def am1_q12():
    flow_diagram(
        p("r06a_am1_q12.png"), "arpコマンドでMACアドレスを確認",
        boxes=[
            {"x": 0.3, "y": 3, "w": 2.6, "h": 1, "text": "PC\n(arpコマンド実行)", "color": BLUE, "fontsize": 10},
            {"x": 3.5, "y": 3, "w": 3, "h": 1, "text": "ARPテーブル\nIP↔MACの対応", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(2.9, 3.5, 3.5, 3.5)],
        figsize=(7.5, 3),
    )


def am1_q13():
    flow_diagram(
        p("r06a_am1_q13.png"), "ディープフェイクを悪用した攻撃",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "AIでCEOの\n音声を合成", "color": RED, "fontsize": 10},
            {"x": 3.6, "y": 3, "w": 3, "h": 1.2, "text": "従業員に電話し\n送金を指示", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(3, 3.6, 3.6, 3.6)],
        figsize=(8, 3),
    )


def am1_q14():
    table_diagram(
        p("r06a_am1_q14.png"), "CVE識別子:製品の脆弱性を識別",
        headers=["識別子", "対象"],
        rows=[["CVE(ウ)", "製品に含まれる個々の脆弱性"], ["CCE", "セキュリティ設定項目"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6, 2),
    )


def am1_q15():
    table_diagram(
        p("r06a_am1_q15.png"), "DNSキャッシュポイズニング対策",
        headers=["対策", "有効性"],
        rows=[["問合せIDをランダム化(イ)", "推測されにくくなり有効"],
              ["送信元ポートを53に固定", "推測されやすくなり逆効果"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.2),
    )


def am1_q16():
    flow_diagram(
        p("r06a_am1_q16.png"), "エクスプロイトコード:脆弱性を悪用するコード",
        boxes=[
            {"x": 0.3, "y": 3, "w": 3, "h": 1.2, "text": "ソフトウェアの脆弱性", "color": RED, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3, "h": 1.2, "text": "エクスプロイトコード\nで悪用/検証", "color": YELLOW, "fontsize": 9},
        ],
        arrows=[(3.3, 3.6, 4, 3.6)],
        figsize=(8, 3),
    )


def am1_q17():
    table_diagram(
        p("r06a_am1_q17.png"), "使用性(習得性)の指標例",
        headers=["指標例", "評価観点"],
        rows=[["1時間以内に使用方法を習得(イ)", "習得性(使用性)"],
              ["障害から1時間以内に復旧", "信頼性"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am1_q18():
    flow_diagram(
        p("r06a_am1_q18.png"), "スコープ管理:外部連携作業を別プロジェクトへ",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "外部システムの\nリリース延期", "color": RED, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "連携作業を\n別プロジェクトへ切出し", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6, "スコープ見直し")],
        figsize=(8.5, 3),
    )


def am1_q19():
    flow_diagram(
        p("r06a_am1_q19.png"), "ファストトラッキング:作業を並行実施",
        boxes=[
            {"x": 0.2, "y": 3.3, "w": 2.6, "h": 1, "text": "設計完了\nモジュールから順に", "color": BLUE, "fontsize": 9},
            {"x": 3.3, "y": 3.3, "w": 2.6, "h": 1, "text": "並行して\nプログラム開発", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.8, 3.8, 3.3, 3.8, "順次→並行")],
        figsize=(7.5, 3),
    )


def am1_q20():
    table_diagram(
        p("r06a_am1_q20.png"), "RTOとRLOの組合せ",
        headers=["指標", "意味", "例(エ)"],
        rows=[["RTO", "目標復旧時間", "中断から1日以内"], ["RLO", "目標復旧レベル", "重要サービスに限定して復旧"]],
        highlight=[(0, 2), (1, 2)],
        figsize=(7.5, 2.3),
    )


def am1_q21():
    flow_diagram(
        p("r06a_am1_q21.png"), "ウォークスルー法:プロセスを追跡して確認",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1, "text": "生成→入力→処理\n→出力→活用", "color": BLUE, "fontsize": 9},
            {"x": 3.5, "y": 3, "w": 3, "h": 1, "text": "書面上/実際に\n追跡して確認", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.8, 3.5, 3.5, 3.5)],
        figsize=(8, 3),
    )


def am1_q22():
    flow_diagram(
        p("r06a_am1_q22.png"), "フォローアップ:改善提案の実施状況をモニタリング",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "監査報告書の\n改善提案", "color": BLUE, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "実施状況を収集し\nモニタリング(ウ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q23():
    table_diagram(
        p("r06a_am1_q23.png"), "DX推進指標:ITシステムに求められる要素",
        headers=["確認事項", "適否"],
        rows=[["環境変化に迅速対応できるか(イ)", "適切"],
              ["ビッグデータの事後分析重視か", "不適切(リアルタイム性も重要)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am1_q24():
    bar_chart(
        p("r06a_am1_q24.png"), "BPRシナリオ別の年間効果額(万円)",
        labels=["a:4人委託", "b:4人非委託", "c:5人委託", "d:5人非委託"],
        values=[340, 640, 100, 400], ylabel="効果額(万円)",
        highlight_idx=1, unit="万円", figsize=(7, 3.8),
    )


def am1_q25():
    table_diagram(
        p("r06a_am1_q25.png"), "UML図:業務フローの表現に適した図",
        headers=["UML図", "表現内容"],
        rows=[["アクティビティ図(ア)", "分岐・並行処理・同期"], ["ユースケース図", "利用者とシステムの相互作用"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am1_q26():
    flow_diagram(
        p("r06a_am1_q26.png"), "コ・クリエーション戦略:顧客と共に価値創造",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1.2, "text": "顧客・\n企業ネットワーク", "color": BLUE, "fontsize": 9},
            {"x": 3.5, "y": 3, "w": 3.2, "h": 1.2, "text": "経験を含む\n差別化価値を共創", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.8, 3.6, 3.5, 3.6)],
        figsize=(8, 3),
    )


def am1_q27():
    stages_diagram(
        p("r06a_am1_q27.png"), "研究→開発→事業化→産業化の障壁",
        ["研究", "魔の川", "開発", "死の谷", "事業化", "ダーウィンの海", "産業化"],
        highlight_idx=5, figsize=(11, 2),
    )


def am1_q28():
    flow_diagram(
        p("r06a_am1_q28.png"), "部品所要量計算:Aの出荷300個→bの正味所要量600個",
        boxes=[
            {"x": 0.2, "y": 3.5, "w": 2.2, "h": 1, "text": "A出荷300\n-在庫100\n=新規生産200", "color": BLUE, "fontsize": 9},
            {"x": 2.8, "y": 3.5, "w": 2.2, "h": 1, "text": "a所要600\n-在庫100\n=新規生産500", "color": GREEN, "fontsize": 9},
            {"x": 5.4, "y": 3.5, "w": 2.6, "h": 1, "text": "b粗所要\n400(A用)+500(a用)\n=900", "color": YELLOW, "fontsize": 9},
            {"x": 8.4, "y": 3.5, "w": 2, "h": 1, "text": "b正味\n900-300\n=600", "color": RED, "fontsize": 9},
        ],
        arrows=[(2.4, 4, 2.8, 4), (5, 4, 5.4, 4), (8, 4, 8.4, 4)],
        figsize=(11, 3.5),
    )


def am1_q29():
    flow_diagram(
        p("r06a_am1_q29.png"), "経営理念→経営戦略→事業戦略への分解",
        boxes=[
            {"x": 2.5, "y": 3.6, "w": 3, "h": 1, "text": "経営理念(最上位)", "color": RED, "fontsize": 10},
            {"x": 2.5, "y": 2.2, "w": 3, "h": 1, "text": "経営戦略", "color": YELLOW, "fontsize": 10},
            {"x": 2.5, "y": 0.8, "w": 3, "h": 1, "text": "事業戦略(具体化)", "color": GREEN, "fontsize": 10},
        ],
        arrows=[(4, 3.6, 4, 3.2), (4, 2.2, 4, 1.8)],
        figsize=(8, 4.8),
    )


def am1_q30():
    table_diagram(
        p("r06a_am1_q30.png"), "労働者派遣法における適否",
        headers=["行為", "適否"],
        rows=[["派遣期間を3年とする契約(ア)", "適切"],
              ["履歴書提出を求め書類選考", "不適切(事前面接に該当)"],
              ["性別を指定して派遣要求", "不適切"],
              ["苦情処理をB社に丸投げ", "不適切"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 3),
    )


# ===================== 午前II =====================

def am2_q1():
    table_diagram(
        p("r06a_am2_q1.png"), "AAAフレームワークの3要素",
        headers=["要素", "内容"],
        rows=[["Authentication", "認証"], ["Authorization", "認可"], ["Accounting(ア)", "利用状況・課金の記録"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(6.5, 2.6),
    )


def am2_q2():
    flow_diagram(
        p("r06a_am2_q2.png"), "Adversarial Examples攻撃",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "画像に人には\n知覚できないノイズ", "color": RED, "fontsize": 9},
            {"x": 3.8, "y": 3, "w": 3, "h": 1.2, "text": "AIが誤認識\n(誤分類)", "color": YELLOW, "fontsize": 10},
        ],
        arrows=[(3.2, 3.6, 3.8, 3.6)],
        figsize=(8, 3),
    )


def am2_q3():
    flow_diagram(
        p("r06a_am2_q3.png"), "MITRE ATT&CK:攻撃手法のナレッジベース",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "観測された\nサイバー攻撃事例", "color": BLUE, "fontsize": 9},
            {"x": 3.8, "y": 3, "w": 3.2, "h": 1.2, "text": "戦術・技術・手順を\n体系的に分類", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 3.8, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q4():
    flow_diagram(
        p("r06a_am2_q4.png"), "NTPリフレクション攻撃",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "攻撃者", "color": RED, "fontsize": 11},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "NTPサーバ\n(送信元偽装で問合せ)", "color": YELLOW, "fontsize": 9},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "攻撃対象\n(大きな応答が集中)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.8, 3.6, 6.2, 3.6, "増幅応答")],
        figsize=(9, 3),
    )


def am2_q5():
    table_diagram(
        p("r06a_am2_q5.png"), "PQC:量子コンピュータでも解読困難",
        headers=["用語", "内容"],
        rows=[["PQC(ウ)", "量子コンピュータでも解読困難な暗号方式"], ["ショアのアルゴリズム", "量子コンピュータで素因数分解を高速化"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am2_q6():
    flow_diagram(
        p("r06a_am2_q6.png"), "Smurf攻撃:ICMPエコー要求をブロードキャスト",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "攻撃者\n(送信元=対象を詐称)", "color": RED, "fontsize": 8},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "ブロードキャスト\nアドレス宛に送信", "color": YELLOW, "fontsize": 9},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "攻撃対象\n(応答が殺到)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.8, 3.6, 6.2, 3.6, "大量応答")],
        figsize=(9, 3),
    )


def am2_q7():
    flow_diagram(
        p("r06a_am2_q7.png"), "パスキー認証:生体情報はデバイス内で完結",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "スマートフォン\n(生体認証で鍵解錠)", "color": BLUE, "fontsize": 9},
            {"x": 3.5, "y": 3, "w": 2.8, "h": 1.2, "text": "署名のみ送信\n(生体情報は送信しない)", "color": GREEN, "fontsize": 8},
            {"x": 6.7, "y": 3, "w": 2.6, "h": 1.2, "text": "Webサーバ・\nIdP", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(3, 3.6, 3.5, 3.6), (6.3, 3.6, 6.7, 3.6)],
        figsize=(9, 3),
    )


def am2_q8():
    table_diagram(
        p("r06a_am2_q8.png"), "SSO方式の比較",
        headers=["方式", "特徴"],
        rows=[["リバースプロキシ方式(エ)", "全トラフィックが集中"],
              ["エージェント方式", "クライアントで代行入力"],
              ["代理認証方式", "対象サーバの改修は不要"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q9():
    flow_diagram(
        p("r06a_am2_q9.png"), "量子暗号:使い捨て鍵で原理的に解読不可能",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "量子通信路で\n乱数列を安全に共有", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "使い捨て鍵として\n暗号化(ワンタイムパッド)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q10():
    flow_diagram(
        p("r06a_am2_q10.png"), "DMARC:認証失敗時の処理方針を送信側が指定",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "送信ドメイン管理者\nDNSにDMARCレコード設定", "color": BLUE, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "受信側サーバ\n認証失敗時の扱いを決定", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q11():
    table_diagram(
        p("r06a_am2_q11.png"), "SOAR:脅威インテリジェンス+自動化+効率化",
        headers=["要素", "内容"],
        rows=[["Orchestration", "セキュリティ運用の連携"], ["Automation", "作業の自動化"], ["Response", "インシデント対応の効率化"]],
        figsize=(6.5, 2.6),
    )


def am2_q12():
    table_diagram(
        p("r06a_am2_q12.png"), "WAFのフォールスポジティブ(誤検知)",
        headers=["判定", "実際", "WAFの判断"],
        rows=[["フォールスポジティブ(ア)", "正常(数式の一部)", "攻撃と誤検知"],
              ["フォールスネガティブ", "攻撃", "検知漏れ"]],
        highlight=[(0, 0), (0, 2)],
        figsize=(8, 2.3),
    )


def am2_q13():
    table_diagram(
        p("r06a_am2_q13.png"), "インラインモードのアノマリ型IPS",
        headers=["設置方式", "判定方式", "該当"],
        rows=[["経路外(ミラーポート)", "-", "ア・イ"],
              ["インライン(通信を通過)", "アノマリ(通常からの逸脱)", "エ ✓"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(8, 2.3),
    )


def am2_q14():
    table_diagram(
        p("r06a_am2_q14.png"), "クリックジャッキング対策:X-Frame-Options",
        headers=["ヘッダー/属性", "対策対象"],
        rows=[["X-Frame-Options(エ)", "クリックジャッキング"], ["HttpOnly", "cookie窃取(XSS経由)"],
              ["Strict-Transport-Security", "プロトコルダウングレード"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q15():
    table_diagram(
        p("r06a_am2_q15.png"), "DTLS:UDPペイロードの暗号化",
        headers=["プロトコル", "対象"],
        rows=[["TLS", "TCP上の暗号化"], ["DTLS(エ)", "UDP上の暗号化"], ["IPsec", "IPパケット自体の暗号化"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6.5, 2.6),
    )


def am2_q16():
    flow_diagram(
        p("r06a_am2_q16.png"), "OAuth 2.0:認可サーバがアクセストークン発行",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1, "text": "利用者A", "color": BLUE, "fontsize": 10},
            {"x": 3, "y": 3, "w": 3, "h": 1, "text": "WebサービスC\n(リソース保有+認可サーバ)", "color": GREEN, "fontsize": 8},
            {"x": 6.5, "y": 3, "w": 2.6, "h": 1, "text": "WebサービスD\n(アクセス側)", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.6, 3.5, 3, 3.5, "認可"), (6, 3.5, 6.5, 3.5, "アクセストークン")],
        figsize=(9.5, 3),
    )


def am2_q17():
    flow_diagram(
        p("r06a_am2_q17.png"), "IEEE 802.1X + RADIUS の役割分担",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "PC\nサプリカント", "color": BLUE, "fontsize": 9},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "アクセスポイント\nオーセンティケータ+\nRADIUSクライアント", "color": GREEN, "fontsize": 8},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "RADIUSサーバ\n認証判定", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.8, 3.6, 6.2, 3.6)],
        figsize=(9.5, 3),
    )


def am2_q18():
    table_diagram(
        p("r06a_am2_q18.png"), "IPsec:IPパケットでのカプセル化",
        headers=["プロトコル", "対象層"],
        rows=[["IPsec(ア)", "ネットワーク層(IP over IP)"], ["L2TP・PPTP", "データリンク層(PPPフレーム)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am2_q19():
    table_diagram(
        p("r06a_am2_q19.png"), "ICMPメッセージの種類",
        headers=["状況", "返すメッセージ"],
        rows=[["最適経路への変更要請(イ)", "Redirect"], ["フラグメント再構成タイムアウト", "Time Exceeded"],
              ["TTL=0", "Time Exceeded"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am2_q20():
    flow_diagram(
        p("r06a_am2_q20.png"), "ネットワークタップ:光信号を分岐して取り出す",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "光ファイバの\n通信経路", "color": BLUE, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3, "h": 1.2, "text": "ネットワークタップ\n光学的に分岐", "color": GREEN, "fontsize": 9},
            {"x": 4, "y": 1.2, "w": 3, "h": 1, "text": "セキュリティ装置で監視", "color": YELLOW, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6), (5.5, 3, 5.5, 2.2)],
        figsize=(8.5, 4.2),
    )


def am2_q21():
    table_diagram(
        p("r06a_am2_q21.png"), "外部キー:一つの関係に複数存在可",
        headers=["制約", "正誤"],
        rows=[["外部キーの値は一意でなければならない", "誤り"], ["一つの関係に外部キーが複数存在してよい(エ)", "正しい"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(8, 2.2),
    )


def am2_q22():
    table_diagram(
        p("r06a_am2_q22.png"), "GoFデザインパターンの3分類",
        headers=["分類", "例"],
        rows=[["生成に関するパターン", "Singleton, Factory Method等"], ["構造に関するパターン", "Adapter, Composite等"],
              ["振る舞いに関するパターン", "Observer, Strategy等"]],
        figsize=(7, 2.8),
    )


def am2_q23():
    flow_diagram(
        p("r06a_am2_q23.png"), "テスト駆動開発(TDD):テストを先に書く",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1, "text": "① テストコードを書く", "color": GREEN, "fontsize": 10},
            {"x": 3.3, "y": 3, "w": 2.8, "h": 1, "text": "② 実装コードを書く", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.7, 3.5, 3.3, 3.5)],
        figsize=(7.5, 3),
    )


def am2_q24():
    table_diagram(
        p("r06a_am2_q24.png"), "JIS Q 20000-1:継続的改善の定義",
        headers=["用語", "定義"],
        rows=[["継続的改善(エ)", "パフォーマンス向上のため繰り返し行う活動"],
              ["サービスマネジメント", "計画立案・設計・移行・提供・改善の能力とプロセス"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am2_q25():
    layered_diagram(
        p("r06a_am2_q25.png"), "IT全社的統制とIT業務処理統制",
        ["全社的統制(規程・方針・教育)", "業務処理統制(システムへの認証機能実装)"],
        highlight_idx=1, figsize=(7, 2.6), fontsize=10,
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
    print("Generating r06a AM1 diagrams...")
    for no, func in AM1_FUNCS.items():
        func()
        print(f"  am1_q{no} done")
    print("Generating r06a AM2 diagrams...")
    for no, func in AM2_FUNCS.items():
        func()
        print(f"  am2_q{no} done")
    print("All r06a diagrams generated.")


if __name__ == "__main__":
    main()
