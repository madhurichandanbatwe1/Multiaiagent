
# Step 1: Use Python 3.10 as the base image
FROM python:3.10-slim

# Step 2: Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Step 3: Set working directory
WORKDIR /app

# Step 4: Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Step 5: Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Step 6: Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Step 7: Copy application source code
COPY . .

# Step 8: Install the project in editable mode
RUN pip install --no-cache-dir -e .

# Step 9: Expose application ports
EXPOSE 8501
EXPOSE 9999

# Step 10: Start backend and frontend using launcher
CMD ["python", "run.py"]

