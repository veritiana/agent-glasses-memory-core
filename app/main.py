import uvicorn
from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings
from app.db.session import Base, engine
from app.models import entities  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Agent Glasses Memory Core",
    description="Open-source demo backend for smart-glasses memory capture and agent processing.",
    version="0.1.0",
)

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host=settings.app_host, port=settings.app_port, reload=True)
