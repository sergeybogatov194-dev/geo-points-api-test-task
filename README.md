# Geo Points API
REST API сервис для создания географических точек на карте и сообщений, привязанных к этим точкам, с возможностью поиска по радиусу.

---

## Технологический стек
- Python 3.10+
- Django 5.x
- Django REST Framework
- PostgreSQL + PostGIS
- GeoDjango
- JWT авторизация (SimpleJWT)
- drf-spectacular (Swagger / OpenAPI)

---

## Установка и запуск проекта
### 1. Клонировать репозиторий
```bash
git clone https://github.com/sergeybogatov194-dev/geo-points-api-test-task.git
cd geo-points-api-test-task
``` 

### 2. Создать и активировать виртуальное окружение
```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate  # Windows
```

### 3. Установить зависимости
```bash
pip install -r requirements.txt
```

### 4. Создать файл `.env`
```env
SECRET_KEY=your_secret_key
DEBUG=True

DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=127.0.0.1
DB_PORT=5433
```

### 5. Применить миграции
```bash
python manage.py migrate
```

### 6. Запустить сервер
```bash
python manage.py runserver
```

---

## Документация API
Swagger UI доступен по адресу:
```text
/api/docs/
```

OpenAPI схема:
```text
/api/schema/
```

---

## Авторизация
Все эндпоинты защищены и требуют JWT-токен.
Перед работой с api необходимо:
1. Запустить сервер и перейти на - http://127.0.0.1:8000/api/docs/
2. Через эндпоинт с url - `/auth/` зарегистрироваться, введя email и password
3. Через эндпоинт с url - `/auth/token/` получить access и refresh токены, введя ранее указанные email и password
4. Сохранить полученные токены и указать access токен через кнопку - `Authorize`

---

## Основные эндпоинты
### Points
- POST /api/points/ - создание точки (name, description, latitude, longitude)
- GET /api/points/search/ - поиск точек по географическим параметрам (latitude, longitude, radius)

### Messages
- POST /api/points/messages/ - создание сообщения к точке (description, point_uuid)
- GET /api/points/search/messages/ - поиск сообщений точек по географическим параметрам (latitude, longitude, radius)

---

## Тесты
Проект поддерживает написание тестов с использованием Django TestCase
Запуск тестов:
```bash
python manage.py test
```

---

## Примеры запросов (curl)
Перед запуском запросов на месте `<token>` в `-H "Authorization: Bearer <token>"` указать актуальный `access token`
### Создание точки
```bash
curl -X POST "http://127.0.0.1:8000/api/points/" \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
  "name": "У моста чисто",
  "description": "Будь аккуратны при переходе. В ночное время тут небезопасно.",
  "latitude": 10.10,
  "longitude": 20.20
}'
```

### Создание сообщения к точке
```bash
curl -X POST "http://127.0.0.1:8000/api/points/messages/" \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
  "description": "Кто-то расставил ловушки у моста, будьте аккуратны.",
  "point": point_uuid
}'
```

### Поиск точек по географическим параметрам
```bash
curl -X GET "http://127.0.0.1:8000/api/points/search/?latitude=10&longitude=20&radius=100" \
-H "Authorization: Bearer <token>"
```

### Поиск сообщений точек по географическим параметрам
```bash
curl -X GET "http://127.0.0.1:8000/api/points/search/messages/?latitude=10&longitude=20&radius=100" \
-H "Authorization: Bearer <token>"
```
