# Use a lean base image for smaller image size
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first to utilize build cache for pip install
COPY requirements.txt .

# Install all Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code (app.py, templates/, static/)
# The trailing slash (./) ensures all contents of the build context (.) 
# are copied into the /app directory
COPY . ./

# Expose the port the Flask app runs on
EXPOSE 5000

# Command to start the application
CMD ["python", "app.py"]