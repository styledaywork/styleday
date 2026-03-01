from fastapi import FastAPI
from app.database.session import engine
from app.models.user import Base
# from app.routes import user
from app.database.session import get_db
from app.routers import user
from app.database.session import get_db

app = FastAPI(title="Fashion AI Backend")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Backend is running"}

app.include_router(user.router)