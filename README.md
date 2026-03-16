# Pokemon FastAPI Project

This project is a simple REST API built using **FastAPI** and **PostgreSQL**.
The API allows users to create, read, update, and delete Pokemon data.

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker

## Features

* Create Pokemon
* Get all Pokemon
* Get Pokemon by ID
* Update Pokemon
* Delete Pokemon

## Project Structure

fastapi-project/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── Dockerfile
└── README.md

## Installation

### 1. Clone the repository

git clone https://github.com/eprilya/pokemon-fastapi.git
cd pokemon-fastapi

### 2. Create virtual environment

python -m venv venv

Activate:

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate


### 3. Install dependencies

pip install -r requirements.txt

### 4. Run the application

uvicorn main:app --reload

API will run at:

http://127.0.0.1:8000

### 5. API Documentation

FastAPI automatically generates interactive API docs:

http://127.0.0.1:8000/docs

## Docker

Build image

docker build -t pokemon-fastapi .

Run container

docker run -p 8000:8000 pokemon-fastapi

## Author

Dessy Eprilya
