# KR4 FastAPI

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Если виртуальное окружение создалось через MSYS/POSIX Python, активация будет такой:

```bash
.venv\bin\Activate.ps1
pip install -r requirements.txt
```

## Миграции БД

Применить миграции:

```bash
alembic upgrade head
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

Документация API доступна на `http://127.0.0.1:8000/docs`.

## Проверка основной функциональности

Пользовательские исключения:

```bash
curl "http://127.0.0.1:8000/check-condition?value=3"
curl "http://127.0.0.1:8000/custom-resource/999"
```

Кастомная валидация:

```bash
curl -X POST "http://127.0.0.1:8000/validate-user" -H "Content-Type: application/json" -d "{\"username\":\"vasya\",\"age\":17,\"email\":\"not-email\",\"password\":\"123\"}"
```

CRUD для пользователей в памяти:

```bash
curl -X POST "http://127.0.0.1:8000/users" -H "Content-Type: application/json" -d "{\"username\":\"petya\",\"age\":21}"
curl "http://127.0.0.1:8000/users/1"
curl -X DELETE "http://127.0.0.1:8000/users/1"
```

Список продуктов из БД:

```bash
curl "http://127.0.0.1:8000/products"
```

## Тесты

Запустить все тесты:

```bash
pytest
```