import subprocess
import time
import requests
from app.utils.logger import logger

MODEL = "qwen2.5:7b-instruct-q4_K_M"
OLLAMA_URL = "http://localhost:11434/api/generate"


def start_ollama():
    """Start Ollama daemon if not running."""
    try:
        requests.get("http://localhost:11434", timeout=1)
        logger.info("✅ Ollama already running")
        return
    except Exception:
        logger.info("⚠️ Ollama not running — starting server...")

    subprocess.Popen(["ollama", "serve"])
    time.sleep(4)

    logger.info("✅ Ollama server started")


def ensure_model():
    """Check & download model if missing."""
    result = subprocess.run(["ollama", "list"], capture_output=True, text=True)

    if MODEL not in result.stdout:
        logger.info(f"⬇️ Pulling Ollama Model: {MODEL}")
        pull = subprocess.run(["ollama", "pull", MODEL], capture_output=True, text=True)

        if pull.returncode != 0:
            logger.error(pull.stderr)
            raise Exception("❌ Failed pulling model")
    else:
        logger.info(f"✅ Model {MODEL} already installed")


def generate_answer(prompt: str):
    """Generate AI response using Ollama."""
    start_ollama()
    ensure_model()

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=600)

    if response.status_code != 200:
        return None

    return response.json().get("response")
