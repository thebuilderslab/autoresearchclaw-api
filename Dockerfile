FROM python:3.11-slim
WORKDIR /app
COPY research.py .
EXPOSE 8080
CMD ["python", "research.py"]
