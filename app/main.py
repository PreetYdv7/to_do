from fastapi import FastAPI
from database.database import engine
from model.models import Base
from routers import task, users, login
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(login.router)
app.include_router(task.router)


