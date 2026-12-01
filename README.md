# Fintech AI-Native Data Engineering Platform

Starter repository cho bài tập thực hành và Final Project.

## 1. Tạo repository cá nhân

1. Truy cập https://github.com/BK-Fintech/fintech-de-template và bấm **Fork** (hoặc **Use this template**) để tạo repository riêng dưới tài khoản GitHub cá nhân của bạn.
2. Clone repository cá nhân về máy và cấu hình remote `upstream` trỏ về repository gốc của khóa học:

```bash
git clone git@github.com:<repo-cua-ban> fintech-de
cd fintech-de
git remote add upstream https://github.com/BK-Fintech/fintech-de-template.git
git remote -v
```

## 2. Khởi chạy môi trường

Sao chép file biến môi trường mẫu và bật các dịch vụ giả lập (`postgres`, `rustfs`, `mock-payment-api`):

```bash
cp .env.example .env
docker compose pull
docker compose up -d
docker compose ps
```

Cài đặt môi trường Python với `uv` và kiểm tra kết nối:

```bash
uv sync
uv run python scripts/check_env.py
```

## 3. Cập nhật thay đổi từ repository gốc

Khi giảng viên cập nhật đề bài, test hoặc cấu hình mới trên repository gốc, đồng bộ về nhánh `main` cá nhân bằng các lệnh sau:

```bash
git checkout main
git fetch upstream
git merge upstream/main
git push origin main
```

Nếu gặp xung đột (conflict) khi merge, mở các file được Git đánh dấu để giữ lại phần code của bạn cùng thay đổi mới, sau đó chạy:

```bash
git add .
git commit -m "chore: sync updates from upstream"
git push origin main
```

## 4. Kiểm tra code & chạy test

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyrefly check
uv run pytest
```
