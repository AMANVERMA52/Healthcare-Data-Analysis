import pandas as pd
import os

def load_and_merge():
    # Load the data we generated
    df_837 = pd.read_csv("data/raw/837_Claims.csv")
    df_835 = pd.read_csv("data/raw/835_Claims.csv")
    
    # Join using the keys from your attribute files
    merged_df = pd.merge(
        df_837, df_835, 
        left_on='ec_ClaimNo', 
        right_on='pc_ClaimID', 
        how='inner'
    )
    
    # Convert dates for the rule engine
    merged_df['ec_ServiceDateFrom'] = pd.to_datetime(merged_df['ec_ServiceDateFrom'])
    merged_df['pc_Received Date'] = pd.to_datetime(merged_df['pc_Received Date'])
    
    os.makedirs("data/processed", exist_ok=True)
    merged_df.to_csv("data/processed/merged_claims.csv", index=False)
    return merged_df

if __name__ == "__main__":
    load_and_merge()