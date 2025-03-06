FROM python:3.13-slim
WORKDIR /app
COPY . . 
RUN pip3 install --no-cache-dir -r requirements.txt
EXPOSE 8501
#CMD ["streamlit", "run", "code/Streamlit/main_app.py"]
CMD ["streamlit", "run", "code/Streamlit/main_app.py", "--server.port=8501", "--server.enableCORS=false", "--server.enableXsrfProtection=false"]
ENV PATH=“${PATH}:/root/.local/bin
#ENTRYPOINT ["streamlit", "run", "code/Streamlit/main_app.py", "--server.port=8501", "--server.address=0.0.0.0"]