from fastapi import FastAPI
from database import engine
from models.todo_model import Base
from routes.todo_routes import router as crud_router
from routes.user_routes import router as auth_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(crud_router, prefix="/todo")
app.include_router(auth_router, prefix="/user")

