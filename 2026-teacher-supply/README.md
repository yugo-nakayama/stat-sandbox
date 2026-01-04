# 2026-teacher-supply

教員の「補充（欠員対応）」と「採用」、そして採用倍率の関係を、公開統計とシンプルな数理モデルで整理・推定し、再現可能な形で残すプロジェクトです。[conversation_history:1]  
本プロジェクトでは、指数減衰・ロジスティック・線形回帰の3モデルを試し、適合度（R²や誤差）も確認します。[conversation_history:1]

---

## 問い

- 教員の採用数が増えても、受験者数が減れば倍率はどう変わるか？
- 過去推移（例：1979〜2025）から見て、今後20年（2026〜2045）はどの程度の倍率になり得るか？[conversation_history:1]
- どのモデルが「当てはまりやすい／当てはまりにくい」か？[conversation_history:1]

---

## データ

このフォルダでは「出典が明確な公開データ」を使う前提で整理します。[conversation_history:1]

- 公立学校教員採用選考試験の実施状況（採用者数、受験者数、倍率など）
- 教員不足に関する調査・公表資料（補充・欠員の議論に関係）
- 必要に応じて人口・児童生徒数など（外生変数）

`data/raw/` には取得元URL・取得日・二次利用条件メモを必ず残してください。

---

## 手法

### 使うモデル（概要）
- **線形回帰**：受験者数のトレンドを一次関数 \(J(t)=at+b\) で近似します（高校数学の一次関数＋最小二乗法のイメージ）。[conversation_history:1]
- **ロジスティック**：採用者数がS字カーブで増えて上限に近づくと仮定します。[conversation_history:1]
- **指数減衰**：採用倍率が「高い状態から徐々に下げ止まりへ向かう」形を仮定します。[conversation_history:1]

### 評価（当てはまり確認）
- 決定係数（R²）
- 誤差指標（MAE / RMSE / MAPE）
- 残差の性質（正規性・自己相関の簡易チェック）
- 可能なら簡単な交差検証（例：Leave-One-Out）[conversation_history:1]

---

## 実行方法

### 1) 依存関係
リポジトリ直下の `requirements.txt` を利用します（例：numpy, pandas, scipy など）。[conversation_history:1]

### 2) 実行（スクリプト）
`src/teacher_supply_analysis.py` を実行し、予測CSVを生成します。[conversation_history:1]

```bash
python src/teacher_supply_analysis.py
