import os

# Google Sheets Configuration
SERVICE_ACCOUNT_FILE = 'service_account.json'
SOURCE_SHEET_ID = 'YOUR_SOURCE_SHEET_ID_HERE'
MASTER_SHEET_ID = 'YOUR_MASTER_SHEET_ID_HERE'

# Directories
OUTPUT_PDF_DIR = 'payment_notices'
LOG_DIR = 'logs'
VERIFY_DIR = 'verification'

# Mock Mode (Set to True to run with local CSVs for testing)
MOCK_MODE = True

# Ensure directories exist
for d in [OUTPUT_PDF_DIR, LOG_DIR, VERIFY_DIR]:
    if not os.path.exists(d):
        os.makedirs(d)
