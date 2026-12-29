FROM python:3.11-slim

WORKDIR /app

# Installer les dépendances d'abord (optimise le cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY api/ ./api/
COPY src/ ./src/
COPY models/ ./models/
COPY frontend/ ./frontend/

# Port exposé (Hugging Face Spaces attend le port 7860 par défaut)
EXPOSE 7860

CMD ["sh", "-c", "exec uvicorn api.main:app --host 0.0.0.0 --port ${PORT:-7860}"]