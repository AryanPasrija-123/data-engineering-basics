import pandas as pd
import numpy as np

def run_pipeline():
    # Sample mock data setup
    raw_data = {'User_ID':, 'Status': ['Active', 'Pending', 'Active'], 'Value': [250, np.nan, 400]}
    
    # 1. Extract
    df = pd.DataFrame(raw_data)
    print("Step 1: Data Extracted Successfully.")
    
    # 2. Transform (Clean missing values)
    df['Value'] = df['Value'].fillna(df['Value'].mean())
    print("Step 2: Missing Data Transformed.")
    
    # 3. Load (Simulated output)
    print("\nFinal Cleaned Dataset:")
    print(df)

if __name__ == "__main__":
    run_pipeline()
