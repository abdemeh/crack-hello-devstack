FROM python:3.11-slim

# Minimal OS deps (optional but handy)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app (kept for production image); in dev we also mount as a volume
COPY . /app
