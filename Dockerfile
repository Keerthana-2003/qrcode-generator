# Use a small Python base
FROM python:3.12-slim-bullseye

# Set working directory
WORKDIR /app

# Prevent Python from writing .pyc files to disk and enable stdout/stderr buffering
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy requirements & install
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root user and app directories
RUN useradd -m myuser \
    && mkdir -p /app/qr_codes /app/logs \
    && chown -R myuser:myuser /app

# Copy app files as non-root owner
COPY --chown=myuser:myuser . .

# Switch to non-root user
USER myuser

# Expose port and default env
ENV QR_DIR=/app/qr_codes
ENV LOG_DIR=/app/logs
ENV DEFAULT_URL=https://github.com/kaw393939
ENV PORT=8080

EXPOSE 8080

ENTRYPOINT ["python", "main.py"]
CMD []
