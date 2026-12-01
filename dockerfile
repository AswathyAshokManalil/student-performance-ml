
# Use an official Python image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Streamlit default port
EXPOSE 8501

# Start Streamlit
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.address=0.0.0.0"]
