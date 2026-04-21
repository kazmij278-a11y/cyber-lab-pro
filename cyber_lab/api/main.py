"""
FastAPI Main Application
Entry point for the cyber lab REST API
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from cyber_lab.utils.logger import get_logger
from cyber_lab.utils.config import get_config
from cyber_lab.api.routes import router

# Setup logging
logger = get_logger(__name__)
CONFIG = get_config()

# Create FastAPI app
app = FastAPI(
    title="Cyber Security Learning Lab API",
    description="REST API for cybersecurity training on Kali Linux",
    version="1.0.0",
)

# Setup CORS
if CONFIG["cors_enabled"]:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Include routes
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Log startup event"""
    logger.info("Cyber Lab API starting...")
    logger.info(f"API running on {CONFIG['api_host']}:{CONFIG['api_port']}")


@app.on_event("shutdown")
async def shutdown_event():
    """Log shutdown event"""
    logger.info("Cyber Lab API shutting down...")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "cyber_lab.api.main:app",
        host=CONFIG["api_host"],
        port=CONFIG["api_port"],
        workers=CONFIG["api_workers"],
        reload=True,
    )
