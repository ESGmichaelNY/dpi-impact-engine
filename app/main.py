"""
DPI Impact Engine - Main Application
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="DPI Impact Engine",
    description="Digital Public Infrastructure for processing environmental and social impact data",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    """Welcome endpoint."""
    return {
        "name": "DPI Impact Engine",
        "version": "1.0.0",
        "status": "operational",
        "documentation": "/docs"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "environment": os.getenv("ENVIRONMENT", "development")
    }

# Example data ingestion endpoint
@app.post("/api/v1/ingest/submit")
async def submit_data(data: dict):
    """Submit impact data for processing."""
    return {
        "status": "received",
        "tracking_id": "demo-123",
        "message": "Data received and queued for processing"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
