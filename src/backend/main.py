from fastapi import FastAPI
from src.backend.auth import router as auth_router


app = FastAPI(
    title="Smart Email Classifier API",
    description="Backend API for email classification and management.",
    version="1.0.0",
)

app.include_router(auth_router)

@app.get("/health")
def health_check():
    """
    Health check endpoint to verify that the API is running.
    """
    return {"status": "healthy"}