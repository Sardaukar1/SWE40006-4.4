FROM python:3.9-slim
WORKDIR /app
COPY dice-roller.py .
ENTRYPOINT ["python", "dice-roller.py"]
