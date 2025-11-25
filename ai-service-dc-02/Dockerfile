FROM debian:stable-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl python3 python3-pip

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

COPY requirements.txt .
RUN pip3 install -r requirements.txt

COPY . .

# Expose FastAPI port
EXPOSE 8000

# Start Ollama + API server
CMD ollama serve & sleep 5 && uvicorn app.main:app --host 0.0.0.0 --port 8000
