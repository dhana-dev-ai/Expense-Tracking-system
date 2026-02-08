import streamlit as st
import pandas as pd
from datetime import datetime 
import requests

API_URL = "http://localhost:8000"


def add_analytics_ui(API_URL):
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1), key="start_date")
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 31), key="end_date")

    if st.button("Get Analytics by Category"):
        payload = {
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat()
        }
        response = requests.post(f"{API_URL}/analytics/", json=payload)
        if response.status_code == 200:
            data = response.json()
            if not data:
                st.write("No data found for the given date range.")
                return


            breakdown_data = ({
                    "Category": list(data.keys()),
                    "Total Amount": [f"{data[category]['total_amount']:.2f}" for category in data],
                    "Percentage (%)": [data[category]["percentage"] for category in data]
                })


            df = pd.DataFrame(breakdown_data)
            dt_sorted = df.sort_values(by="Percentage (%)", ascending=False)

            
            st.title("### Expense Distribution Pie Chart")
            st.bar_chart(data=dt_sorted.set_index("Category")["Percentage (%)"],width=1000,height=500,use_container_width=True)

            st.write("### Expense Breakdown by Category")
            st.dataframe(dt_sorted)
