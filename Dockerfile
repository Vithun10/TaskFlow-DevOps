
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY app/ ./app/

# Create instance directory for SQLite
RUN mkdir -p instance

# Expose application port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
