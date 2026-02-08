import streamlit as st
import pandas as pd
from datetime import datetime 
import requests

API_URL = "http://localhost:8000"


def add_analytics_mon_ui(API_URL):
    col1, col2 = st.columns(2)
    with col1:
        start_mon_date = st.date_input("Start Month Date", datetime(2024, 8, 1), key="start_mon_date")
    with col2:
        end_mon_date = st.date_input("End Month Date", datetime(2024, 8, 31), key="end_mon_date")

    if st.button("Get Analytics by Month"):
        payload = {
            "start_date": start_mon_date.isoformat(),
            "end_date": end_mon_date.isoformat()
        }
        response = requests.post(f"{API_URL}/analytics/monthly/", json=payload)
        if response.status_code == 200:
            data = response.json()
            if not data:
                st.write("No data found for the given date range.")
                return


            breakdown_data = ({
                    "Monthly": list(data.keys()),
                    "Month": [ Month for Month in data],
                    "Total Monthly Amount": [data[Month]["Total_Amount"] for Month in data]
                })


            df = pd.DataFrame(breakdown_data)
            dt_sorted = df.sort_values(by="Total Monthly Amount", ascending=False)

            
            st.title("### Expense Distribution Pie Chart")
            st.bar_chart(data=dt_sorted.set_index("Month")["Total Monthly Amount"], height=500, use_container_width=True)
            st.write("### Expense Breakdown by Month")
            st.dataframe(dt_sorted)
