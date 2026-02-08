FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if any (usually not needed for pure python)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY . .

# Environment variables (Can be overridden at runtime)
ENV GOOGLE_API_KEY=""
ENV MODEL_NAME="gemini-2.0-flash-exp"

# Expose port
EXPOSE 8000

# Run ADK Web
CMD ["adk", "web", ".", "--port", "8000", "--host", "0.0.0.0"]
