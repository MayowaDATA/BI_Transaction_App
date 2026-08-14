import plotly.io as pio
pio.renderers.default = "browser"

import sys
import os
import time

sys.path.append(os.path.abspath(".."))

from Config.database import run_query
from Dashboard.Kpi_Calculation import calculate_kpis
from Dashboard.charts import transaction_status, transaction_type_distribution, daily_transaction_trend

def test_run():
    query = "SELECT * FROM clean_transaction_data"
    df = run_query(query)
    print("Data imported successfully for testing")
    
    # DIAGNOSTIC PRINT: Check exact column names in terminal
    print("\nColumns found in dataset:", df.columns.tolist(), "\n")

    kpis = calculate_kpis(df)
    print("KPIs calculated successfully for testing")
    print(kpis)

    # Chart 1: Status Distribution
    fig1 = transaction_status(df)
    time.sleep(1)
    fig1.show()
    time.sleep(1)

    # Chart 2: Type Distribution
    fig2 = transaction_type_distribution(df)
    fig2.show()
    time.sleep(1)

    # Chart 3: Daily Trend
    fig3 = daily_transaction_trend(df)
    fig3.show()

    print("All tests completed successfully.")
    
    # Keeps Python process active so local web servers don't drop connections
    input("\nPress Enter in the terminal to close the chart servers and exit...")

if __name__ == "__main__":
    test_run()