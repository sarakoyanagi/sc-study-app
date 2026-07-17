# -*- coding: utf-8 -*-
"""
令和4年春期 午前I・II 全55問の解説用図解を生成する。
出力: images/diagrams/r04h_am1_qN.png / r04h_am2_qN.png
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
    table_diagram(
        p("r04h_am1_q1.png"), "ハミング符号:誤りビットX1を特定・訂正",
        headers=["ビット", "値"],
        rows=[["X1 X2 X3 P3 X4 P2 P1", "1 1 1 0 0 1 1"],
              ["P1式・P2式・P3式", "全て不一致(=1)"],
              ["共通ビットX1を反転(ア)", "0110011に訂正"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(8, 2.8),
    )


def am1_q2():
    table_diagram(
        p("r04h_am1_q2.png"), "配列によるリストの特徴",
        headers=["特徴", "配列方式"],
        rows=[["最大要素数分の領域を連続確保(ア)", "未使用領域が発生しうる"],
              ["中間要素へのアクセス", "先頭からのポインタ方式より速い"],
              ["挿入時の後続要素シフト", "一定時間では行えない"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.8),
    )


def am1_q3():
    table_diagram(
        p("r04h_am1_q3.png"), "Python:インデントでブロックを表現",
        headers=["言語", "ブロックの表現方法"],
        rows=[["Python(エ)", "等しい文字数のインデント"],
              ["C・Java・PHP", "波括弧{ }"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.2),
    )


def am1_q4():
    table_diagram(
        p("r04h_am1_q4.png"), "実効メモリアクセス時間の計算",
        headers=["項目", "値"],
        rows=[["ヒット率", "95%"], ["キャッシュ時間", "1/30"], ["主記憶時間", "1"],
              ["実効時間", "0.95×1/30+0.05×1≒0.08"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(6.5, 2.8),
    )


def am1_q5():
    line_chart(
        p("r04h_am1_q5.png"), "アムダールの法則:速度向上比はある水準に漸近",
        x=["1", "2", "4", "8", "16", "32"],
        y=[1, 1.6, 2.3, 2.7, 3.0, 3.2],
        xlabel="プロセッサ数", ylabel="速度向上比", figsize=(7.5, 3.5),
    )


def am1_q6():
    flow_diagram(
        p("r04h_am1_q6.png"), "セマフォ:I2Cバスへの排他アクセス制御",
        boxes=[
            {"x": 0.2, "y": 3.3, "w": 2.6, "h": 1, "text": "タスクA\n(センサ1読込み)", "color": BLUE, "fontsize": 9},
            {"x": 3.3, "y": 3.3, "w": 2.6, "h": 1, "text": "セマフォ\n(排他制御)", "color": GREEN, "fontsize": 10},
            {"x": 6.4, "y": 3.3, "w": 2.6, "h": 1, "text": "タスクB\n(センサ2読込み)", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.8, 3.8, 3.3, 3.8), (5.9, 3.8, 6.4, 3.8)],
        figsize=(9.5, 3.2),
    )


def am1_q7():
    table_diagram(
        p("r04h_am1_q7.png"), "アクチュエータ:エネルギー→動きに変換",
        headers=["用語", "役割"],
        rows=[["アクチュエータ(ウ)", "エネルギーを回転・直進などの動きに変換"],
              ["センサ", "物理量を電気信号に変換"],
              ["コントローラ", "目標値と制御量を比較し操作量を出力"],
              ["アンプ", "微小な電気信号を増幅"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 3),
    )


def am1_q8():
    table_diagram(
        p("r04h_am1_q8.png"), "正規形と特徴の対応:c/a/b",
        headers=["正規形", "特徴"],
        rows=[["第1正規形", "c: 繰返し属性が存在しない"],
              ["第2正規形", "a: 主キーの真部分集合に関数従属しない"],
              ["第3正規形", "b: 主キーに推移的に関数従属しない"]],
        highlight=[(0, 1), (1, 1), (2, 1)],
        figsize=(8.5, 3),
    )


def am1_q9():
    flow_diagram(
        p("r04h_am1_q9.png"), "データマイニング:隠れた規則・相関を発見",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "蓄積された\n大量データ", "color": BLUE, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "統計的・数理的分析で\n隠れた規則性を発見(ア)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q10():
    table_diagram(
        p("r04h_am1_q10.png"), "UDPを使用するプロトコル",
        headers=["プロトコル", "トランスポート層"],
        rows=[["NTP(イ)", "UDP"], ["FTP・POP3・TELNET", "TCP"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.2),
    )


def am1_q11():
    flow_diagram(
        p("r04h_am1_q11.png"), "OpenFlow/SDN:データ転送と制御を分離",
        boxes=[
            {"x": 0.2, "y": 3.3, "w": 3, "h": 1, "text": "コントロールプレーン\n(経路制御)", "color": GREEN, "fontsize": 9},
            {"x": 3.5, "y": 3.3, "w": 3, "h": 1, "text": "データプレーン\n(転送機能)", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2, 3.3, 2, 2.3, "論理的に分離・集中制御")],
        figsize=(8, 3.5),
    )


def am1_q12():
    flow_diagram(
        p("r04h_am1_q12.png"), "デジタル署名:署名鍵で作成・公開鍵で検証",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "送信者\n署名鍵で署名作成", "color": BLUE, "fontsize": 9},
            {"x": 3.6, "y": 3, "w": 2.8, "h": 1.2, "text": "受信者\n公開鍵で署名検証(ア)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3, 3.6, 3.6, 3.6)],
        figsize=(8, 3),
    )


def am1_q13():
    table_diagram(
        p("r04h_am1_q13.png"), "クライアント証明書SSO:役割分担",
        headers=["処理", "実施者"],
        rows=[["クライアント証明書検証", "リバースプロキシサーバ"],
              ["利用者IDをWebサーバへ送信(エ)", "リバースプロキシサーバ"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(7.5, 2.3),
    )


def am1_q14():
    flow_diagram(
        p("r04h_am1_q14.png"), "VDIの効果:画面画像のみをPCへ送信",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "DMZのVDIサーバ\nWebサイト処理を実行", "color": BLUE, "fontsize": 8},
            {"x": 3.6, "y": 3, "w": 2.8, "h": 1.2, "text": "デスクトップ画面の\n画像データのみ送信(ウ)", "color": GREEN, "fontsize": 8},
            {"x": 3.6, "y": 1.2, "w": 2.8, "h": 1, "text": "PC(マルウェア非到達)", "color": YELLOW, "fontsize": 9},
        ],
        arrows=[(3, 3.6, 3.6, 3.6), (5, 3, 5, 2.2)],
        figsize=(8.5, 4.2),
    )


def am1_q15():
    flow_diagram(
        p("r04h_am1_q15.png"), "ファジング:異常データ入力で脆弱性発見",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "問題を起こしそうな\n多様なデータを入力(ウ)", "color": RED, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3, "h": 1.2, "text": "挙動を監視し\n脆弱性を発見", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q16():
    table_diagram(
        p("r04h_am1_q16.png"), "判定条件網羅を満たす最小テストケース",
        headers=["ケース", "判定1(A>0かつB=0)", "判定2(A>0かつC=1)"],
        rows=[["A=1,B=0(イ①)", "Yes", "Yes(初期C=1)"],
              ["A=1,B=1(イ②)", "No", "No(C=2)"]],
        highlight=[(0, 0), (1, 0)],
        figsize=(9, 2.5),
    )


def am1_q17():
    flow_diagram(
        p("r04h_am1_q17.png"), "完全化保守:リバースエンジニアリングで仕様書を再作成",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "仕様書と現状コードの\n不整合(問題は未発生)", "color": YELLOW, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "完全化保守(ア)\n将来の保守性を向上", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q18():
    table_diagram(
        p("r04h_am1_q18.png"), "EVM:完成時総コスト見積り(EAC)の計算",
        headers=["項目", "金額(万円)"],
        rows=[["BAC", "100"], ["PV", "50"], ["EV", "40"], ["AC", "60"],
              ["CPI=EV/AC≒0.667", "-"], ["EAC=BAC/CPI(エ)", "150"]],
        highlight=[(5, 0), (5, 1)],
        figsize=(6.5, 3.6),
    )


def am1_q19():
    flow_diagram(
        p("r04h_am1_q19.png"), "クリティカルパス:最短完了日数100日",
        boxes=[
            {"x": 0.2, "y": 3.5, "w": 2, "h": 1, "text": "要件定義\n30日", "color": BLUE, "fontsize": 9},
            {"x": 2.5, "y": 3.5, "w": 2, "h": 1, "text": "設計\n20日", "color": BLUE, "fontsize": 9},
            {"x": 4.8, "y": 3.5, "w": 2, "h": 1, "text": "製造\n25日", "color": BLUE, "fontsize": 9},
            {"x": 7.1, "y": 3.5, "w": 2, "h": 1, "text": "テスト\n15日", "color": BLUE, "fontsize": 9},
            {"x": 9.4, "y": 3.5, "w": 2.2, "h": 1, "text": "利用者教育\n10日(ウ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.2, 4, 2.5, 4), (4.5, 4, 4.8, 4), (6.8, 4, 7.1, 4), (9.1, 4, 9.4, 4)],
        figsize=(12, 3),
    )


def am1_q20():
    table_diagram(
        p("r04h_am1_q20.png"), "ITIL:保守性を表すKPI",
        headers=["指標", "分類"],
        rows=[["平均サービス回復時間MTTR(エ)", "保守性"],
              ["平均故障間隔MTBF", "信頼性"],
              ["平均サービスインシデント間隔MTBSI", "信頼性"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.6),
    )


def am1_q21():
    table_diagram(
        p("r04h_am1_q21.png"), "データ管理者(DA)の役割",
        headers=["役割", "担当"],
        rows=[["論理データベース設計・データ項目標準化(イ)", "DA"],
              ["ディスク増設・障害復旧・性能チューニング", "DBA"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am1_q22():
    table_diagram(
        p("r04h_am1_q22.png"), "アジャイル開発の監査証拠",
        headers=["記述", "適否"],
        rows=[["体裁が整ったものだけが証拠(ア)", "不適切:整っていない記録も証拠になりうる"],
              ["第三者保証報告書で現地調査省略", "適切"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.3),
    )


def am1_q23():
    flow_diagram(
        p("r04h_am1_q23.png"), "BPO:非コア業務を外部専門企業へ委託",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "自社の\n非コアビジネス業務", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "外部の専門企業へ\n委託(イ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q24():
    table_diagram(
        p("r04h_am1_q24.png"), "PBP(回収期間法):投資回収年数を求める指標",
        headers=["指標", "内容"],
        rows=[["PBP(ウ)", "投資額を何年で回収できるか"],
              ["IRR・NPV", "割引率を考慮した収益性指標"],
              ["ROI", "投資収益率"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.8),
    )


def am1_q25():
    table_diagram(
        p("r04h_am1_q25.png"), "UML図:業務フローの表現に適した図",
        headers=["UML図", "表現内容"],
        rows=[["アクティビティ図(ア)", "分岐・並行処理・同期"], ["ユースケース図", "利用者とシステムの相互作用"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.2),
    )


def am1_q26():
    quadrant_diagram(
        p("r04h_am1_q26.png"), "PPM:金のなる木は投資資金源",
        xlabel="市場成長率:低←→高", ylabel="占有率:低←→高",
        quadrant_labels=["問題児\n(成長率高・占有率低)", "花形\n(成長率高・占有率高)",
                          "負け犬\n(成長率低・占有率低)", "金のなる木(ウ)\n(成長率低・占有率高)"],
        highlight_idx=3, figsize=(6.5, 6),
    )


def am1_q27():
    table_diagram(
        p("r04h_am1_q27.png"), "ファウンドリ企業のビジネスモデル",
        headers=["企業形態", "特徴"],
        rows=[["ファウンドリ(エ)", "複数企業から生産のみ請負い、低コスト量産"],
              ["ファブレス", "生産をアウトソースし設計・マーケティングに注力"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am1_q28():
    table_diagram(
        p("r04h_am1_q28.png"), "XBRL:財務情報の電子的記述言語",
        headers=["用語", "取扱い対象"],
        rows=[["XBRL(ウ)", "企業の財務情報(有価証券報告書等)"]],
        figsize=(6.5, 1.8),
    )


def am1_q29():
    table_diagram(
        p("r04h_am1_q29.png"), "PM理論:目標達成能力(P)と集団維持能力(M)",
        headers=["理論", "焦点"],
        rows=[["PM理論(イ)", "目標達成能力(P)と集団維持能力(M)の2次元"],
              ["特性論", "リーダー個人の資質"],
              ["SL理論", "部下の成熟度という状況要因"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.8),
    )


def am1_q30():
    flow_diagram(
        p("r04h_am1_q30.png"), "著作権の原始的帰属:受託者B社に帰属",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "A社\n(委託・特段の取決めなし)", "color": BLUE, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "B社\n(著作権が原始的に帰属)(エ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6, "プログラム作成委託")],
        figsize=(8.5, 3),
    )


# ===================== 午前II =====================

def am2_q1():
    flow_diagram(
        p("r04h_am2_q1.png"), "OSコマンドインジェクション",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3.2, "h": 1.2, "text": "user=;cat%20/etc/passwd\n(;で区切りコマンド注入)", "color": RED, "fontsize": 8},
            {"x": 4.2, "y": 3, "w": 3, "h": 1.2, "text": "OSコマンドが\n不正に実行される(イ)", "color": YELLOW, "fontsize": 9},
        ],
        arrows=[(3.4, 3.6, 4.2, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q2():
    table_diagram(
        p("r04h_am2_q2.png"), "SAML:属性・認可情報を異なるドメインへ伝達",
        headers=["用語", "内容"],
        rows=[["SAML(エ)", "認証・属性・認可情報を異なるドメインに伝達するWebサービス仕様"]],
        figsize=(7.5, 1.8),
    )


def am2_q3():
    flow_diagram(
        p("r04h_am2_q3.png"), "サイドチャネル攻撃:消費電力から秘密情報を推定",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "暗号化装置の\n消費電力を測定", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "内部の秘密鍵を\n推定(イ)", "color": YELLOW, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q4():
    table_diagram(
        p("r04h_am2_q4.png"), "パスワードの理論的総数",
        headers=["記号", "意味"],
        rows=[["M", "使用可能な文字種数"], ["n", "パスワードの文字数"], ["理論的総数(ア)", "M^n"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(6.5, 2.6),
    )


def am2_q5():
    stages_diagram(
        p("r04h_am2_q5.png"), "サイバーキルチェーン:偵察の段階",
        ["偵察", "武器化", "デリバリー", "エクスプロイト", "インストール", "C2", "目的の実行"],
        highlight_idx=0, figsize=(11, 2.2),
    )


def am2_q6():
    flow_diagram(
        p("r04h_am2_q6.png"), "量子暗号:使い捨て鍵で原理的に解読不可能",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "量子通信路で\n乱数列を安全に共有", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "使い捨て鍵として\n利用(エ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q7():
    table_diagram(
        p("r04h_am2_q7.png"), "SECURITY ACTION:中小企業の自己宣言制度",
        headers=["制度", "内容"],
        rows=[["SECURITY ACTION(エ)", "情報セキュリティ対策への取組みを自己宣言"],
              ["ISMS適合性評価制度", "第三者認証制度"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am2_q8():
    flow_diagram(
        p("r04h_am2_q8.png"), "NOTICE:脆弱なIoT機器の調査と注意喚起",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "国内IoT機器に\n推測容易なパスワードで調査", "color": RED, "fontsize": 7},
            {"x": 3.6, "y": 3, "w": 2.8, "h": 1.2, "text": "ISP経由で\n利用者に注意喚起(イ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3, 3.6, 3.6, 3.6)],
        figsize=(8, 3),
    )


def am2_q9():
    table_diagram(
        p("r04h_am2_q9.png"), "サイバーセキュリティ経営ガイドライン(Ver2.0)",
        headers=["内容", "適否"],
        rows=[["経営者が認識すべき原則とリーダーシップ項目(イ)", "適切"],
              ["コストとして捉えることを重視", "不適切"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.3),
    )


def am2_q10():
    table_diagram(
        p("r04h_am2_q10.png"), "CRYPTRECの主な活動",
        headers=["活動主体", "内容"],
        rows=[["CRYPTREC(ア)", "暗号技術の技術的検討・国際競争力/安全性向上の検討"],
              ["NISC", "情報セキュリティ政策の基本戦略立案"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.3),
    )


def am2_q11():
    flow_diagram(
        p("r04h_am2_q11.png"), "MITB攻撃対策:トランザクション署名",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1.2, "text": "ブラウザ内マルウェアが\n送金情報を改ざん", "color": RED, "fontsize": 8},
            {"x": 3.6, "y": 3, "w": 3, "h": 1.2, "text": "トランザクション署名で\n差異を検証(イ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3, 3.6, 3.6, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q12():
    layered_diagram(
        p("r04h_am2_q12.png"), "PaaS:客がアプリ層、事業者がDBMS/OS/HW層",
        ["クラウドサービスカスタマ:アプリのアクセス制御・セキュアプログラミング(1,2)",
         "クラウドサービスプロバイダ:DBMS・OS・HW(3,4,5)"],
        highlight_idx=0, figsize=(8.5, 2.8), fontsize=9,
    )


def am2_q13():
    flow_diagram(
        p("r04h_am2_q13.png"), "DNSSEC:応答の真正性・非改ざんを検証",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "権威DNSサーバ\n秘密鍵で署名", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "キャッシュサーバ\n公開鍵で検証(ア)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q14():
    flow_diagram(
        p("r04h_am2_q14.png"), "HSTS:以降HTTPS接続を強制",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "Webサイトへ\n最初にアクセス", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "以降指定期間は\n常にHTTPSで接続(エ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q15():
    table_diagram(
        p("r04h_am2_q15.png"), "TLS証明書:ICカード格納可・PC限定不要",
        headers=["記述", "適否"],
        rows=[["個人証明書はICカード格納可、PC限定不要(ウ)", "適切"],
              ["IPアドレスの組込みが必須", "不適切"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.3),
    )


def am2_q16():
    table_diagram(
        p("r04h_am2_q16.png"), "IMAPS:本文を含め暗号化",
        headers=["プロトコル", "本文の暗号化"],
        rows=[["IMAPS(イ)", "暗号化される"], ["POP3", "平文"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6, 2.2),
    )


def am2_q17():
    flow_diagram(
        p("r04h_am2_q17.png"), "IEEE 802.1X + RADIUS の役割分担",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "PC\nサプリカント", "color": BLUE, "fontsize": 9},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "アクセスポイント\nオーセンティケータ+\nRADIUSクライアント(イ)", "color": GREEN, "fontsize": 8},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "RADIUSサーバ\n認証判定", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.8, 3.6, 6.2, 3.6)],
        figsize=(9.5, 3),
    )


def am2_q18():
    table_diagram(
        p("r04h_am2_q18.png"), "IEEE 802.11のアクセス制御方式",
        headers=["方式", "採用ネットワーク"],
        rows=[["CSMA/CA(ア)", "無線LAN(802.11a/b/g/n)"], ["CSMA/CD", "有線LAN(イーサネット)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.2),
    )


def am2_q19():
    table_diagram(
        p("r04h_am2_q19.png"), "SNTP:PCの時刻合わせプロトコル",
        headers=["プロトコル", "用途"],
        rows=[["SNTP(ウ)", "時刻同期"], ["NNTP", "ネットニュース配信"], ["TFTP", "簡易ファイル転送"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.6),
    )


def am2_q20():
    flow_diagram(
        p("r04h_am2_q20.png"), "スパニングツリープロトコル:ループ防止",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "複数経路をもつ\nL2スイッチ網", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "冗長経路をブロッキング\nしループ防止(エ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q21():
    flow_diagram(
        p("r04h_am2_q21.png"), "データリネージ:データの生成源・変換履歴",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "データの発生源", "color": BLUE, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "変換・加工を経て\n現在の形に(ウ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q22():
    table_diagram(
        p("r04h_am2_q22.png"), "フールプルーフ:誤入力を防ぎ正しい入力へ誘導",
        headers=["設計", "対応対象"],
        rows=[["フールプルーフ(ア)", "誤操作・無効データの入力"],
              ["フェールセーフ", "故障時に安全側へ"],
              ["フォールトトレランス", "故障時も正常動作継続"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.8),
    )


def am2_q23():
    flow_diagram(
        p("r04h_am2_q23.png"), "テーラリング:プロセスを目的に合わせて修整",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "標準ライフサイクル\nプロセス", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "テーラリング(イ)\n目的に応じ修正・新定義", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q24():
    table_diagram(
        p("r04h_am2_q24.png"), "サービス可用性の計算",
        headers=["項目", "値"],
        rows=[["総時間(91日×24h)", "2,184時間"], ["計画停止(バージョンアップ)", "84時間(除外)"],
              ["対象時間", "2,100時間"], ["障害停止", "10時間"],
              ["可用性(ウ)", "(2100-10)/2100≒99.52%"]],
        highlight=[(4, 0), (4, 1)],
        figsize=(7.5, 3.2),
    )


def am2_q25():
    layered_diagram(
        p("r04h_am2_q25.png"), "IT全社的統制とIT業務処理統制",
        ["全社的統制(規程・方針・教育)", "業務処理統制(システムへの認証機能実装)(ウ)"],
        highlight_idx=1, figsize=(7.5, 2.6), fontsize=9,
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
    print("Generating r04h AM1 diagrams...")
    for no, func in AM1_FUNCS.items():
        func()
        print(f"  am1_q{no} done")
    print("Generating r04h AM2 diagrams...")
    for no, func in AM2_FUNCS.items():
        func()
        print(f"  am2_q{no} done")
    print("All r04h diagrams generated.")


if __name__ == "__main__":
    main()
