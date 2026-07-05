# 1. Use an official clean lightweight Python image from the web
FROM python:3.12-slim

# 2. Set the working directory inside the Linux container container
WORKDIR /app

# 3. Copy our requirements file first to take advantage of Docker caching
COPY requirements.txt .

# 4. Install all required Python packages cleanly with no cache savings
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of our application files into the container
COPY . .

# 6. Expose the port Streamlit will listen on (Google Cloud Run defaults to 8080)
EXPOSE 8080

# 7. Start Streamlit and explicitly force it to run on port 8080 and accept external cloud traffic
CMD ["streamlit", "run", "main.py", "--server.port=8080", "--server.address=0.0.0.0"]