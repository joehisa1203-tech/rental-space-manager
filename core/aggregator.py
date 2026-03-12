import pandas as pd

class Aggregator:
    @staticmethod
    def aggregate_by_landlord(sales_df):
        """
        Aggregates sales data by Landlord ID.
        Calculates:
        - Total Sales
        - Management Commission
        - Net Payment (Sales - Commission)
        """
        # Ensure numeric types
        sales_df['Sales'] = pd.to_numeric(sales_df['Sales'], errors='coerce').fillna(0)
        sales_df['Commission %'] = pd.to_numeric(sales_df['Commission %'], errors='coerce').fillna(0)
        
        # Calculate individual commission
        sales_df['Commission Amount'] = sales_df['Sales'] * sales_df['Commission %']
        sales_df['Net Payment'] = sales_df['Sales'] - sales_df['Commission Amount']

        # Group by Landlord
        summary = sales_df.groupby(['Landlord ID', 'Landlord Name']).agg({
            'Sales': 'sum',
            'Commission Amount': 'sum',
            'Net Payment': 'sum'
        }).reset_index()

        return summary, sales_df
