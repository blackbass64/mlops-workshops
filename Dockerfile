FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir fastapi==0.136.3 pydantic==2.12.5 uvicorn
COPY reference/service.py .
USER 10001
CMD ["python", "-m", "uvicorn", "service:app", "--host", "0.0.0.0", "--port", "8080"]
