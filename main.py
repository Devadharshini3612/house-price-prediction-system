from src.dbms import add_resource, add_task, add_prediction_data
from src.ml_prediction import train_model, predict_demand
from src.greedy_allocation import greedy_allocation
from src.os_scheduling import schedule_tasks
import datetime

def setup_sample_data():
    # Add resources
    add_resource('CPU1', 'CPU', 100)
    add_resource('Memory1', 'Memory', 1024)
    add_resource('Disk1', 'Disk', 1000)

    # Add tasks
    add_task('Task1', 3, 20, 100, 50, 5)
    add_task('Task2', 1, 10, 50, 20, 3)
    add_task('Task3', 2, 30, 200, 100, 8)

    # Add prediction data
    for i in range(20):
        add_prediction_data(50 + i*2, 400 + i*10, 500 + i*5, 5 + i)

def main():
    print("Smart Resource Allocation Framework")
    setup_sample_data()
    print("Sample data added.")

    # Train ML models
    for target in ['cpu_usage', 'memory_usage', 'disk_usage']:
        train_model(target)

    # Predict future demand
    now = datetime.datetime.now()
    predictions = predict_demand(now.hour, now.day, now.month, 10)
    print("Predicted demand:", predictions)

    # Allocate resources
    allocated = greedy_allocation()
    print("Allocated tasks:", allocated)

    # Schedule tasks
    schedule = schedule_tasks('sjf')
    print("Schedule:")
    for s in schedule:
        print(f"  {s['task']}: {s['start']} - {s['end']}")

if __name__ == "__main__":
    main()