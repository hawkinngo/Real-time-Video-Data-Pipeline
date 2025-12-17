# Sử dụng Python 3.10 bản slim cho nhẹ (trên nền Debian)
FROM python:3.10-slim

# Thiết lập biến môi trường
# 1. Không tạo file .pyc (rác)
# 2. Log in ra ngay lập tức (quan trọng để debug NVR)
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Thiết lập thư mục làm việc
WORKDIR /app

# --- QUAN TRỌNG: Cài đặt các thư viện hệ thống cần thiết ---
# opencv cần: libgl1, libglib2.0
# Recorder cần: ffmpeg (để Python gọi subprocess)
# curl/ping: để debug mạng nếu cần
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy file requirements trước để tận dụng Docker Cache
COPY requirements.txt .

# Cài đặt thư viện Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ code vào
COPY . .

# Mở port 5000 (Documentation purpose)
EXPOSE 5000

# Chạy App
CMD ["python", "main.py"]