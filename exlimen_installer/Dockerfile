FROM python:3.13-alpine
WORKDIR /app
COPY server.py /app/server.py
COPY release /app/release
ENV PYTHONDONTWRITEBYTECODE=1
RUN python -m compileall -q /app && find /app -type d -name __pycache__ -exec rm -rf {} +
CMD ["python", "-u", "/app/server.py"]
