# URL Shortener – FastAPI

A simple full-stack URL shortener built with FastAPI and a vanilla HTML/CSS/JavaScript frontend.

## Features
- Shorten long URLs
- Redirect using short codes
- Persistent storage with SQLite
- Link click analytics
- REST API with FastAPI
- Frontend using HTML, CSS, and JavaScript
- Swagger UI for API testing

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Jinja2
- HTML / CSS / JavaScript

## Database & Analytics
This project now uses **SQLite** for persistent storage via **SQLAlchemy**. Every short link is saved, and we track the number of clicks for each URL. You can check the stats for any link by calling the `/stats/{code}` endpoint.

## How to Run Locally

```bash
git clone https://github.com/AdityaGorla/url-shortener-fastapi
cd url-shortener-fastapi
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
