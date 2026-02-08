import pytest
import db_helper


def test_fetch_expen_date():
    exp = db_helper.fetch_expenses_for_date("2024-08-01")
    assert len(exp) == 1 
    assert exp[0]['amount'] == 150.0
    assert exp[0]['category'] == 'Food'
    assert exp[0]['notes'] == 'Lunch'

def test_fetch_expenses_for_date_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("9999-01-01")
    assert len(expenses) == 0

def test_fetch_expen_summary_invalid_range():
    summary = db_helper.fetch_expen_summary("2023-01-01", "2023-01-31")
    assert len(summary) == 0