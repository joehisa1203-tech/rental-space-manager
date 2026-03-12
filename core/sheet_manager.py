import gspread
from google.oauth2.service_account import Credentials
import pandas as pd
import os
import config

class SheetManager:
    def __init__(self):
        self.mock_mode = config.MOCK_MODE
        if not self.mock_mode:
            scopes = [
                'https://www.googleapis.com/auth/spreadsheets',
                'https://www.googleapis.com/auth/drive'
            ]
            self.credentials = Credentials.from_service_account_file(
                config.SERVICE_ACCOUNT_FILE, scopes=scopes
            )
            self.client = gspread.authorize(self.credentials)

    def get_sales_data(self):
        if self.mock_mode:
            return pd.read_csv('data/mock_sales.csv')
        
        # Real Google Sheets logic
        sheet = self.client.open_by_key(config.SOURCE_SHEET_ID)
        # Assuming the latest month is the first/last tab or specifically named
        # For prototype, we'll take the first worksheet
        worksheet = sheet.get_worksheet(0)
        data = worksheet.get_all_records()
        return pd.DataFrame(data)

    def get_landlord_master(self):
        if self.mock_mode:
            return pd.read_csv('data/mock_landlords.csv')
        
        sheet = self.client.open_by_key(config.MASTER_SHEET_ID)
        worksheet = sheet.get_worksheet(0)
        data = worksheet.get_all_records()
        return pd.DataFrame(data)

    def update_master_sheet(self, summary_df):
        if self.mock_mode:
            summary_df.to_csv('data/updated_master_summary.csv', index=False)
            print("Mock: Saved summary to data/updated_master_summary.csv")
            return

        # Real Google Sheets update logic
        sheet = self.client.open_by_key(config.MASTER_SHEET_ID)
        # We might want to update a specific "Latest Month" tab in the Master sheet
        try:
            worksheet = sheet.worksheet("Aggregated_Summary")
        except gspread.exceptions.WorksheetNotFound:
            worksheet = sheet.add_worksheet(title="Aggregated_Summary", rows="100", cols="20")
        
        worksheet.clear()
        worksheet.update([summary_df.columns.values.tolist()] + summary_df.values.tolist())
        print("Success: Updated Master Google Sheet.")
