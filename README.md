# todo-api
# To-Do API

A simple REST API built with FastAPI for managing a to-do list. Tasks are stored in memory, so they reset when the server restarts.

## Endpoints

- `GET /` - health check message
- `GET /todos` - list all to-dos
- `POST /todos` - add a new to-do (`title`, `done`)

## How to run

1. Clone the repo and open the folder
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install packages:
   ```
   pip install -r requirements.txt
   ```
4. Start the server:
   ```
   uvicorn main:app --reload
   ```
5. Open http://127.0.0.1:8000/docs to try the API

## Tech

Python 3.13, FastAPI, Uvicorn, Pydantic