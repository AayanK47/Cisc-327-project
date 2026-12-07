FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY notification_service.py ./notification_service.py
COPY run.py ./run.py

EXPOSE 5000

CMD ["python", "run.py"]
