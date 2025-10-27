FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install flask ansible docker
CMD ["python", "webhook.py"]
