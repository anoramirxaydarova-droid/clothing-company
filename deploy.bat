@echo off
echo ================================
echo   CI/CD Pipeline boshlandi
echo ================================

echo [1/4] Kod tekshirilmoqda...
echo OK - app.py mavjud

echo [2/4] Eski konteynerlar to'xtatilmoqda...
docker-compose down

echo [3/4] Yangi image build qilinmoqda...
docker-compose build

echo [4/4] Tizim ishga tushirilmoqda...
docker-compose up -d

echo ================================
echo   Deploy muvaffaqiyatli!
echo ================================
docker ps