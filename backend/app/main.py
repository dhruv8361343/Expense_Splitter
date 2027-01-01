from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import CORS_ORIGINS
from .database import Base, engine


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # fine for a project this size. A bigger app would use Alembic migrations.
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Hostel Expense Splitter", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition"],
)


@app.get("/api/health")
def health():
    return {"ok": True}
