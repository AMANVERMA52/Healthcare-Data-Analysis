import pandas as pd
import os

def create_mock_files():
    # Ensure the directory exists
    os.makedirs('data/raw', exist_ok=True)
    
    # 837 Data (Submission) - Using keys from your attribute files
    df_837 = pd.DataFrame({
        'ec_ClaimNo': ['CLM-001', 'CLM-002', 'CLM-003'],
        'ec_ServiceDateFrom': ['2024-01-01', '2024-02-01', '2023-01-01'],
        'cd_ProcedureCode': ['99213', '99214', '36415'],
        'cd_Amount': [150.00, 200.00, 50.00]
    })
    
    # 835 Data (Response) - Using keys from your attribute files
    df_835 = pd.DataFrame({
        'pc_ClaimID': ['CLM-001', 'CLM-002', 'CLM-003'],
        'pc_Received Date': ['2024-01-10', '2024-02-15', '2024-05-01'], # CLM-003 is > 365 days
        'pcla_AdjustmentReason': ['16', '18', '29'], 
        'cp_PayerName': ['Aetna', 'BlueCross', 'Medicare']
    })
    
    # Save files to the location processor.py expects
    df_837.to_csv('data/raw/837_Claims.csv', index=False)
    df_835.to_csv('data/raw/835_Claims.csv', index=False)
    print("✅ Success: 837_Claims.csv and 835_Claims.csv created in data/raw/")

if __name__ == "__main__":
    create_mock_files()