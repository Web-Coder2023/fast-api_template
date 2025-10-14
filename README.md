# FastAPI Project Deployment

## 🚀 Быстрый старт (после копирования на сервер)

1. Установи зависимости:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Установи и запусти systemd-сервис:
```bash
make service-install
```

3. Проверка:
```bash
sudo systemctl status fastapi
```