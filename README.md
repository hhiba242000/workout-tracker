# Workout Tracker API

A comprehensive backend system for tracking workouts, managing workout plans, and monitoring fitness progress.

## Features

- 🔐 JWT Authentication
- 💪 Workout Plan Management
- 📊 Progress Tracking & Reports
- 📅 Workout Scheduling
- 🏋️ Exercise Library

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT
- **ORM**: SQLAlchemy
- **Validation**: Pydantic

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository
2. Create virtual environment:
```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
```
3.Install dependencies:

bash   pip install -r requirements.txt

4. Create .env file with required environment variables
5. Run the application:

bash   uvicorn app.main:app --reload

Visit http://localhost:8000/docs for API documentation
