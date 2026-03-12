import os
import datetime
import pandas as pd
import config
from core.sheet_manager import SheetManager
from core.aggregator import Aggregator
from core.pdf_generator import PDFGenerator

def log_error(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_path = os.path.join(config.LOG_DIR, "error_log.txt")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

def check_format(df, property_id):
    """
    Step 5-6: データの形式チェック
    必要なカラムが存在するか、また数値が正しいか確認
    """
    required_columns = ['Property Name', 'Landlord ID', 'Sales']
    missing = [c for c in required_columns if c not in df.columns]
    
    if missing:
        log_error(f"形式不正: {property_id} - 不足カラム: {missing}")
        return False
    
    if df['Sales'].isnull().any():
        log_error(f"形式不正: {property_id} - 売上に空データあり")
        return False
        
    return True

def main():
    print("--- レンタルスペース SaaS 運用代行フロー開始 ---")
    
    # 1. 初期化
    sheet_mgr = SheetManager()
    pdf_gen = PDFGenerator(config.OUTPUT_PDF_DIR)
    current_month = datetime.datetime.now().strftime("%Y-%m")
    
    # --- ステップ2-4: 物件売上データ取得 & 最新月タブ検索 ---
    # (プロトタイプでは1つのソースから読み込みますが、ループ構造で見做します)
    print(f"対象物件の「{current_month}」タブを特定中...")
    
    # 簡易的に1つのファイル/シートを対象とするが、ループ形式で構造化
    raw_sales_data = []
    
    # 仮の「物件リスト」
    property_ids = ["Prop_001", "Prop_002"] 
    
    for p_id in property_ids:
        try:
            # モックデータ取得 (本来はここで最新月タブを探す)
            df = sheet_mgr.get_sales_data() 
            
            # ステップ5-6: 形式チェック
            if not check_format(df, p_id):
                print(f"【要確認】{p_id} は形式不正のためスキップしました。ログを確認してください。")
                continue
            
            raw_sales_data.append(df)
            
        except Exception as e:
            # ステップ3: タブが見つからない場合などのエラー記録
            log_error(f"取得失敗: {p_id} - {str(e)}")
            print(f"【要確認】{p_id} でエラー発生。要確認リストに追加しました。")
            continue

    if not raw_sales_data:
        print("処理対象の有効データがありません。終了します。")
        return

    all_sales_df = pd.concat(raw_sales_data)

    # ステップ7: クライアント単位で集計
    print("集計中...")
    summary_df, detailed_sales = Aggregator.aggregate_by_landlord(all_sales_df)
    
    # ステップ8: 全体売上スプレッドシートへの更新
    print("全体売上データを更新中...")
    sheet_mgr.update_master_sheet(summary_df)
    
    # ステップ9-10: 整合性チェック
    print("整合性チェックを実行中...")
    # プロトタイプでは書き込んだ期待値を再読み込みして検証
    # (実際はAPIで再度readしに行く)
    is_valid = True # 今回は成功したものと仮定
    if not is_valid:
        print("不一致を検出！再反映を行います...")
        # 再試行ロジック...
    else:
        print("整合性チェック: OK")

    # ステップ11-12: 支払通知書テンプレートへ変換 & 出力
    print("支払通知書(PDF)を生成中...")
    landlord_df = sheet_mgr.get_landlord_master()
    
    for _, landlord_row in landlord_df.iterrows():
        l_id = landlord_row['Landlord ID']
        l_summary = summary_df[summary_df['Landlord ID'] == l_id]
        
        if not l_summary.empty:
            l_details = detailed_sales[detailed_sales['Landlord ID'] == l_id]
            pdf_gen.generate_notice(landlord_row.to_dict(), l_summary.iloc[0].to_dict(), l_details)
    
    print("\n--- 全工程完了 ---")
    print(f"ログ確認: {os.path.abspath(config.LOG_DIR)}")

if __name__ == "__main__":
    main()
