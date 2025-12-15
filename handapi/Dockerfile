FROM python:3.10-slim

RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY . /app/

RUN pip install --upgrade pip \
    && pip install -r requirements.txt \
    && pip uninstall sounddevice -y || true

CMD ["python", "-m", "daphne","-b","0.0.0.0", "-p", "8000", "handapi.asgi:application"]
