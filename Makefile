run:
	gunicorn app.main:app -k uvicorn.workers.UvicornWorker --workers 4 --bind 0.0.0.0:8000

dev:
	uvicorn app.main:app --reload

setup:
	python -m venv venv && source venv/bin/activate && pip install -r requirements.txt

service-install:
	sudo cp fastapi.service /etc/systemd/system/fastapi.service && \
	sudo systemctl daemon-reload && \
	sudo systemctl enable fastapi && \
	sudo systemctl start fastapi

service-restart:
	sudo systemctl restart fastapi
