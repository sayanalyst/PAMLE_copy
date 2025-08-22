# Use Python 3.11 slim image for better performance and smaller size
FROM python:3.12-slim

# Set environment variables for Render
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=10000

# Install system dependencies required for Open3D and other packages
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for better Docker layer caching
COPY project-root/requirements.txt .

# Upgrade pip and install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the entire application
COPY . .

# Create necessary directories for uploads and data
RUN mkdir -p static/uploads/meshes static/uploads/annotations static/data static/data/saved_meshes

# Ensure proper permissions for static files
RUN chmod -R 755 static/

# Expose the port Render uses
EXPOSE 10000

# Use gunicorn with wsgi.py entry point
CMD ["gunicorn", "--bind", "0.0.0.0:10000", "--workers", "1", "--timeout", "120", "--keep-alive", "5", "project-root.wsgi:application"]