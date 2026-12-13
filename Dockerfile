




FROM python:3.14-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir --timeout 180 --retries 15 \
    --trusted-host pypi.org \
    --trusted-host files.pythonhosted.org \
    -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]
