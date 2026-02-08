# Expense Management System

A full-stack expense tracking application built with FastAPI backend and Streamlit frontend, featuring real-time expense management and analytics.

## 📋 Table of Contents
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)

## ✨ Features

- **Add/Update Expenses**: Record and modify expenses for specific dates
- **Category Management**: Organize expenses by categories (Food, Rent, Entertainment, Shopping, Other)
- **Analytics Dashboard**: View expense summaries and insights by date range
- **Date-based Filtering**: Retrieve expenses for specific dates
- **Real-time Updates**: Automatic data refresh after modifications
- **CORS Enabled**: Seamless communication between frontend and backend

## 🛠 Technology Stack

### Backend
- **FastAPI**: High-performance web framework for building APIs
- **MySQL**: Relational database for data persistence
- **Pydantic**: Data validation using Python type hints
- **Uvicorn**: ASGI server for running FastAPI

### Frontend
- **Streamlit**: Interactive web application framework
- **Requests**: HTTP library for API communication
- **Pandas**: Data manipulation and analysis

### Testing
- **Pytest**: Testing framework for backend validation

## 📁 Project Structure

```
Portfolio_Project/
├── backend/
│   ├── server.py           # FastAPI application with API endpoints
│   ├── db_helper.py         # Database operations and queries
│   ├── logging_exp.py       # Logging configuration
│   ├── query.sql            # SQL schema and queries
│   └── expense.log          # Application logs
├── frontend/
│   ├── app_ui.py            # Main Streamlit application
│   ├── add_upd_ui.py        # Add/Update expense interface
│   └── app_analytics_cat_ui.py  # Analytics dashboard
├── tests/
│   └── src/
│       ├── conftest.py      # Pytest configuration
│       └── test_exp.py      # Test cases
├── .venv/                   # Virtual environment
├── requirements.txt         # Project dependencies
└── README.md               # Project documentation
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- MySQL Server
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**
   ```bash
   cd c:\Dhana\Python\Portfolio_Project
   ```

2. **Create and activate virtual environment**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure MySQL Database**
   - Create a database named `expense_manager`
   - Update database credentials in `backend/db_helper.py`
   ```python
   connection = mysql.connector.connect(
       host="localhost",
       user="root",
       password="your_password",
       database="expense_manager"
   )
   ```

5. **Run SQL schema**
   ```powershell
   mysql -u root -p expense_manager < backend/query.sql
   ```

## 💻 Usage

### Starting the Backend Server

1. Navigate to backend directory:
   ```powershell
   cd backend
   ```

2. Start FastAPI server:
   ```powershell
   uvicorn server:app --reload
   ```
   Backend will run on: `http://localhost:8000`

### Starting the Frontend Application

1. Navigate to frontend directory:
   ```powershell
   cd frontend
   ```

2. Run Streamlit app:
   ```powershell
   streamlit run app_ui.py
   ```
   Frontend will run on: `http://localhost:8501`

### Using the Application

1. **Add/Update Expenses**
   - Select a date from the date picker
   - Enter expense details (Amount, Category, Notes)
   - Click Submit to save

2. **View Analytics**
   - Navigate to "Analytics by Category" tab
   - Select date range
   - View expense summaries and charts

## 🔌 API Endpoints

### Get Expenses for a Date
```
GET /expenses/{expense_date}
```
**Response**: List of expenses for the specified date

### Add/Update Expenses
```
POST /expenses/{expense_date}
```
**Body**: Array of expense objects
```json
[
  {
    "amount": 150.0,
    "category": "Food",
    "notes": "Lunch"
  }
]
```
**Response**: Success message

### Get Analytics
```
POST /analytics/
```
**Body**:
```json
{
  "start_date": "2024-08-01",
  "end_date": "2024-08-31"
}
```
**Response**: Expense summary data

## 🗄 Database Schema

### expenses table
```sql
CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🧪 Running Tests

```powershell
pytest tests/
```

## 📝 Logging

Application logs are stored in `expense.log` for debugging and monitoring.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.
