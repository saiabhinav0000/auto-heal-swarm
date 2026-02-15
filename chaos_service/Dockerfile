FROM python:3.9-slim

WORKDIR /app
COPY app.py .

RUN pip install flask

RUN touch /var/log/chaos_app.log && chmod 666 /var/log/chaos_app.log

CMD ["python", "app.py"]

