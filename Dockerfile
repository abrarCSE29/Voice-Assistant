# Use an official Python runtime as a parent image
FROM python:3.13-slim

# Set the working directory in the container
WORKDIR /app

# Copy the pyproject.toml file into the container
COPY pyproject.toml .

# Install system dependencies, including build tools for pyaudio
RUN apt-get update && apt-get install -y \
    libsndfile1 \
    portaudio19-dev \
    gcc \
    python3-dev \
    && pip install --no-cache-dir .[all] \
    && apt-get purge -y --auto-remove gcc python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the rest of the application code
COPY . .

# Expose port for Flask (default 5000)
EXPOSE 5000

# Command to run the application
CMD ["python", "main.py"]