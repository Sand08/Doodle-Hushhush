FROM python:3.13-slim

WORKDIR /app

# Copy all project files into the container
COPY . .

# Install required Python packages
RUN pip3 install --no-cache-dir -r requirements.txt

# Expose the default Streamlit port
EXPOSE 8501

# Fix the PATH environment variable with straight quotes
ENV PATH="${PATH}:/root/.local/bin"

# Run Streamlit binding to 0.0.0.0 on port 8501
CMD ["streamlit", "run", "code/Streamlit/main_app.py", "--server.port=8501", "--server.address=0.0.0.0","--browser.serverAddress=localhost", "--server.enableCORS=false", "--server.enableXsrfProtection=false"]