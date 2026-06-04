from prometheus_client import Counter, Histogram, Summary

# Generic HTTP metrics
REQUEST_COUNT = Counter(
    "http_request_total", "Total HTTP Requests", ["method", "endpoint", "http_status"]
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds", "HTTP Request Latency", ["method", "endpoint"]
)

# CRUD specific metrics
CRUD_OPERATIONS = Counter(
    "crud_operations_total", "Total CRUD Operations", ["operation", "status"]
)

# ML specific metrics
MODEL_TRAINING = Counter(
    "model_training_total", "Total Model Training Attempts", ["status"]
)
PREDICTION_COUNT = Counter(
    "prediction_total", "Total Predictions Made", ["species"]
)
