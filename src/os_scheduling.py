from .dbms import get_pending_tasks, update_task_status
import time

class Scheduler:
    def __init__(self):
        self.tasks = []

    def load_tasks(self):
        self.tasks = get_ready_tasks()
        # Assume allocated tasks are pending for scheduling

    def fcfs_schedule(self):
        # First Come First Served
        self.tasks.sort(key=lambda t: t.arrival_time)
        schedule = []
        current_time = 0
        for task in self.tasks:
            if current_time < task.arrival_time.timestamp():
                current_time = task.arrival_time.timestamp()
            start_time = current_time
            end_time = start_time + task.burst_time
            schedule.append({
                'task': task.name,
                'start': start_time,
                'end': end_time
            })
            current_time = end_time
            update_task_status(task.id, 'scheduled')
        return schedule

    def sjf_schedule(self):
        # Shortest Job First (non-preemptive)
        self.tasks.sort(key=lambda t: t.arrival_time)
        schedule = []
        current_time = 0
        completed = []
        while self.tasks:
            available = [t for t in self.tasks if t.arrival_time.timestamp() <= current_time]
            if not available:
                current_time = min(t.arrival_time.timestamp() for t in self.tasks)
                continue
            # Choose shortest burst
            available.sort(key=lambda t: t.burst_time)
            task = available[0]
            self.tasks.remove(task)
            start_time = current_time
            end_time = start_time + task.burst_time
            schedule.append({
                'task': task.name,
                'start': start_time,
                'end': end_time
            })
            current_time = end_time
            update_task_status(task.id, 'scheduled')
        return schedule

    def round_robin_schedule(self, time_quantum=2):
        # Round Robin
        queue = self.tasks[:]
        schedule = []
        current_time = 0
        while queue:
            task = queue.pop(0)
            if task.burst_time <= time_quantum:
                start_time = current_time
                end_time = start_time + task.burst_time
                schedule.append({
                    'task': task.name,
                    'start': start_time,
                    'end': end_time
                })
                current_time = end_time
                update_task_status(task.id, 'completed')
            else:
                start_time = current_time
                end_time = start_time + time_quantum
                schedule.append({
                    'task': task.name,
                    'start': start_time,
                    'end': end_time,
                    'remaining': task.burst_time - time_quantum
                })
                current_time = end_time
                task.burst_time -= time_quantum
                queue.append(task)
        return schedule

def schedule_tasks(algorithm='fcfs'):
    scheduler = Scheduler()
    scheduler.load_tasks()
    if algorithm == 'fcfs':
        return scheduler.fcfs_schedule()
    elif algorithm == 'sjf':
        return scheduler.sjf_schedule()
    elif algorithm == 'rr':
        return scheduler.round_robin_schedule()
    else:
        return []

def get_ready_tasks():
    from .dbms import get_session, Task
    session = get_session()
    tasks = session.query(Task).filter_by(status='ready').all()
    session.close()
    return tasks