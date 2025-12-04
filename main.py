from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn

from app.routes import router

app = FastAPI(
    title="Celebrity Detector",
    description="AI-powered celebrity recognition and Q&A system",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routes
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
