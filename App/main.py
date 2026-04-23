from fastapi import FastAPI
app = FastAPI()
data={
    "name":"CodeHelper",
    "version":"1.0.0",
    "description":"A helpful assistant for coding tasks."
}
@app.get("/")
def read_root():
    return dataimport sys
import os
# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from Engine.Route.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Autonomous Coding & Debugging Agent",
    description="An AI-powered coding assistant with file system tools and code analysis capabilities",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the AI engine routes
app.include_router(router, prefix="/api", tags=["AI Engine"])

@app.get("/")
def read_root():
    """Root endpoint with API information"""
    return {
        "name": "Autonomous Coding & Debugging Agent",
        "version": "1.0.0",
        "description": "An AI-powered coding assistant with file system tools and code analysis capabilities",
        "endpoints": {
            "File Operations": [
                "POST /api/read-file",
                "POST /api/write-file",
                "POST /api/append-file"
            ],
            "Code Operations": [
                "POST /api/edit-code",
                "POST /api/analyze-code",
                "POST /api/generate-code",
                "POST /api/debug-code",
                "POST /api/explain-code",
                "POST /api/suggest-improvements"
            ],
            "Utilities": [
                "GET /api/logs",
                "POST /api/clear-logs"
            ]
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "AI Coding Agent is running"}
