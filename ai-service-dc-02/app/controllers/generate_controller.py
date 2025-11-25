from fastapi import APIRouter
from app.services.ollama_service import generate_answer

router = APIRouter(prefix="/api/ai", tags=["AI Generator"])


@router.post("/generate")
async def generate_question(data: dict):
    prompt = data.get("prompt")

    if not prompt:
        return {"success": False, "error": "Prompt is required"}

    response = generate_answer(prompt)

    if not response:
        return {"success": False, "error": "Failed generating AI response"}

    return {"success": True, "response": response}


@router.get("/health")
async def health_check():
    return {"status": "running", "model": "qwen2.5:7b"}
