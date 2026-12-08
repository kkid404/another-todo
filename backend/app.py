from fastapi import FastAPI
from contextlib import asynccontextmanager

import data.user as user_data
from routes import auth
from data.data import pgpool

@asynccontextmanager
async def lifespan(app: FastAPI):
    await pgpool.open()
    yield
    await pgpool.close()

app = FastAPI(lifespan=lifespan)

app.include_router(auth.router)

@app.get("/")
async def read_root():
    return await user_data.check_exist()


