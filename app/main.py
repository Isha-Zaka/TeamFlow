from fastapi import FastAPI

from app.api.routes import users, projects

app = FastAPI(
    title="TeamFlow API",
    description="A Project and Task Management API for teams",
    version="1.0.0"
            )

@app.get("/health")
def get_health():
    return {"status": "healthy"}


app.include_router(users.router)
app.include_router(projects.router)