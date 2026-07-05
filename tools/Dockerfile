FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip

# install kokoro + deps
RUN pip install kokoro soundfile numpy

COPY tts.py /app/tts.py

CMD ["python", "tts.py"]