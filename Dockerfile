FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install runtime dependencies first to leverage Docker layer caching.
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir mcp requests pydantic

COPY . /app

EXPOSE 8000

CMD ["python", "main.py"]
