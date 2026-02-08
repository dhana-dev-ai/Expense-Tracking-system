import streamlit as st
import add_upd_ui
from app_analytics_cat_ui import add_analytics_ui
import app_analytics_mon_ui


API_URL = "http://localhost:8000"

st.title("Expense Tracker App UI")

tab1, tab2, tab3 = st.tabs(["Add/Update", "Analytics by Category", "Analytics by Month"])

with tab1:
    add_upd_ui.add_update_expense_ui(API_URL)

with tab2:
    add_analytics_ui(API_URL)

with tab3:
    app_analytics_mon_ui.add_analytics_mon_ui(API_URL)