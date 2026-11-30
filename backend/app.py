from fastapi import FastAPI


import data.user as user_data
from routes import user

app = FastAPI()

app.include_router(user.router)


@app.get("/")
async def read_root():
    return len(user_data.get_all())


