from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    title: str
    done: bool = False

@app.get("/")
def home():
    return {"message": "To-do API is running"}

@app.get("/todos")
def list_todos():
    return todos

@app.post("/todos")
def add_todo(todo: Todo):
    todos.append(todo)
    return todo