# TODO (Buổi 8): Hoàn thiện Dockerfile sử dụng uv / python:3.11-slim, non-root user và layer caching.
FROM python:3.11-slim

WORKDIR /app

# 1. Cài đặt uv hoặc copy pyproject.toml + uv.lock để tận dụng Docker layer caching
# 2. Cài đặt dependencies (--no-dev)
# 3. Copy source code ingestion/
# 4. Tạo và chuyển sang non-root user

ENTRYPOINT ["python", "-m", "ingestion.run"]
