import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import router

# In production set ALLOWED_ORIGINS env var to your frontend URL, e.g.:
# ALLOWED_ORIGINS=https://your-app.vercel.app
_origins_env = os.getenv("ALLOWED_ORIGINS", "http://localhost:4200")
ALLOWED_ORIGINS = [o.strip() for o in _origins_env.split(",")]

app = FastAPI(title="Stock Tracker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(router)
