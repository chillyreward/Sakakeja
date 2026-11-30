"""
SakaKeja Backend Application Entry Point
FastAPI application with CORS support, mounted routes under /api,
and automatic OpenAPI documentation (/docs).
"""
import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Ensure project root is in path
root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))

from backend.config import Config
from backend.routes.auth_routes import router as auth_router
from backend.routes.accommodation_routes import router as accommodation_router
from backend.routes.request_routes import router as request_router
from backend.routes.institution_routes import router as institution_router
from backend.routes.admin_routes import router as admin_router

app = FastAPI(
    title="SakaKeja API",
    description="University Student Accommodation Management Backend (OOP1 Project)",
    version="1.0.0",
)

# Enable Cross-Origin Resource Sharing (CORS) for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount all API routers under the /api prefix expected by frontend/js/core/api.js
app.include_router(auth_router, prefix="/api")
app.include_router(accommodation_router, prefix="/api")
app.include_router(request_router, prefix="/api")
app.include_router(institution_router, prefix="/api")
app.include_router(admin_router, prefix="/api")

# Mount frontend directory for optional direct local serving
frontend_dir = root_dir / "frontend"
if frontend_dir.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")


@app.get("/")
def root():
    return {
        "project": "SakaKeja",
        "description": "Student Accommodation Management System",
        "status": "online",
        "database": "MySQL Connected",
        "api_docs": "/docs",
        "frontend_url": "/static/index.html",
    }


@app.get("/api/health")
def health_check():
    from backend.db.connection import DatabaseConnection
    db_ok = DatabaseConnection.test_connection()
    return {"status": "healthy" if db_ok else "unhealthy", "database_connected": db_ok}


if __name__ == "__main__":
    import uvicorn
    print(f"Starting SakaKeja Backend on http://{Config.SERVER_HOST}:{Config.SERVER_PORT}")
    print(f"API Documentation available at http://localhost:{Config.SERVER_PORT}/docs")
    print(f"Frontend available at http://localhost:{Config.SERVER_PORT}/static/index.html")
    uvicorn.run("backend.main:app", host=Config.SERVER_HOST, port=Config.SERVER_PORT, reload=True)
