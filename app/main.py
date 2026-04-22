from fastapi import FastAPI
from sqlmodel import SQLModel
from app.config.db import engine
from app import models
from app.routes.item_router import items_router

SQLModel.metadata.create_all(engine)

app = FastAPI()

@app.get('/')
def home():
    return "hola estoy probando fastapi"

app.include_router(items_router)