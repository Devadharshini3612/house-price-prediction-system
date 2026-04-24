# Smart Resource Allocation Framework

This framework implements a smart resource allocation system with four main components:

1. **Machine Learning Prediction**: Predicts future resource demand using historical data and linear regression models.

2. **Greedy Allocation**: Allocates resources efficiently to tasks based on priority using greedy algorithms.

3. **OS Scheduling**: Schedules tasks using operating system scheduling concepts like FCFS, SJF, and Round Robin.

4. **DBMS Management**: Stores and manages all data using SQLAlchemy ORM with SQLite database.

## Installation

1. Ensure Python 3.8+ is installed.
2. Clone or download the project.
3. Navigate to the project directory.
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Command Line Demo
Run the main script to see a demo:

```
python main.py
```

This will:
- Set up sample resources and tasks
- Train ML models on sample prediction data
- Predict future resource demand
- Allocate resources using greedy algorithm
- Schedule tasks using SJF

### Web App
The framework includes a full-featured web application for interactive resource management:

1. **Activate the virtual environment**:
   ```
   & C:\Users\dhars\OneDrive\Desktop\dbms\.venv\Scripts\Activate.ps1  # Windows
   ```

2. **Run the web app**:
   ```
   python app.py
   ```

3. **Open your browser** to `http://localhost:5000/` or `http://127.0.0.1:5000/`

## Web App Features

- **Modern Bootstrap UI**: Clean, responsive interface with cards, tables, and modals
- **Resource Management**: View and add CPU, Memory, and Disk resources
- **Task Management**: View and add tasks with detailed requirements
- **ML Predictions**: Train models and view real-time resource demand predictions
- **Allocation Engine**: Run greedy resource allocation on pending tasks
- **Scheduling Engine**: Run SJF task scheduling and view detailed schedules
- **Interactive Controls**: Modal forms for adding resources/tasks, buttons for all operations
- **Real-time Updates**: All changes reflect immediately in the interface

## Usage Workflow

1. **Load Sample Data**: Click "Load Sample Data" to populate the system with example resources, tasks, and prediction data
2. **Setup Resources**: Add your system's CPU, Memory, and Disk resources
3. **Add Tasks**: Create tasks with priority levels and resource requirements
4. **Train Models**: Train ML models on historical data for accurate predictions
5. **Run Allocation**: Allocate resources to tasks using greedy algorithms
6. **Run Scheduling**: Schedule allocated tasks using SJF algorithm
7. **Monitor**: View predictions, allocations, and schedules in real-time

## Modules

- `src/dbms.py`: Database models and operations
- `src/ml_prediction.py`: Machine learning prediction logic
- `src/greedy_allocation.py`: Resource allocation algorithms
- `src/os_scheduling.py`: Task scheduling algorithms
- `main.py`: Main entry point with demo

## Testing

Run tests with:

```
python -m unittest tests/test_framework.py
```

## Deployment

### Docker Deployment

1. **Build the Docker image**:
   ```bash
   docker build -t dbms-app .
   ```

2. **Run the container**:
   ```bash
   docker run -p 5000:5000 dbms-app
   ```

3. **Access the app** at `http://localhost:5000`

### Automated Deployment with GitHub Actions

The project includes automated deployment to Docker Hub using GitHub Actions.

1. **Push to GitHub**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

2. **Set up GitHub Secrets**:
   - Go to your GitHub repository Settings > Secrets and variables > Actions
   - Add `DOCKER_USERNAME` and `DOCKER_PASSWORD` secrets

3. **Automatic Deployment**:
   - Every push to the `main` branch will automatically build and push the Docker image to Docker Hub
   - The image will be tagged as `YOUR_DOCKER_USERNAME/dbms-app:latest`

### Manual Docker Hub Push

If you prefer manual deployment:

```bash
# Build and tag
docker build -t YOUR_DOCKER_USERNAME/dbms-app:latest .

# Login to Docker Hub
docker login

# Push to Docker Hub
docker push YOUR_DOCKER_USERNAME/dbms-app:latest
```

## Database

The framework uses SQLite database `resource_allocation.db` created in the project root.

## Dependencies

- scikit-learn
- pandas
- numpy
- sqlalchemy
- flask
- matplotlib
- joblib