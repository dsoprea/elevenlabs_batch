FROM python:3.12-slim-bookworm

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml /app/pyproject.toml
COPY src/ /app/src/

RUN python -m pip install --no-cache-dir -e /app

ENTRYPOINT ["ellb"]
CMD ["-h"]