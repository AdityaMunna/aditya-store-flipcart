FROM python:3.14-slim

WORKDIR /app

COPY . .

ENV PIP_DEFAULT_TIMEOUT=180 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

RUN pip install --retries 15 -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]


















