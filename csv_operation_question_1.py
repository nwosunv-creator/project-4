import pandas as pd
import numpy as np

def csv_operation():
    df = pd.read_csv('RewardsData.csv')
    df['Zip'] = pd.to_numeric(df['Zip'], errors='coerce')
    zip_column_average= df['Zip'].mean()
    df.loc[1372,'Zip']=zip_column_average
    df_clean =df.dropna(subset='Zip')
    df_clean.to_csv('cleaned_data.csv', index=False)
    print(f'The data is cleaned and saved successfully')
    
    
csv_operation()


