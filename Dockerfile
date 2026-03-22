# Dockerfile para o projeto Django
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copia o requirements e instala dependencias
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && \
    pip install -r /app/requirements.txt

# Copia o restante do código
COPY . /app

# Coleta arquivos estáticos
RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "concessionaria.wsgi:application", "--bind", "0.0.0.0:8000"]
