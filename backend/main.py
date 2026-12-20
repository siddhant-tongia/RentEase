import os
from fastapi import FastAPI
from database.connection import check_database_connection,create_indexes
from routes.health import router as health_router
from routes.auth import router as auth_router
from routes.properties import router as property_router
from routes.admin import router as admin_router
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()


@asynccontextmanager 
async def lifespan(app: FastAPI):
    await check_database_connection()
    await create_indexes()
    yield

app = FastAPI(title="RentEase API",lifespan=lifespan)

origins = [
    os.getenv("FRONTEND_URL","http://localhost:5173"),
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(property_router)
app.include_router(admin_router)


