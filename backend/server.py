from http.client import HTTPException
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import date
import db_helper
from typing import List
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/expenses/{expense_date}", response_model=list[Expense])
def get_expenses(expense_date: date):
    expe = db_helper.fetch_expenses_for_date(expense_date)
    if expe is None:
        raise HTTPException(status_code=404, detail="No data found for the given date")
    return expe

@app.post("/expenses/{expense_date}")
def add_expense(expense_date: date, expense: List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)
    for exp in expense:
        amount = exp.amount
        category = exp.category
        notes = exp.notes
        insert = db_helper.insert_expense(expense_date,amount, category, notes)
    return {"message": "Expense added successfully"}

@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expen_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=404, detail="No data found for the given date range")
    total = sum([row['total_amount'] for row in data])

    breakdown = {}


    for row in data:
        percentage = (row['total_amount'] / total) * 100 if total > 0 else 0
        breakdown[row['category']] = {
            'total_amount': row['total_amount'],
            'percentage': percentage
        }
    return breakdown


@app.post("/analytics/monthly/")
def get_monthly_analytics(date_range: DateRange):
    data = db_helper.fetch_expen_summary_month(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=404, detail="No data found for monthly summary")
    
    month_data = {}
    for row in data:
        month_data[row['Month']] = {
                'Month': row['Month'],
                'Total_Amount' : row['Total'] 
            }

    return month_data




