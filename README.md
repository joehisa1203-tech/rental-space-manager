# Rental Space Management Tool

レンタルスペースの運用代行業務を自動化するツールです。

## 主な機能
- Googleスプレッドシートからの売上データ自動取得
- 大家（クライアント）ごとの売上集計
- 支払通知書（PDF）の自動生成
- 集計結果のマスタシートへの反映

## セットアップ
1. 依存ライブラリのインストール:
   ```bash
   pip install gspread pandas reportlab google-auth
   ```
2. Google Cloud Platformでサービスアカウントを作成し、JSONキーを `service_account.json` として配置してください。
3. `config.py` にスプレッドシートIDを記入してください。

## 実行方法
```bash
python main.py
```
または `run.bat` をダブルクリックしてください。
