import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import joblib
import os
from .dbms import get_prediction_data

MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models')
os.makedirs(MODEL_PATH, exist_ok=True)

def prepare_data():
    data = get_prediction_data()
    if not data:
        return None
    df = pd.DataFrame([{
        'timestamp': d.timestamp,
        'cpu_usage': d.cpu_usage,
        'memory_usage': d.memory_usage,
        'disk_usage': d.disk_usage,
        'task_count': d.task_count
    } for d in data])
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day
    df['month'] = df['timestamp'].dt.month
    return df

def train_model(target='cpu_usage'):
    df = prepare_data()
    if df is None or len(df) < 10:
        print("Not enough data to train model")
        return
    features = ['hour', 'day', 'month', 'task_count']
    X = df[features]
    y = df[target]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Model for {target} trained with MSE: {mse}")
    joblib.dump(model, os.path.join(MODEL_PATH, f'{target}_model.pkl'))

def predict_demand(hour, day, month, task_count):
    predictions = {}
    for target in ['cpu_usage', 'memory_usage', 'disk_usage']:
        model_path = os.path.join(MODEL_PATH, f'{target}_model.pkl')
        if os.path.exists(model_path):
            model = joblib.load(model_path)
            pred = model.predict([[hour, day, month, task_count]])[0]
            predictions[target] = max(0, min(100, pred))  # clamp to 0-100
        else:
            predictions[target] = 50  # default
    return predictions

def load_models():
    # Load if exists
    pass