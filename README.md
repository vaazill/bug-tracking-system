# Bug Tracking System

A simple backend application built using Python and FastAPI to report and view software bugs.

## Features
- Create bug reports with title and description
- View all reported bugs
- Interactive API testing via Swagger UI

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

## How to Run
1. Install dependencies  
   pip install fastapi uvicorn
2. Start server  
   python -m uvicorn main:app --reload
3. Open browser  
   http://127.0.0.1:8000/docs
