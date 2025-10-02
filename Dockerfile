
# Simple Dockerfile for the Flask prediction API
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python", "predict_api.py"]
