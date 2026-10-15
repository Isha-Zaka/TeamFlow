from fastapi import FastAPI

app = FastAPI(
    title="TeamFlow API",
    description="A Project and Task Management API for teams",
    version="1.0.0"
            )

@app.get("/health")
def get_health():
    return {"status": "healthy"}