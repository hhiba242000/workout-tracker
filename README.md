# 🏋️ Workout Tracker API

A comprehensive RESTful API for tracking workouts, managing workout plans, and monitoring fitness progress. Built with FastAPI, SQLAlchemy, and JWT authentication.

![Python Version](https://img.shields.io/badge/python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## 🌟 Features

### Core Functionality
- 🔐 **JWT Authentication** - Secure user registration and login
- 💪 **Exercise Library** - Pre-seeded database with 21+ exercises
- 📋 **Workout Plans** - Create and manage custom workout routines
- 📅 **Workout Scheduling** - Schedule workouts for specific dates
- 📊 **Progress Tracking** - Log completed workouts and track performance
- 📈 **Analytics & Reports** - View progress, personal records, and streaks

### Technical Features
- RESTful API design
- Automatic API documentation (OpenAPI/Swagger)
- Database migrations with Alembic
- Comprehensive input validation with Pydantic
- Password hashing with bcrypt
- Token-based authentication
- Modular architecture with separation of concerns

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/workout-tracker.git
cd workout-tracker
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

5. **Run database migrations**

```bash
alembic upgrade head
```

6. **Seed the database**

```bash
python seed_db.py
```

7. **Start the server**

```bash
uvicorn app.main:app --reload
```
