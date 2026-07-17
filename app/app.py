from contextlib import asynccontextmanager
from app.infostructure.db.database import connect, disconnect
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(_: FastAPI):
    await connect()
    yield
    await disconnect()


app = FastAPI(
    lifespan=lifespan,
)
