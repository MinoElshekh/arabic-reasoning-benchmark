# One command gives you the benchmark as a running service:
#   docker build -t arabic-reasoning-benchmark .
#   docker run -p 8000:8000 arabic-reasoning-benchmark
# then open http://localhost:8000/ and the API docs at http://localhost:8000/api/docs
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

# Dependencies first, so a change to the questions does not rebuild them.
COPY api/requirements.txt /app/api/requirements.txt
RUN pip install --no-cache-dir -r /app/api/requirements.txt

COPY . /app

# The image runs as a non-root user; nothing here needs to write to disk.
RUN useradd --create-home --uid 10001 bench && chown -R bench:bench /app
USER bench

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2).status == 200 else 1)"

CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
