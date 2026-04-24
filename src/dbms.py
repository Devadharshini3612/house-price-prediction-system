from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import datetime

Base = declarative_base()

class Resource(Base):
    __tablename__ = 'resources'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # e.g., CPU, Memory, Disk
    capacity = Column(Float, nullable=False)
    available = Column(Float, nullable=False)

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    priority = Column(Integer, default=1)
    required_cpu = Column(Float, default=0)
    required_memory = Column(Float, default=0)
    required_disk = Column(Float, default=0)
    status = Column(String, default='pending')  # pending, running, completed
    arrival_time = Column(DateTime, default=datetime.datetime.utcnow)
    burst_time = Column(Float, default=0)  # for scheduling

class Allocation(Base):
    __tablename__ = 'allocations'
    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey('tasks.id'))
    resource_id = Column(Integer, ForeignKey('resources.id'))
    amount = Column(Float, nullable=False)
    allocated_at = Column(DateTime, default=datetime.datetime.utcnow)
    task = relationship("Task")
    resource = relationship("Resource")

class PredictionData(Base):
    __tablename__ = 'prediction_data'
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    cpu_usage = Column(Float)
    memory_usage = Column(Float)
    disk_usage = Column(Float)
    task_count = Column(Integer)

engine = create_engine('sqlite:///resource_allocation.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def get_session():
    return Session()

def add_resource(name, type_, capacity):
    session = get_session()
    resource = Resource(name=name, type=type_, capacity=capacity, available=capacity)
    session.add(resource)
    session.commit()
    session.close()

def add_task(name, priority, required_cpu, required_memory, required_disk, burst_time):
    session = get_session()
    task = Task(name=name, priority=priority, required_cpu=required_cpu,
                required_memory=required_memory, required_disk=required_disk,
                burst_time=burst_time)
    session.add(task)
    session.commit()
    session.close()

def get_pending_tasks():
    session = get_session()
    tasks = session.query(Task).filter_by(status='pending').all()
    session.close()
    return tasks

def get_resources():
    session = get_session()
    resources = session.query(Resource).all()
    session.close()
    return resources

def allocate_resource(task_id, resource_id, amount):
    session = get_session()
    allocation = Allocation(task_id=task_id, resource_id=resource_id, amount=amount)
    session.add(allocation)
    # Update available
    resource = session.query(Resource).filter_by(id=resource_id).first()
    resource.available -= amount
    session.commit()
    session.close()

def update_task_status(task_id, status):
    session = get_session()
    task = session.query(Task).filter_by(id=task_id).first()
    task.status = status
    session.commit()
    session.close()

def add_prediction_data(cpu_usage, memory_usage, disk_usage, task_count):
    session = get_session()
    data = PredictionData(cpu_usage=cpu_usage, memory_usage=memory_usage,
                          disk_usage=disk_usage, task_count=task_count)
    session.add(data)
    session.commit()
    session.close()

def get_prediction_data():
    session = get_session()
    data = session.query(PredictionData).all()
    session.close()
    return data