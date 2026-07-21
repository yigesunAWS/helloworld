# Minimal image: Python stdlib only, no third-party dependencies.
FROM python:3.12-slim

WORKDIR /app
COPY app.py .

# Run as a non-root user for safety.
RUN useradd --create-home --uid 10001 appuser
USER appuser

ENV HOST=0.0.0.0 \
    PORT=8080
EXPOSE 8080

CMD ["python", "app.py"]
