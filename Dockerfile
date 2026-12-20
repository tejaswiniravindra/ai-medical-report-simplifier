# Stage 1: Build React + Vite + Three.js Frontend
FROM node:20-slim AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci --no-audit --no-fund
COPY frontend/ ./
ARG VITE_API_ORIGIN=""
ENV VITE_API_ORIGIN=${VITE_API_ORIGIN}
RUN npm run build

# Stage 2: Python 3.11 + Tesseract OCR + Flask + Gunicorn Backend
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SERVE_FRONTEND_DIST=true \
    ALLOW_VERCEL_PREVIEWS=true \
    FLASK_ENV=production

# System dependencies for PyMuPDF, OpenCV, Pillow, and Tesseract OCR (English, Kannada, Hindi)
RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr \
    tesseract-ocr-eng \
    tesseract-ocr-kan \
    tesseract-ocr-hin \
    libgl1 \
    libglib2.0-0 \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY sample_reports/ ./sample_reports/
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist

RUN mkdir -p /app/backend/storage/uploads /app/backend/storage/outputs /app/backend/storage/temp /app/backend/instance

EXPOSE 5000

CMD ["sh", "-c", "gunicorn --workers 2 --threads 4 --timeout 180 --bind 0.0.0.0:${PORT:-5000} backend.app.main:app"]

