import mysql.connector
from contextlib import contextmanager
from logging_exp import get_logger
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

logger = get_logger('db_helper', log_file='expense.log')

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "expense_manager")
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    print("Closing cursor")
    cursor.close()
    connection.close()


def fetch_all_records():
    query = "SELECT * from expenses"

    with get_db_cursor() as cursor:
        cursor.execute(query)
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)


def fetch_expenses_for_date(expense_date):
    logger.info(f"Fetching expenses for date: {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        if not expenses:
            print("No expenses found for the given date.")
        for expense in expenses:
            if not expenses:
                print("No expenses found for the given date.")
        return expenses


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"Inserting expense for date: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )
        insert = cursor.fetchall()
        print("Expense inserted successfully.")
        return insert

def delete_expenses_for_date(expense_date):
    logger.info(f"Deletingexpenses for date: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))
        delete = cursor.fetchall()
        if not cursor.rowcount:
            print("No expenses found for the given date to delete.")
        else:
            print("Expenses deleted successfully.")
        return delete


def fetch_expen_summary(st_dt,end_dt):
    logger.info(f"Fetching expenses summary from {st_dt} to {end_dt}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT category, SUM(amount) as total_amount FROM expenses WHERE expense_date BETWEEN %s AND %s GROUP BY category", (st_dt,end_dt))
        summary = cursor.fetchall()
        print("Category wise total expenses are:")
        for record in summary:
            print(record)
        return summary

def fetch_expen_summary_month(st_dt,end_dt):
    logger.info(f"Fetching expenses summary for each month")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT  MONTHNAME(expense_date) AS Month,SUM(amount) AS Total FROM expense_manager.expenses WHERE expense_date BETWEEN %s AND %s GROUP BY 1", (st_dt,end_dt))
        summary = cursor.fetchall()
        print("Month wise total expenses are:")
        for record in summary:
            print(record)
        return summary        

if __name__ == "__main__":
    #fetch_all_records()
    # fetch_expenses_for_date("2024-08-01")
    # insert_expense("2026-01-19", 300, "Food", "Briyani")
     #fetch_expenses_for_date("2026-01-19")
     #delete_expenses_for_date("2026-01-19")
    # fetch_expenses_for_date("2024-08-20")
    #fetch_expen_summary("2024-08-01","2024-08-31")
    # expense = fetch_expenses_for_date("2024-08-01")
    # print(expense)
    # summary = fetch_expen_summary("2024-08-01","2024-08-31")
    summary_month = fetch_expen_summary_month("2024-01-01","2024-12-31")
    print(summary_month)
