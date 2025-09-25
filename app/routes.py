from flask import Blueprint, request, jsonify, current_app
from app import db
from models.task import Task
import random
import time

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"message": "Smart Traffic Alert System Running"})

def simulate_traffic_data():
    with current_app.app_context():
        while True:
            simulated_priority = random.randint(1, 5)
            simulated_task = f"Traffic Alert Level {simulated_priority}"
            new_task = Task(priority=simulated_priority, task=simulated_task)
            db.session.add(new_task)
            db.session.commit()
            time.sleep(10)

@main.route('/add_task', methods=['POST'])
def add_task():
    data = request.json
    priority = data.get('priority')
    task = data.get('task')
    if priority is None or task is None:
        return jsonify({"error": "Missing priority or task"}), 400

    new_task = Task(priority=priority, task=task)
    db.session.add(new_task)
    db.session.commit()

    return jsonify({"message": "Task added", "priority": priority, "task": task})

@main.route('/get_task', methods=['GET'])
def get_task():
    task = Task.query.order_by(Task.priority).first()
    if task:
        db.session.delete(task)
        db.session.commit()
        return jsonify({"priority": task.priority, "task": task.task})
    else:
        return jsonify({"message": "No tasks available"}), 404

@main.route('/list_tasks', methods=['GET'])
def list_tasks():
    tasks = Task.query.order_by(Task.priority).all()
    result = [{"priority": t.priority, "task": t.task} for t in tasks]
    return jsonify(result)
