import streamlit as st
import pandas as pd
from datetime import datetime 
import requests

API_URL = "http://localhost:8000"


def add_update_expense_ui(API_URL):
    selected_date = st.date_input("Enter Date",datetime(2024, 8, 1),label_visibility="collapsed")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        existing_expenses = response.json()
        #st.write(f"Existing expenses for {selected_date}:",existing_expenses)
    else:
        st.write("Error fetching expenses.")
        existing_expenses = []

    categories = ["Food", "Rent", "Entertainment", "Shopping", "Other"]

    with st.form(key = f"expense_form_{selected_date}"):
        col1,col2,col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("Category")        
        with col3:
            st.subheader("Notes")
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]['category']
                notes = existing_expenses[i]['notes']
                # Handle category not in list
                if category not in categories:
                    category = "Other"
            else:
                amount = 0.0
                category = categories[0]
                notes = ""
            col1,col2,col3 = st.columns(3)
            with col1:
                amount_input = st.number_input("Amount",min_value=0.0,step=1.0,value=amount,key=f"amount_{selected_date}_{i}",label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label = "Category",options = categories,index = categories.index(category),key=f"category_{selected_date}_{i}",label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label="Notes",value =notes,key=f"notes_{selected_date}_{i}",label_visibility="collapsed")

            existing_expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
                                })
            


        submit_button = st.form_submit_button("Submit")    

        if submit_button:
            filtered_expenses = [exp for exp in existing_expenses if exp['amount'] > 0.0]
            response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
            if response.status_code == 200:
                st.success("Expense added successfully")
            else:
                st.error("Error saving expenses.")



# st.title("Interactive Expense Tracker")

# if st.checkbox("show/hide"):
#     st.write("Checkbox is checked!")


# option = st.selectbox("Select category",["food","transport","entertainment"],label_visibility="collapsed")
# st.write("You selected:", option)

# option = st.multiselect("Select multiple numbers",[10,20,30,40,50])
# st.write("You selected:", option)

# st.title("Expense Tracker")



# st.header("Streamlit Frontend for Expense Tracker")
# st.subheader("Fetch Expenses for specific Date")
# st.text("Select a date to fetch the expenses recorded on that day.")


# expense_date = st.date_input("Expense Date: ")

# if expense_date:
#    st.write("Fetching Expenses for:", expense_date)


# st.subheader("Enter Expense Details")
# st.write("Fill in the details below to add a new expense.")

# df = pd.DataFrame({
#    "Date" : ["2024-08-01","2024-08-02"],
#    "Amount": [150.0, 200.0],
#    "Category":["Food","Transport"]})

# st.table({"Columns": ["Amount","Category","Notes"]})

# st.subheader("Charts")
# st.line_chart([1,2,3,4])

# st.subheader("User Input")
# value = st.slider("Select a value", 0, 100, 25)
# st.write("Selected value:", value)



