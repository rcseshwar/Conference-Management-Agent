# Use official Python image
FROM python:3.11-slim

# Set environment
ENV PYTHONUNBUFFERED=True
ENV PORT=8080

# Working directory
WORKDIR /app

# Copy requirement and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all source
COPY . .

# Run the app
CMD ["python", "main.py"]
