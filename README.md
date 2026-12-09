
# Notes Management API

## Project Description
A REST API built using Python, Flask, Flask-SQLAlchemy and SQLite.

## Technologies
- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Requests
- Postman

## Installation

pip install flask flask-sqlalchemy requests

## Run Application

python run.py

## API Endpoints

### Categories

POST /categories

Request:
{
  "name": "Python"
}

GET /categories

### Notes

POST /notes

Request:
{
  "title": "Python Basics",
  "content": "Learning Flask API",
  "category_id": 1
}

GET /notes

GET /notes/1

PUT /notes/1

Request:
{
  "title": "Flask API",
  "content": "Learning CRUD operations",
  "category_id": 1
}

DELETE /notes/1

## Consumer Script

Run:

python client.py

## Database
SQLite database stores categories and notes.
