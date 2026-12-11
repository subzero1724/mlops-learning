
# 1. Menggunakan image Python sebagai base
FROM python:3.11-slim

# 2. Menentukan direktori kerja di container
WORKDIR /app

# 3. Menyalin file dependency
COPY requirements.txt .

# 4. Menginstal dependency
RUN pip install --no-cache-dir -r requirements.txt

# 5. Menyalin seluruh source code
COPY . .

# 6. Menjalankan aplikasi
CMD ["python", "src/main.py"]
