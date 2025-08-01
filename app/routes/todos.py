from flask import Blueprint, request, jsonify
from app.services import todo_service

todos_bp = Blueprint('todos', __name__)

@todos_bp.route('/', methods=['GET'])
def get_all():
    todos = todo_service.get_all_todos()
    return jsonify([{'id': t.id, 'title': t.title, 'completed': t.completed} for t in todos])

@todos_bp.route('/<int:todo_id>', methods=['GET'])
def get_one(todo_id):
    todo = todo_service.get_todo_by_id(todo_id)
    return jsonify({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

@todos_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()
    todo = todo_service.create_todo(data)
    return jsonify({'id': todo.id, 'title': todo.title, 'completed': todo.completed}), 201

@todos_bp.route('/<int:todo_id>', methods=['PUT'])
def update(todo_id):
    data = request.get_json()
    todo = todo_service.update_todo(todo_id, data)
    return jsonify({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

@todos_bp.route('/<int:todo_id>', methods=['DELETE'])
def delete(todo_id):
    todo_service.delete_todo(todo_id)
    return jsonify({'message': 'Todo deleted'})
