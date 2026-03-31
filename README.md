# Django Todo App — Docker Deployment Demo

A simple Todo application built with Django, containerized with Docker.
This project demonstrates how to deploy a Django application using Docker and Docker Compose.

---

## Project Structure

```
django-docker-demo/
├── app/              # Django app (models, views, urls, templates)
├── project/          # Django project settings
├── Dockerfile        # Docker image definition
├── docker-compose.yml
├── requirements.txt
└── manage.py
```

---

## Running with Docker Compose (recommended)

```bash
# Build and start the container
docker-compose up --build

# Run migrations (first time only)
docker-compose exec web python manage.py migrate

# Visit the app
http://localhost:8000
```

---

## Running with Docker (manual)

```bash
# Build the image
docker build -t django-todo .

# Run migrations and start
docker run -p 8000:8000 django-todo python manage.py migrate
docker run -p 8000:8000 django-todo
```

---

## Running locally (without Docker)

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## Tech Stack

- Python 3.11
- Django 4.2
- Gunicorn (production WSGI server)
- SQLite (database)
- Docker & Docker Compose
