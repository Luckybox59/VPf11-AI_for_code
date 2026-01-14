"""
Главный файл FastAPI приложения - Математический калькулятор
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_redoc_html
from routes import operations

# Создание экземпляра FastAPI приложения
# Отключаем стандартный redoc_url, используем кастомный с рабочим CDN
app = FastAPI(
    title="Математический калькулятор API",
    description="REST API для выполнения различных математических операций",
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None,  # Отключаем стандартный, используем кастомный
    openapi_url="/openapi.json"
)

# Настройка CORS для возможности обращения с фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутов
app.include_router(operations.router)


# Кастомный эндпоинт для ReDoc с рабочим CDN (unpkg.com)
@app.get("/redoc", include_in_schema=False)
async def redoc_html_custom(request: Request):
    """
    Кастомный эндпоинт ReDoc с рабочим CDN unpkg.com
    Использует версию 2.1.3 вместо @next для стабильности
    """
    root_path = request.scope.get("root_path", "").rstrip("/")
    openapi_url = root_path + app.openapi_url
    return get_redoc_html(
        openapi_url=openapi_url,
        title=app.title + " - ReDoc",
        redoc_js_url="https://unpkg.com/redoc@2.1.3/bundles/redoc.standalone.js",
        redoc_favicon_url="",  # Убираем проблемный favicon
        with_google_fonts=False  # Отключаем Google Fonts для избежания проблем
    )


@app.get("/", tags=["Информация"])
async def root():
    """Корневой эндпоинт с информацией об API"""
    return {
        "message": "Добро пожаловать в API математического калькулятора!",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "available_operations": [
            "add - сложение",
            "subtract - вычитание",
            "multiply - умножение",
            "divide - деление",
            "power - возведение в степень",
            "sqrt - квадратный корень",
            "root - корень n-й степени",
            "factorial - факториал",
            "log - логарифм",
            "sum - сумма нескольких чисел",
            "product - произведение нескольких чисел",
            "average - среднее арифметическое",
            "modulo - остаток от деления",
            "abs - абсолютное значение",
            "sin - синус",
            "cos - косинус",
            "tan - тангенс"
        ]
    }


@app.get("/health", tags=["Информация"])
async def health_check():
    """Проверка работоспособности сервера"""
    return {"status": "ok", "message": "Сервер работает"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
