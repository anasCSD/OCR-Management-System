from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from routers.ocr import router

from database.db import engine
from database.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router)