# app/main.py
from fastapi import FastAPI
from .db import engine, Base
from .routers import users  # and posts

# Create DB tables (for dev only; use Alembic for production)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + SQLAlchemy demo")

app.include_router(users.router)
# app.include_router(posts.router)
