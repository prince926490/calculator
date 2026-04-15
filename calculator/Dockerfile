# Use a lightweight Python base image suitable for IoT/container environments
FROM python:3.12-slim

# Set a working directory inside the container
WORKDIR /app

# Copy only the dependency file first for better caching
COPY requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source into the container
COPY . /app

# Expose Flask default port
EXPOSE 5001

# Use a non-root user for better security when possible
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

# Start the Flask app
CMD ["python", "calculator.py"]
