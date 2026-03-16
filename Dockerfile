FROM python:3.11.9

WORKDIR /app

COPY . .

RUN pip install -r requirement.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]