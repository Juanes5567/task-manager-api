from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db, limiter
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/', methods=['GET'])
@jwt_required()
def get_tasks():
    user_id = get_jwt_identity()
    priority = request.args.get('priority')
    completed = request.args.get('completed')

    query = Task.query.filter_by(user_id=int(user_id))

    if priority:
        query = query.filter_by(priority=priority)
    if completed is not None:
        query = query.filter_by(completed=completed.lower() == 'true')

    tasks = query.order_by(Task.created_at.desc()).all()
    return jsonify({'tasks': [t.to_dict() for t in tasks], 'total': len(tasks)}), 200


@tasks_bp.route('/', methods=['POST'])
@jwt_required()
@limiter.limit("30 per minute")
def create_task():
    user_id = get_jwt_identity()
    data = request.get_json()

    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400

    priority = data.get('priority', 'medium')
    if priority not in ['low', 'medium', 'high']:
        return jsonify({'error': 'Priority must be low, medium or high'}), 400

    task = Task(
        title=data['title'],
        description=data.get('description', ''),
        priority=priority,
        user_id=int(user_id)
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({'message': 'Task created', 'task': task.to_dict()}), 201


@tasks_bp.route('/<int:task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    user_id = get_jwt_identity()
    task = Task.query.filter_by(id=task_id, user_id=int(user_id)).first()

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    return jsonify({'task': task.to_dict()}), 200


@tasks_bp.route('/<int:task_id>', methods=['PUT'])
@jwt_required()
def update_task(task_id):
    user_id = get_jwt_identity()
    task = Task.query.filter_by(id=task_id, user_id=int(user_id)).first()

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    data = request.get_json()

    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'completed' in data:
        task.completed = bool(data['completed'])
    if 'priority' in data:
        if data['priority'] not in ['low', 'medium', 'high']:
            return jsonify({'error': 'Priority must be low, medium or high'}), 400
        task.priority = data['priority']

    db.session.commit()

    return jsonify({'message': 'Task updated', 'task': task.to_dict()}), 200


@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()
    task = Task.query.filter_by(id=task_id, user_id=int(user_id)).first()

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({'message': 'Task deleted successfully'}), 200