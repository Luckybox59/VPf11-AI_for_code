from pydantic import BaseModel, Field
from typing import List, Optional


class OperationRequest(BaseModel):
    """Базовая модель для запроса операции с двумя числами"""
    a: float = Field(..., description="Первое число")
    b: float = Field(..., description="Второе число")


class SingleNumberRequest(BaseModel):
    """Модель для запроса операции с одним числом"""
    number: float = Field(..., description="Число для операции")


class PowerRequest(BaseModel):
    """Модель для запроса возведения в степень"""
    base: float = Field(..., description="Основание")
    exponent: float = Field(..., description="Показатель степени")


class RootRequest(BaseModel):
    """Модель для запроса извлечения корня"""
    number: float = Field(..., description="Число для извлечения корня")
    degree: float = Field(default=2.0, description="Степень корня (по умолчанию 2 - квадратный корень)")


class MultipleNumbersRequest(BaseModel):
    """Модель для запроса операции с несколькими числами"""
    numbers: List[float] = Field(..., description="Список чисел", min_items=2)


class OperationResponse(BaseModel):
    """Модель ответа с результатом операции"""
    result: float = Field(..., description="Результат вычисления")
    operation: str = Field(..., description="Название выполненной операции")


class ErrorResponse(BaseModel):
    """Модель ответа об ошибке"""
    error: str = Field(..., description="Описание ошибки")
    detail: Optional[str] = Field(None, description="Дополнительная информация об ошибке")
