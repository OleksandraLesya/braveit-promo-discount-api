# Promo Discount API

Promo Discount API is a production-style microservice built with FastAPI 
that calculates product discounts based on category and time of day.

This service demonstrates clean architecture, object-oriented design, 
dependency injection, structured logging, exception handling, automated testing, and Docker containerization.

It is designed as a scalable foundation for real-world e-commerce or retail systems.

---

## 📌 Business Purpose
In retail and e-commerce systems, discount rules often depend on time-based promotions.  
For example:

- Morning discounts for shoes
- Afternoon promotions for jackets
- Evening discounts for pants

This API simulates a time-sensitive promotion engine that can be integrated into:

- E-commerce platforms
- POS (Point of Sale) systems
- Marketing campaign engines
- Mobile shopping applications
- Microservices-based architectures

The system ensures:

- Accurate time validation
- Strict category validation
- Clean separation of business logic
- Extensibility for future rule expansion

---

## 🚀 Features
- Clean OOP architecture
- Enum-based category validation
- Centralized exception handling
- Structured logging with multiple log levels
- Dependency Injection for testability
- Swagger auto-documentation
- Pytest unit and API tests
- Docker containerization
- Production-ready logging format

---

## 🏗 Architecture Overview
The project follows Separation of Concerns:

API Layer        → FastAPI endpoints  
Service Layer    → Business logic  
Domain Layer     → Core rules and time logic  
Enums            → Category validation  
Exceptions       → Custom error handling  
Core             → Logging configuration  
Tests            → Unit & integration testing  


This design ensures:

- Maintainability
- Scalability
- Testability
- Clear responsibility boundaries

---

## 🛠 Tech Stack
- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- Docker

---

## 📂 Project Structure
PromoDiscountsAPI
│
├── app/
│ ├── main.py
│ ├── core/
│ ├── domain/
│ ├── enums/
│ ├── exceptions/
│ ├── models/
│ ├── services/
│ └── dependencies.py
│
├── tests/
│ ├── test_service.py
│ ├── test_api.py
│ └── test_mock.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

---

## ▶ Running Locally
1. Create virtual environment:
`python -m venv venv`
`source venv/bin/activate`

2. Install dependencies:
`pip install -r requirements.txt`

3. Start server:
`uvicorn app.main:app --reload`

API will be available at: http://127.0.0.1:8000
Swagger documentation: http://127.0.0.1:8000/docs

## 🐳 Running with Docker
Build and start:
`docker compose up --build`

The API will run on: http://localhost:8000

## 🐳 Containerization Details

The service is fully containerized using Docker.
- Lightweight Python slim image
- Optimized dependency caching
- Isolated runtime environment
- Production-ready configuration
---

## 📡 API Endpoint
### GET /discount
#### Query Parameters

| Name     | Type   | Description              |
|----------|--------|--------------------------|
| category | string | shoes, jackets, pants    |
| time     | string | HH:MM format             |

Example:
GET /discount?category=shoes&time=09:30

Response:
{
  "category": "shoes",
  "time": "09:30",
  "discount": 15
}

## 🧪 Running Tests
`pytest`

Tests include:
- Business logic validation 
- API endpoint validation 
- Edge cases (outside promo hours)
- Error handling

## 🧠 Why This Architecture?
- Enum ensures strict input validation 
- Custom exceptions provide controlled error responses 
- Dependency injection improves testability 
- Logging provides observability 
- Docker ensures portability 
- Separation of concerns enables scaling

## 📈 Future Improvements
- Database-backed rule storage
- Admin panel for managing promotions
- JWT authentication
- Logging to file or external monitoring systems
- CI/CD pipeline integration
- Deployment to cloud platforms
