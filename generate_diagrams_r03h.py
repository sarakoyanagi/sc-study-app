# -*- coding: utf-8 -*-
"""
令和3年度春期 午前I・II 全55問の解説用図解を生成する。
出力: images/diagrams/r03h_am1_qN.png / r03h_am2_qN.png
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
        p("r03h_am1_q1.png"), "排他的論理和の相補演算:等価演算(XNOR)",
        headers=["演算", "一致時", "不一致時"],
        rows=[["排他的論理和(XOR)", "0", "1"], ["等価演算(XNOR、ア)", "1", "0"]],
        highlight=[(1, 0), (1, 1), (1, 2)],
        figsize=(7, 2.3),
    )


def am1_q2():
    table_diagram(
        p("r03h_am1_q2.png"), "スタック出力順列:カタラン数C3=5通り",
        headers=["項目", "値"],
        rows=[["入力順序", "A, B, C"], ["出力可能な順列数(ウ)", "5通り(カタラン数)"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(6.5, 2.2),
    )


def am1_q3():
    flow_diagram(
        p("r03h_am1_q3.png"), "分割統治法:小問題に分割し結果を結合",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.6, "h": 1.2, "text": "元の問題を\n小さな問題に分割", "color": BLUE, "fontsize": 9},
            {"x": 3.3, "y": 3, "w": 2.6, "h": 1.2, "text": "各小問題を\n独立に解く", "color": YELLOW, "fontsize": 9},
            {"x": 6.4, "y": 3, "w": 2.6, "h": 1.2, "text": "結果をつなぎ\n最終解を得る(ウ)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.8, 3.6, 3.3, 3.6), (5.9, 3.6, 6.4, 3.6)],
        figsize=(9.5, 3),
    )


def am1_q4():
    table_diagram(
        p("r03h_am1_q4.png"), "ライトスルー方式とライトバック方式",
        headers=["方式", "特徴"],
        rows=[["ライトスルー(イ)", "キャッシュと主記憶に同時書込み、主記憶は常に最新"],
              ["ライトバック", "キャッシュのみ書込み、追出し時に主記憶へ反映"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.6),
    )


def am1_q5():
    line_chart(
        p("r03h_am1_q5.png"), "2直列×2並列の稼働率f(x)=2x^2-x^4:S字型で1回交差",
        x=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
        y=[0, 0.078, 0.29, 0.61, 0.90, 1.0],
        xlabel="x", ylabel="f(x)", figsize=(7.5, 3.5),
    )


def am1_q6():
    table_diagram(
        p("r03h_am1_q6.png"), "ページング方式:発生回数の順序",
        headers=["事象", "回数の関係"],
        rows=[["ページフォールト=ページイン(エ)", "毎回同時に発生"], ["ページアウト", "主記憶に空きがない時のみ発生(≦)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am1_q7():
    table_diagram(
        p("r03h_am1_q7.png"), "RFID:微小無線チップで人・物を識別",
        headers=["技術", "用途"],
        rows=[["RFID(エ)", "微小な無線チップによる識別・管理"],
              ["バーコード", "光学的に印刷コードを読取り"], ["赤外線通信", "近距離データ通信"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7.5, 2.8),
    )


def am1_q8():
    table_diagram(
        p("r03h_am1_q8.png"), "SVG:XML形式のベクター画像フォーマット",
        headers=["フォーマット", "種類"],
        rows=[["SVG(ウ)", "XMLベースのベクター画像"], ["PNG・TIFF", "ラスター(ビットマップ)画像"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(7, 2.3),
    )


def am1_q9():
    flow_diagram(
        p("r03h_am1_q9.png"), "データレイク:生の形式でデータを格納",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "多様なデータ\n(構造化/非構造化)", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "発生したままの形で\n格納(エ)、後で加工", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q10():
    table_diagram(
        p("r03h_am1_q10.png"), "ホストアドレス計算:a & ~m",
        headers=["演算", "意味"],
        rows=[["~m", "ホスト部が1、ネットワーク部が0"], ["a & ~m(ウ)", "ホスト部のビットだけを抽出"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(7.5, 2.3),
    )


def am1_q11():
    flow_diagram(
        p("r03h_am1_q11.png"), "SDN:制御機能とデータ転送機能を分離し集中制御",
        boxes=[
            {"x": 0.2, "y": 3.3, "w": 3, "h": 1, "text": "コントローラ\n(ネットワーク制御機能)", "color": GREEN, "fontsize": 9},
            {"x": 3.5, "y": 3.3, "w": 3, "h": 1, "text": "ネットワーク機器\n(データ転送機能)", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2, 3.3, 2, 2.3, "論理的に分離・集中制御(エ)")],
        figsize=(8.5, 3.5),
    )


def am1_q12():
    table_diagram(
        p("r03h_am1_q12.png"), "原像計算困難性(一方向性)",
        headers=["性質", "内容"],
        rows=[["原像計算困難性(ア)", "ハッシュ値から元のメッセージを見つけるのが困難"],
              ["衝突発見困難性", "同じハッシュ値になる2つのメッセージを見つけるのが困難"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.6),
    )


def am1_q13():
    table_diagram(
        p("r03h_am1_q13.png"), "サイバーセキュリティ経営ガイドライン(Ver2.0)",
        headers=["内容", "対象"],
        rows=[["3原則+重要10項目(ア)", "経営者・担当幹部(CISO等)"]],
        figsize=(7, 1.8),
    )


def am1_q14():
    flow_diagram(
        p("r03h_am1_q14.png"), "JPCERT/CC:独立組織としてインシデント対応支援",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "国内インシデントの\n報告受付", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "対応支援・分析・\n再発防止の助言(ウ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q15():
    table_diagram(
        p("r03h_am1_q15.png"), "ログアウト時のセッション乗っ取り対策",
        headers=["対策", "効果"],
        rows=[["サーバでセッションIDを無効化(イ)", "セッションの再利用を防止"],
              ["ブラウザのキャッシュクリア", "サーバ側では有効なまま"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.6),
    )


def am1_q16():
    table_diagram(
        p("r03h_am1_q16.png"), "命令網羅の最小テストケース数",
        headers=["判定", "分岐数"],
        rows=[["判定1", "3方向"], ["判定2", "2方向"], ["判定3", "3方向"],
              ["最小テストケース数(ア)", "3(最大分岐数に合わせて設計)"]],
        highlight=[(3, 0), (3, 1)],
        figsize=(7, 3),
    )


def am1_q17():
    table_diagram(
        p("r03h_am1_q17.png"), "スクラムのプロダクトオーナーの役割",
        headers=["役割", "担当"],
        rows=[["プロダクトバックログの優先順位決定(ア)", "プロダクトオーナー"],
              ["スクラムの円滑な進行支援", "スクラムマスター"],
              ["プロダクトインクリメントの完成", "開発チーム"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.8),
    )


def am1_q18():
    table_diagram(
        p("r03h_am1_q18.png"), "JIS Q 21500:計画のプロセス群",
        headers=["プロセス", "プロセス群"],
        rows=[["スコープの定義(ア)", "計画"], ["品質保証の遂行", "実行"],
              ["プロジェクト憲章の作成", "立ち上げ"], ["プロジェクトチームの編成", "立ち上げ"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.8),
    )


def am1_q19():
    flow_diagram(
        p("r03h_am1_q19.png"), "作業Eの分割によるスケジュール短縮:1日短縮",
        boxes=[
            {"x": 0.2, "y": 3.3, "w": 3, "h": 1, "text": "当初:A-B-E-H-I\n=5+8+9+4+2=28日", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3.3, "w": 3.2, "h": 1, "text": "変更後:Eを分割し\n再構成=27日(ア)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(3.2, 3.8, 4, 3.8, "1日短縮")],
        figsize=(8.5, 3.2),
    )


def am1_q20():
    table_diagram(
        p("r03h_am1_q20.png"), "顔合わせ会の総所要時間",
        headers=["項目", "値"],
        rows=[["組合せ数", "16C2=120通り"], ["1回の所要時間", "0.5時間"],
              ["総所要時間(エ)", "120×0.5=60時間"]],
        highlight=[(2, 0), (2, 1)],
        figsize=(6.5, 2.6),
    )


def am1_q21():
    table_diagram(
        p("r03h_am1_q21.png"), "マスタファイル監査項目:可用性",
        headers=["監査項目", "分類"],
        rows=[["サーバの二重化・耐障害性(ア)", "可用性"], ["特権アカウント限定", "機密性"],
              ["入力チェック機能", "完全性"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.8),
    )


def am1_q22():
    flow_diagram(
        p("r03h_am1_q22.png"), "改善提案のフォローアップ:改善状況をモニタリング",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "監査対象部門の\n改善実施", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "監査人が改善状況を\nモニタリング(ウ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q23():
    table_diagram(
        p("r03h_am1_q23.png"), "エンタープライズアーキテクチャの四分類",
        headers=["分類", "内容"],
        rows=[["ビジネスアーキテクチャ", "業務機能・組織"], ["データアーキテクチャ(ウ)", "データの構造・関連"],
              ["アプリケーションアーキテクチャ", "情報システム機能"], ["テクノロジアーキテクチャ", "技術基盤"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(8, 3.2),
    )


def am1_q24():
    table_diagram(
        p("r03h_am1_q24.png"), "RFI:情報提供依頼書",
        headers=["文書", "目的"],
        rows=[["RFI(ア)", "システム化目的・業務内容を示し情報提供を依頼"],
              ["RFP", "提案書の提出を依頼"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am1_q25():
    flow_diagram(
        p("r03h_am1_q25.png"), "レベニューシェア契約:収益を配分率で分配",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "システムから\n得られる収益", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "配分率に基づき\n委託側・受託側で分配(ウ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q26():
    quadrant_diagram(
        p("r03h_am1_q26.png"), "PPMマトリックス:市場成長率×市場占有率",
        xlabel="市場占有率:低←→高", ylabel="市場成長率:低←→高",
        quadrant_labels=["問題児", "花形", "負け犬", "金のなる木"],
        highlight_idx=None, figsize=(6.5, 6),
    )


def am1_q27():
    flow_diagram(
        p("r03h_am1_q27.png"), "Society 5.0:サイバー空間とフィジカル空間の融合",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "IoT等ICTの\n最大限の活用", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "超スマート社会の実現\nSociety 5.0(イ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q28():
    flow_diagram(
        p("r03h_am1_q28.png"), "アグリゲーションサービス:一括アクセスでワンストップ提供",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "分散した複数の\n事業者・個人・機能", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "比較・統一制御・\n最適組合せ提供(ウ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am1_q29():
    table_diagram(
        p("r03h_am1_q29.png"), "バランススコアカードの4つの視点",
        headers=["視点", "内容"],
        rows=[["財務", "収益性・成長性"], ["顧客(イ)", "顧客満足度・シェア"],
              ["内部ビジネスプロセス", "業務プロセスの効率"], ["学習と成長", "人材・組織の成長力"]],
        highlight=[(1, 0), (1, 1)],
        figsize=(8, 3.2),
    )


def am1_q30():
    table_diagram(
        p("r03h_am1_q30.png"), "電子署名法:押印と同様の効力",
        headers=["記述", "適否"],
        rows=[["押印と同様の効力が認められる(イ)", "適切"],
              ["認証業務は政府機関に限定", "不適切(民間も可)"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


# ===================== 午前II =====================

def am2_q1():
    table_diagram(
        p("r03h_am2_q1.png"), "リフレクタ攻撃に悪用されるサービス",
        headers=["サービス", "悪用理由"],
        rows=[["DNS, Memcached, NTP(イ)", "小さい問合せで大きな応答を返す"],
              ["DKIM, DNSSEC, SPF", "認証・検証の仕組み"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.6),
    )


def am2_q2():
    flow_diagram(
        p("r03h_am2_q2.png"), "OCSP:証明書の失効情報をリアルタイム確認",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "OCSPクライアント\n証明書の状態を照会", "color": BLUE, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "OCSPレスポンダ\n失効情報を応答(ウ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q3():
    table_diagram(
        p("r03h_am2_q3.png"), "ハッシュ関数:衝突発見困難性",
        headers=["性質", "内容"],
        rows=[["衝突発見困難性(エ)", "一致する2メッセージの発見が困難"],
              ["原像計算困難性", "ハッシュ値から元メッセージの発見が困難"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.6),
    )


def am2_q4():
    flow_diagram(
        p("r03h_am2_q4.png"), "Smurf攻撃:ブロードキャストで応答を集中させる",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "攻撃者\n(送信元=対象を詐称)", "color": RED, "fontsize": 8},
            {"x": 3, "y": 3, "w": 2.8, "h": 1.2, "text": "ブロードキャスト\nアドレス宛ICMP要求", "color": YELLOW, "fontsize": 9},
            {"x": 6.2, "y": 3, "w": 2.8, "h": 1.2, "text": "攻撃対象\n(応答が殺到)(ア)", "color": GREEN, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3, 3.6), (5.8, 3.6, 6.2, 3.6, "大量応答")],
        figsize=(9, 3),
    )


def am2_q5():
    table_diagram(
        p("r03h_am2_q5.png"), "サイドチャネル攻撃:消費電力から秘密情報を推定",
        headers=["用語", "内容"],
        rows=[["サイドチャネル攻撃(ア)", "消費電力等の測定・統計処理で秘密鍵を推定"]],
        figsize=(7.5, 1.8),
    )


def am2_q6():
    table_diagram(
        p("r03h_am2_q6.png"), "ステートフルパケットインスペクション",
        headers=["方式", "特徴"],
        rows=[["ステートフルパケットインスペクション(エ)", "通信セッションの状態に照らして通過を判断"]],
        figsize=(9, 1.8),
    )


def am2_q7():
    table_diagram(
        p("r03h_am2_q7.png"), "AESの鍵長:NIST規定",
        headers=["方式", "鍵長"],
        rows=[["AES(ア)", "128/192/256ビットから選択"]],
        figsize=(6, 1.8),
    )


def am2_q8():
    table_diagram(
        p("r03h_am2_q8.png"), "CVE識別子:製品の脆弱性を識別",
        headers=["識別子", "対象"],
        rows=[["CVE(ウ)", "製品に含まれる個々の脆弱性"], ["CCE", "セキュリティ設定項目"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(6.5, 2.2),
    )


def am2_q9():
    flow_diagram(
        p("r03h_am2_q9.png"), "J-CSIP:標的型攻撃情報を組織間で共有",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "参加組織A・B・C", "color": BLUE, "fontsize": 10},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "標的型攻撃情報を共有\n高度な対策へ(エ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q10():
    table_diagram(
        p("r03h_am2_q10.png"), "DNS CAAレコード:不正な証明書発行を防止",
        headers=["用語", "効果"],
        rows=[["CAAレコード(エ)", "指定外の認証局による証明書発行を防止"]],
        figsize=(7.5, 1.8),
    )


def am2_q11():
    flow_diagram(
        p("r03h_am2_q11.png"), "CASB:シャドーITのクラウド利用を可視化",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "組織内の利用者の\nクラウド利用状況", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "CASBで可視化し\n無許可利用を特定(エ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q12():
    table_diagram(
        p("r03h_am2_q12.png"), "Webアプリの攻撃と対策の組合せ",
        headers=["攻撃", "適切な対策"],
        rows=[["SQLインジェクション(ア)", "静的プレースホルダ使用"],
              ["XSS", "外部スタイルシート取込み禁止"],
              ["CSRF", "GET使用は逆効果"],
              ["セッションハイジャック", "固定セッションIDは危険"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 3.2),
    )


def am2_q13():
    table_diagram(
        p("r03h_am2_q13.png"), "マルウェア検知手法:ビヘイビア法",
        headers=["手法", "内容"],
        rows=[["ビヘイビア法(エ)", "読込み・書込み・通信などの挙動を監視"],
              ["パターンマッチング法", "既知の特徴コードと比較"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8, 2.3),
    )


def am2_q14():
    flow_diagram(
        p("r03h_am2_q14.png"), "OP25B:管理下ネットワークからのスパム送信制限",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "ISP管理下ネットワーク\n(ボット感染PC)", "color": RED, "fontsize": 8},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "25番ポート直接送信を制限\nスパム拡散防止(イ)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q15():
    flow_diagram(
        p("r03h_am2_q15.png"), "HSTS:以降HTTPS接続を強制",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "WebサイトへHTTPで\n最初にアクセス", "color": BLUE, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "以降指定期間は\n常にHTTPSで接続(ア)", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q16():
    table_diagram(
        p("r03h_am2_q16.png"), "VDIでマルウェア侵入・流出を防止する条件",
        headers=["構成", "効果"],
        rows=[["画面転送プロトコルのみ利用(イ)", "ファイル・データが直接PCに届かない"],
              ["ファイル転送も許可", "持ち出し・持ち込み経路が残る"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(8.5, 2.6),
    )


def am2_q17():
    table_diagram(
        p("r03h_am2_q17.png"), "Enhanced Open:認証なしで無線通信を暗号化",
        headers=["技術", "内容"],
        rows=[["Enhanced Open(ア)", "OWEによりパスフレーズなしで暗号化(RFC 8110)"]],
        figsize=(8, 1.8),
    )


def am2_q18():
    table_diagram(
        p("r03h_am2_q18.png"), "NFV:汎用サーバ上でネットワーク機能を実現",
        headers=["用語", "内容"],
        rows=[["NFV(ウ)", "ルータ等の機能を仮想マシン上のソフトウェアで実現"]],
        figsize=(8, 1.8),
    )


def am2_q19():
    flow_diagram(
        p("r03h_am2_q19.png"), "リンクアグリゲーション:複数ポートを論理的に束ねる",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.4, "h": 1.2, "text": "スイッチA\nポート1,2,3", "color": BLUE, "fontsize": 9},
            {"x": 3.5, "y": 3, "w": 2.8, "h": 1.2, "text": "論理的に1ポート化\n(エ)", "color": GREEN, "fontsize": 9},
            {"x": 6.9, "y": 3, "w": 2.4, "h": 1.2, "text": "スイッチB\nポート1,2,3", "color": BLUE, "fontsize": 9},
        ],
        arrows=[(2.6, 3.6, 3.5, 3.6), (6.3, 3.6, 6.9, 3.6)],
        figsize=(9.5, 3),
    )


def am2_q20():
    table_diagram(
        p("r03h_am2_q20.png"), "IPv4アドレス127.0.0.1:ループバックアドレス",
        headers=["用途", "説明"],
        rows=[["ループバック(ウ)", "同一コンピュータ内のプログラム間通信"]],
        figsize=(7.5, 1.8),
    )


def am2_q21():
    flow_diagram(
        p("r03h_am2_q21.png"), "バッチ処理のデッドロック回避:ロック順序統一",
        boxes=[
            {"x": 0.2, "y": 3, "w": 3, "h": 1.2, "text": "複数バッチ処理が\n並行実行", "color": RED, "fontsize": 9},
            {"x": 4, "y": 3, "w": 3.2, "h": 1.2, "text": "ロック取得順序を統一\n(エ)循環待ちを防止", "color": GREEN, "fontsize": 8},
        ],
        arrows=[(3.2, 3.6, 4, 3.6)],
        figsize=(8.5, 3),
    )


def am2_q22():
    table_diagram(
        p("r03h_am2_q22.png"), "JIS X 25010:機能適合性の定義",
        headers=["品質特性", "定義"],
        rows=[["機能適合性(ア)", "明示的・暗黙のニーズを満足させる機能の提供度合い"]],
        figsize=(8.5, 1.8),
    )


def am2_q23():
    flow_diagram(
        p("r03h_am2_q23.png"), "テスト駆動開発(TDD):テストを先に書く",
        boxes=[
            {"x": 0.2, "y": 3, "w": 2.8, "h": 1, "text": "①テストコードを書く", "color": GREEN, "fontsize": 10},
            {"x": 3.3, "y": 3, "w": 2.8, "h": 1, "text": "②実装コードを書く(エ)", "color": BLUE, "fontsize": 10},
        ],
        arrows=[(2.7, 3.5, 3.3, 3.5)],
        figsize=(7.5, 3),
    )


def am2_q24():
    stages_diagram(
        p("r03h_am2_q24.png"), "ロールフォワード:バックアップ後の更新を反映",
        ["フルバックアップ復元", "ログから更新後コピーを反映", "障害直前の状態に回復"],
        highlight_idx=1, figsize=(10, 2.2),
    )


def am2_q25():
    table_diagram(
        p("r03h_am2_q25.png"), "JIS Q 27001監査:指摘すべき事項",
        headers=["状況", "監査上の評価"],
        rows=[["セキュリティ試験を開発終了後に実施(ア)", "指摘事項に該当(早期組込みが必要)"],
              ["セキュリティ確保に配慮した開発環境", "適切"]],
        highlight=[(0, 0), (0, 1)],
        figsize=(9, 2.6),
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
    print("Generating r03h AM1 diagrams...")
    for no, func in AM1_FUNCS.items():
        func()
        print(f"  am1_q{no} done")
    print("Generating r03h AM2 diagrams...")
    for no, func in AM2_FUNCS.items():
        func()
        print(f"  am2_q{no} done")
    print("All r03h diagrams generated.")


if __name__ == "__main__":
    main()
