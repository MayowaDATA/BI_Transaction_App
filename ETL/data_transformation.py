import sys
import os
import pandas as pd

sys.path.append(os.path.abspath(".."))

from Config.database import run_query, save_to_sql

def transform_data():
    query = "SELECT * FROM transaction_data" 
    df = run_query(query)

    print("Data imported successfully. starting transformation...")

    df.drop_duplicates(inplace=True)
    df["Device Used"] = df["Device Used"].replace({"Mobil": "Mobile", "Deskto": "Desktop"})
    df["Transaction Status"] = df["Transaction Status"].replace({"Succes": "Success", "Faille": "Failed"})
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["Date"] = df["Timestamp"].dt.date
    df["Time"] = df["Timestamp"].dt.time

    print("Data transformation completed successfully.")

    save_to_sql(
        dataframe=df,
        table_name="clean_transaction_data"
    )

print("Clean data saved")







   
   


