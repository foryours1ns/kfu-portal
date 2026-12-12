# Между парами

Студенческий портал КФУ: карта заведений рядом с университетом с отзывами и рейтингом, лента мемов с голосованием и комментариями, профили студентов и уведомления.

Учебный проект по дисциплине «Современные технологии разработки ПО».

## Стек

- Python 3.13, Django 5.2, SQLite
- HTML, CSS, JavaScript
- Leaflet + OpenStreetMap (без API-ключей)

## Локальный запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata places
python manage.py createsuperuser
python manage.py runserver
```

Сайт откроется по адресу http://127.0.0.1:8000/, админка — http://127.0.0.1:8000/admin/.

## Тесты

```bash
python manage.py test
```

## Переменные окружения для продакшена

По умолчанию проект запускается в режиме разработки (`DJANGO_DEBUG=True`). При деплое задайте переменные окружения:

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY` — длинный случайный секретный ключ (обязателен при `DJANGO_DEBUG=False`)
- `DJANGO_ALLOWED_HOSTS` — домены через запятую, например `example.pythonanywhere.com`
- `DJANGO_CSRF_TRUSTED_ORIGINS` — доверенные адреса с протоколом через запятую, например `https://example.pythonanywhere.com`

После настройки выполните сборку статики:

```bash
python manage.py collectstatic --noinput
```

На хостинге (например, PythonAnywhere) настройте раздачу `/static/` из папки `staticfiles/` и `/media/` из папки `media/`.
