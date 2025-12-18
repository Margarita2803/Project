▌ Порядок запуска приложения с Docker и Docker Compose

▌ Установите (если не установлены):

- Docker
- Docker Compose

▌ Подготовка к запуску:

1. Склонируйте репозиторий проекта:

   
Bash

   git clone https://github.com/Margarita2803/Project.git
   cd your-project-directory
   
2. Создайте .env файл для переменных окружения (пример ниже):

   
   DEBUG=True
   SECRET_KEY=your_secret_key_here
   ALLOWED_HOSTS=*
   DATABASE_URL=postgres://username:password@db:5432/dbname
   POSTGRES_USER=username
   POSTGRES_PASSWORD=password
   POSTGRES_DB=dbname
   
3. Убедитесь, что Dockerfile и docker-compose.yml подготовлены должным образом. Пример простого Dockerfile:

   
dockerfile

   FROM python:3.10-slim-bullseye

   WORKDIR /app

   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   COPY . .

   CMD ["gunicorn", "-b", ":8000", "--chdir", "/app", "project.wsgi"]
   

Пример docker-compose.yml:

YAML

version: '3'

services:
  db:
    image: postgres:latest
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes:
      - pgdata:/var/lib/postgresql/data

  web:
    build: .
    command: bash -c "python manage.py wait-for-it db:5432 && python manage.py migrate && gunicorn -b :8000 project.wsgi"
    ports:
      - "8000:8000"
    depends_on:
      - db
    volumes:
      - .:/app
    environment:
      DEBUG: ${DEBUG}
      SECRET_KEY: ${SECRET_KEY}
      ALLOWED_HOSTS: ${ALLOWED_HOSTS}
      DATABASE_URL: ${DATABASE_URL}

volumes:
  pgdata:
▌ Запуск контейнера:

1. Запустите контейнеры с помощью Docker Compose:
   
Bash

   docker-compose up -d
   

Команда создаст и запустит контейнеры приложения и базы данных.

2. Выполните миграцию модели (при первом запуске или изменениях схемы):

   
Bash

   docker-compose exec web python manage.py migrate
   
3. Создайте суперюзера (для администрирования):

   
Bash

   docker-compose exec web python manage.py createsuperuser
   
4. Приложение доступно по адресу http://localhost:8000.

▌ Завершение работы:

Чтобы остановить контейнеры и освободить ресурсы, выполните:

Bash

docker-compose down
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯
▌ Дополнительно:

- Чтобы обновить приложение, достаточно изменить исходники и вновь запустить сборку контейнеров:
  
Bash

  docker-compose build
  docker-compose up -d
