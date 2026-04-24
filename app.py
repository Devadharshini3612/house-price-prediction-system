from flask import Flask, render_template, request, redirect
from src.dbms import *
from src.ml_prediction import train_model, predict_demand
from src.greedy_allocation import greedy_allocation
from src.os_scheduling import schedule_tasks
import datetime

app = Flask(__name__)

# Global variables to store results
current_schedule = []

@app.route('/')
def index():
    resources = get_resources()
    tasks = get_pending_tasks()
    # Get ready tasks for scheduling
    from src.os_scheduling import get_ready_tasks
    ready_tasks = get_ready_tasks()
    # Predict demand
    now = datetime.datetime.now()
    predictions = predict_demand(now.hour, now.day, now.month, len(tasks))
    # Convert numpy types to python types
    predictions = {k: float(v) if hasattr(v, 'item') else v for k, v in predictions.items()}
    return render_template('index.html', resources=resources, tasks=tasks, ready_tasks=ready_tasks, predictions=predictions, schedule=current_schedule)

@app.route('/add_resource', methods=['POST'])
def add_resource_route():
    name = request.form['name']
    type_ = request.form['type']
    capacity = float(request.form['capacity'])
    add_resource(name, type_, capacity)
    return redirect('/')

@app.route('/add_task', methods=['POST'])
def add_task_route():
    name = request.form['name']
    priority = int(request.form['priority'])
    cpu = float(request.form['cpu'])
    memory = float(request.form['memory'])
    disk = float(request.form['disk'])
    burst = float(request.form['burst'])
    add_task(name, priority, cpu, memory, disk, burst)
    return redirect('/')

@app.route('/run_allocation')
def run_allocation():
    allocated = greedy_allocation()
    return redirect('/')

@app.route('/run_scheduling')
def run_scheduling():
    global current_schedule
    current_schedule = schedule_tasks('sjf')
    return redirect('/')

@app.route('/train_models')
def train_models():
    for target in ['cpu_usage', 'memory_usage', 'disk_usage']:
        train_model(target)
    return redirect('/')

@app.route('/reset')
def reset():
    global current_schedule
    current_schedule = []
    return redirect('/')

@app.route('/load_sample')
def load_sample():
    # Load sample data
    from src.dbms import add_resource, add_task, add_prediction_data
    try:
        add_resource('CPU1', 'CPU', 100)
        add_resource('Memory1', 'Memory', 1024)
        add_resource('Disk1', 'Disk', 1000)
        add_task('Task1', 3, 20, 100, 50, 5)
        add_task('Task2', 1, 10, 50, 20, 3)
        add_task('Task3', 2, 30, 200, 100, 8)
        for i in range(20):
            add_prediction_data(50 + i*2, 400 + i*10, 500 + i*5, 5 + i)
    except:
        pass  # Ignore if already exists
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=False)