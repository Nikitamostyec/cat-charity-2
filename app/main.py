from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.routes import charity_project, donation
from app.users.router import router as user_router  # ← Правильно
from app.core.db import async_engine, Base
from app.models import CharityProject, Donation, User


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(
    title="QRKot",
    description="Благотворительный фонд поддержки котиков",
    lifespan=lifespan
)

app.include_router(charity_project.router)
app.include_router(donation.router)
app.include_router(user_router)