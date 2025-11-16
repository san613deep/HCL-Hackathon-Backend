from fastapi import FastAPI
from app.routes import router as app_router

app = FastAPI()

app.include_router(app_router)

@app.get("/")
def home():
    return {"message": "Backend environment ready!"}
