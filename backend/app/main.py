from fastapi import FastAPI

app = FastAPI(
    title="AI Source Code Analyzer",
    version="1.0.0",
    description="Backend API for AI Source Code Analyzer"
)


@app.get("/")
def home():
    return {
        "message": "Backend is running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }