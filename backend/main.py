"""
FastAPI Main Application
Provides REST API endpoints for the health monitoring system
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from scheduler import HealthCheckScheduler
from monitor import APIStatus
from typing import List


# Global scheduler instance
health_scheduler = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    global health_scheduler
    
    # Startup
    health_scheduler = HealthCheckScheduler()
    health_scheduler.start()
    print("✅ Health monitoring started")
    
    yield
    
    # Shutdown
    if health_scheduler:
        health_scheduler.stop()
    print("🛑 Health monitoring stopped")


# Create FastAPI app
app = FastAPI(
    title="API Health Monitor",
    description="Monitor the health status of multiple APIs",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "API Health Monitor",
        "version": "1.0.0",
        "endpoints": {
            "health": "/api/health",
            "status": "/api/status/{api_name}",
            "docs": "/docs"
        }
    }


@app.get("/api/health", response_model=List[APIStatus])
async def get_all_health_status():
    """Get health status of all monitored APIs"""
    if health_scheduler:
        return health_scheduler.monitor.get_all_statuses()
    return []


@app.get("/api/status/{api_name}", response_model=APIStatus)
async def get_api_status(api_name: str):
    """Get health status of a specific API"""
    if health_scheduler:
        status = health_scheduler.monitor.get_status(api_name)
        if status:
            return status
    
    return {
        "name": api_name,
        "url": "",
        "status": "unknown",
        "last_checked": "",
        "error_message": "API not found in monitoring list"
    }


@app.get("/api/config")
async def get_config():
    """Get current monitoring configuration"""
    if health_scheduler:
        return health_scheduler.config
    return {"apis": [], "check_interval_seconds": 30}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
