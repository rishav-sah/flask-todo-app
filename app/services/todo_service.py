# Business logic for todos

from app.models import Todo
from app import db
from flask import abort

def get_all_todos():
    return Todo.query.all()

def get_todo_by_id(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo:
        abort(404, description="Todo not found")
    return todo

def create_todo(data):
    if 'title' not in data or not data['title']:
        abort(400, description="Title is required")
    new_todo = Todo(title=data['title'])
    db.session.add(new_todo)
    db.session.commit()
    return new_todo

def update_todo(todo_id, data):
    todo = get_todo_by_id(todo_id)
    if 'title' in data:
        todo.title = data['title']
    if 'completed' in data:
        todo.completed = data['completed']
    db.session.commit()
    return todo

def delete_todo(todo_id):
    todo = get_todo_by_id(todo_id)
    db.session.delete(todo)
    db.session.commit()
    return True
