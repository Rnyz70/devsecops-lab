FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN useradd -m appuser
USER appuser
EXPOSE 8000
CMD ["python3", "app.py"]
