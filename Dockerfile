# ใช้ Python 3.10 แบบ Slim เพื่อให้ Image ขนาดเล็กรันเร็ว
FROM python:3.10-slim

# ตั้งค่า Working Directory ใน Container
WORKDIR /app

# ก๊อปปี้ requirements.txt เข้าไปก่อนเพื่อ Optimize Caching ของ Docker
COPY requirements.txt .

# ติดตั้ง Libraries ตามที่กำหนด
RUN pip install --no-cache-dir -r requirements.txt

# ก๊อปปี้ไฟล์โปรเจกต์ทั้งหมดเข้าไป (โค้ด + โมเดล)
COPY . .

# เปิดพอร์ต 8000 ให้คนภายนอกเรียกใช้ได้
EXPOSE 8000

# รัน FastAPI ด้วย Uvicorn Server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]