import time
from fastapi import FastAPI, Request
from prometheus_client import make_asgi_app
from database.database import engine, Base
from routes import crud_routes, ml_routes
from monitoring.metrics import REQUEST_COUNT, REQUEST_LATENCY

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Iris MLOps API",
    description="A complete MLOps pipeline with FastAPI, MySQL, Prometheus, and Grafana.",
    version="1.0.0"
)

# Middleware for monitoring
@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = time.time()
    endpoint = request.url.path
    method = request.method
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    status_code = response.status_code
    
    # Record metrics
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, http_status=status_code).inc()
    REQUEST_LATENCY.labels(method=method, endpoint=endpoint).observe(process_time)
    
    return response

# Include routers
app.include_router(crud_routes.router)
app.include_router(ml_routes.router)

# Prometheus metrics endpoint
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

@app.get("/")
async def root():
    return {
        "message": "Welcome to the Iris MLOps API!",
        "docs": "/docs",
        "metrics": "/metrics"
    }
