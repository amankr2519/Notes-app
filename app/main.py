from fastapi import FastAPI
from app.core.config import settings
from app.routes.note_routes import router as note_router
from app.core.database import connect_to_mongo, close_mongo_connection
from contextlib import asynccontextmanager
from app.routes.auth_routes import router as auth_router





@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    yield
    close_mongo_connection()


app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)

app.include_router(auth_router)
app.include_router(note_router)


@app.get("/")
def root():
    return {
        "message": f"{settings.APP_NAME} is running",
        "environment": settings.ENVIRONMENT
    }
