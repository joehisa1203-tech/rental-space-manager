import pandas as pd
import os

def generate_mock_data():
    data_dir = 'data'
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # Mock Property Sales (Source Sheet - Latest Month Tab)
    sales_data = [
        {'Property Name': '新宿ワンルームA', 'Landlord ID': 'L001', 'Landlord Name': '田中太郎', 'Sales': 120000, 'Commission %': 0.1},
        {'Property Name': '渋谷スタジオB', 'Landlord ID': 'L002', 'Landlord Name': '佐藤美紀', 'Value': 150000, 'Commission %': 0.15},
        {'Property Name': '新宿ワンルームC', 'Landlord ID': 'L001', 'Landlord Name': '田中太郎', 'Sales': 80000, 'Commission %': 0.1},
        {'Property Name': '池袋アパートD', 'Landlord ID': 'L003', 'Landlord Name': '鈴木一郎', 'Sales': 200000, 'Commission %': 0.12},
    ]
    pd.DataFrame(sales_data).to_csv(os.path.join(data_dir, 'mock_sales.csv'), index=False)

    # Mock Landlord Master (Master Sheet)
    landlords = [
        {'Landlord ID': 'L001', 'Landlord Name': '田中太郎', 'Email': 'tanaka@example.com', 'Bank Info': '三菱UFJ銀行 新宿支店 普通 1234567'},
        {'Landlord ID': 'L002', 'Landlord Name': '佐藤美紀', 'Email': 'sato@example.com', 'Bank Info': '三井住友銀行 渋谷支店 普通 7654321'},
        {'Landlord ID': 'L003', 'Landlord Name': '鈴木一郎', 'Email': 'suzuki@example.com', 'Bank Info': 'みずほ銀行 池袋支店 普通 9999999'},
    ]
    pd.DataFrame(landlords).to_csv(os.path.join(data_dir, 'mock_landlords.csv'), index=False)

if __name__ == "__main__":
    generate_mock_data()
    print("Mock data generated in data/ folder.")
