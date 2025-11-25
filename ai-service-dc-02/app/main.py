
from fastapi import FastAPI
from app.controllers.generate_controller import router

app = FastAPI(
    title="AI Question Generator Service",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {"message": "AI Service Online ✅"}
