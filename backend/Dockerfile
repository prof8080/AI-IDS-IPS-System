# backend/Dockerfile
# استخدام صورة Python أساسية مع حزمة Scapy
FROM python:3.11-slim

# تثبيت الحزم اللازمة لـ Scapy (libpcap)
RUN apt-get update && apt-get install -y \
    libpcap-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# نسخ ملف المتطلبات وتثبيتها
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# نسخ باقي ملفات التطبيق
COPY app/ app/

# إضافة ملفات البيانات والنماذج (يجب أن تكون موجودة)
# سيتم ربطها عبر volumes في docker-compose
# COPY data/ data/
# COPY ml_models/ ml_models/

# الأمر الافتراضي لتشغيل الخادم
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]