# Математический калькулятор API

REST API сервер на FastAPI для выполнения различных математических операций.

## Возможности

API поддерживает следующие математические операции:

- **Базовые операции**: сложение, вычитание, умножение, деление
- **Степени и корни**: возведение в степень, квадратный корень, корень n-й степени
- **Логарифмы**: логарифм по произвольному основанию
- **Факториал**: вычисление факториала числа
- **Тригонометрия**: синус, косинус, тангенс (углы в радианах)
- **Множественные операции**: сумма, произведение, среднее арифметическое нескольких чисел
- **Дополнительно**: остаток от деления, абсолютное значение

## Структура проекта

```
.
├── main.py                 # Главный файл приложения
├── requirements.txt        # Зависимости проекта
├── models/
│   └── schemas.py         # Модели данных (Pydantic)
├── routes/
│   └── operations.py      # Роуты API
└── utils/
    └── calculator.py      # Утилиты для вычислений
```

## Установка

1. **Убедитесь, что у вас установлен Python 3.8+**

2. **Создайте виртуальное окружение (рекомендуется):**

```bash
python -m venv venv
```

3. **Активируйте виртуальное окружение:**

   - Windows:
   ```bash
   venv\Scripts\activate
   ```

   - Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Установите зависимости:**

```bash
pip install -r requirements.txt
```

## Запуск сервера

### Вариант 1: Через uvicorn напрямую

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Вариант 2: Через Python

```bash
python main.py
```

### Вариант 3: С указанием хоста и порта

```bash
uvicorn main:app --host 127.0.0.1 --port 8000
```

После запуска сервер будет доступен по адресу: `http://localhost:8000`

## Запуск через Docker

### Требования
- Установленный Docker

### Сборка образа

```bash
docker build -t math-calculator-api .
```

### Запуск контейнера

```bash
docker run -d -p 8000:8000 --name math-api math-calculator-api
```

Или с автоматическим перезапуском:

```bash
docker run -d -p 8000:8000 --restart unless-stopped --name math-api math-calculator-api
```

### Просмотр логов

```bash
docker logs math-api
```

Или в реальном времени:

```bash
docker logs -f math-api
```

### Остановка контейнера

```bash
docker stop math-api
```

### Удаление контейнера

```bash
docker rm math-api
```

### Удаление образа

```bash
docker rmi math-calculator-api
```

### Проверка работы

После запуска контейнера сервер будет доступен по адресу: `http://localhost:8000`

## Документация API

FastAPI автоматически генерирует интерактивную документацию:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Примеры использования

### 1. Сложение двух чисел

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/add" \
     -H "Content-Type: application/json" \
     -d '{"a": 10, "b": 5}'
```

**Ответ:**
```json
{
  "result": 15.0,
  "operation": "сложение"
}
```

### 2. Деление

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/divide" \
     -H "Content-Type: application/json" \
     -d '{"a": 20, "b": 4}'
```

**Ответ:**
```json
{
  "result": 5.0,
  "operation": "деление"
}
```

### 3. Возведение в степень

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/power" \
     -H "Content-Type: application/json" \
     -d '{"base": 2, "exponent": 8}'
```

**Ответ:**
```json
{
  "result": 256.0,
  "operation": "возведение в степень"
}
```

### 4. Квадратный корень

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/sqrt" \
     -H "Content-Type: application/json" \
     -d '{"number": 25}'
```

**Ответ:**
```json
{
  "result": 5.0,
  "operation": "квадратный корень"
}
```

### 5. Корень n-й степени

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/root" \
     -H "Content-Type: application/json" \
     -d '{"number": 27, "degree": 3}'
```

**Ответ:**
```json
{
  "result": 3.0,
  "operation": "корень 3.0-й степени"
}
```

### 6. Сумма нескольких чисел

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/sum" \
     -H "Content-Type: application/json" \
     -d '{"numbers": [1, 2, 3, 4, 5]}'
```

**Ответ:**
```json
{
  "result": 15.0,
  "operation": "сумма"
}
```

### 7. Факториал

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/factorial" \
     -H "Content-Type: application/json" \
     -d '{"number": 5}'
```

**Ответ:**
```json
{
  "result": 120.0,
  "operation": "факториал"
}
```

### 8. Логарифм

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/log" \
     -H "Content-Type: application/json" \
     -d '{"a": 100, "b": 10}'
```

**Ответ:**
```json
{
  "result": 2.0,
  "operation": "логарифм"
}
```

### 9. Синус (угол в радианах)

**Запрос:**
```bash
curl -X POST "http://localhost:8000/api/calculate/sin" \
     -H "Content-Type: application/json" \
     -d '{"number": 1.5708}'
```

**Ответ:**
```json
{
  "result": 0.9999999999999999,
  "operation": "синус"
}
```

## Использование через Python

```python
import requests

# Сложение
response = requests.post(
    "http://localhost:8000/api/calculate/add",
    json={"a": 10, "b": 5}
)
print(response.json())  # {"result": 15.0, "operation": "сложение"}

# Умножение
response = requests.post(
    "http://localhost:8000/api/calculate/multiply",
    json={"a": 7, "b": 8}
)
print(response.json())  # {"result": 56.0, "operation": "умножение"}
```

## Обработка ошибок

API возвращает понятные сообщения об ошибках:

- **Деление на ноль**: `{"detail": "Деление на ноль невозможно"}`
- **Корень из отрицательного числа**: `{"detail": "Нельзя извлечь квадратный корень из отрицательного числа"}`
- **Некорректные данные**: стандартные ошибки валидации Pydantic

## Технологии

- **FastAPI** - современный веб-фреймворк для создания API
- **Pydantic** - валидация данных
- **Uvicorn** - ASGI сервер
- **Python 3.8+** - язык программирования

## Лицензия

Этот проект создан в образовательных целях.
