# Fintech AI-Native Data Engineering Platform

Repository thực hành Final Project cho khóa học Data Engineering.

## Khởi chạy môi trường giả lập (Buổi 1)

```bash
cp .env.example .env
docker compose pull
docker compose up -d
docker compose ps
```

Cài đặt môi trường Python với `uv`:

```bash
uv sync
uv run python scripts/check_env.py
```

## Sơ đồ kiến trúc dự kiến

> TODO (Buổi 1): Vẽ sơ đồ luồng dữ liệu dự kiến của Final Project vào đây.

## Ghi chú Schema bảng `orders`

> TODO (Buổi 1): Ghi chú các cột quan trọng của bảng `public.orders`, kiểu dữ liệu và múi giờ sau khi khảo sát Postgres.
