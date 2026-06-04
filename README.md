# Iris MLOps Project with FastAPI

This project is a complete MLOps pipeline featuring a FastAPI application with CRUD operations, machine learning (Random Forest), Prometheus monitoring, and Grafana visualization, all orchestrated using Docker Compose.

## Project Structure

- `app/`: FastAPI main application and entrypoint.
- `database/`: Database connection and CRUD logic.
- `models/`: SQLAlchemy ORM models and Pydantic schemas.
- `routes/`: API route definitions (CRUD and ML).
- `ml/`: Model training and prediction logic.
- `monitoring/`: Prometheus metrics and Grafana dashboard configuration.
- `saved_models/`: Directory for stored joblib model files.

## Features

- **FastAPI CRUD**: Create, Read, Update, and Delete Iris dataset records.
- **MySQL Integration**: Persistent storage using SQLAlchemy and MySQL.
- **Machine Learning**: RandomForestClassifier for Iris species prediction.
- **Retraining**: Endpoint to retrain the model on the latest database data.
- **Monitoring**: Prometheus metrics for request tracking and CRUD operations.
- **Visualization**: Pre-configured Grafana dashboard for real-time monitoring.
- **Dockerized**: Easy setup with Docker Compose.

## Setup and Installation

### Prerequisites

- Docker and Docker Compose installed.

### Running the Application

1. Clone the repository.
2. Navigate to the project root.
3. Run the following command:
   ```bash
   docker-compose up --build
   ```

### API Access

- **FastAPI Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Prometheus Metrics**: [http://localhost:8000/metrics](http://localhost:8000/metrics)
- **Prometheus UI**: [http://localhost:9090](http://localhost:9090)
- **Grafana UI**: [http://localhost:3000](http://localhost:3000) (Default credentials: admin/admin)

## API Endpoints

### CRUD Operations (`/iris`)
- `POST /iris/`: Create a new Iris record.
- `GET /iris/`: List Iris records with pagination.
- `GET /iris/{id}`: Retrieve a specific record by ID.
- `PUT /iris/{id}`: Update an existing record.
- `DELETE /iris/{id}`: Delete a record.

### ML Operations
- `POST /predict/`: Predict species from input features.
- `POST /retrain/`: Retrain the model using all data in the database.

## Monitoring

Metrics tracked:
- HTTP request count and latency.
- CRUD operation counts (Create, Read, Update, Delete).
- Model retraining success/failure.
