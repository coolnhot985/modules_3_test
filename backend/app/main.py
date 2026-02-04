from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core import get_settings, init_db

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for startup and shutdown.
    """
    # Startup
    await init_db()
    yield
    # Shutdown (cleanup if needed)


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API for monitoring and managing firewall logs",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "status": "ok",
        "message": f"{settings.app_name} API is running",
        "version": settings.app_version,
        "docs": "/docs"
    }


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "database": "connected"
    }


# API version information
@app.get("/api/v1")
async def api_v1_info():
    """API v1 information and available endpoints."""
    return {
        "version": "1.0",
        "endpoints": {
            "logs": "/api/v1/logs",
            "users": "/api/v1/users",
            "settings": "/api/v1/settings"
        }
    }


# Future routers will be included here
# app.include_router(logs_router, prefix="/api/v1/logs", tags=["logs"])
# app.include_router(users_router, prefix="/api/v1/users", tags=["users"])
# app.include_router(settings_router, prefix="/api/v1/settings", tags=["settings"])
