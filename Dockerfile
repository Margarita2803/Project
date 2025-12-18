FROM python:3.12-slim-bullseye

WORKDIR /code

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "--bind", ":8000", "matchapp.wsgi"]