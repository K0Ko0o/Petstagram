# Base image
FROM python:3.12-slim

# Prevent Python from buffering stdout/stderr in container logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Create app directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements separately for caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose port for internal container use
EXPOSE 8000

# Gunicorn command (confirm wsgi module matches your inner project package)
CMD ["gunicorn", "--workers", "3", "--bind", "0.0.0.0:8000", "workshop_djangobasics.wsgi:application"]