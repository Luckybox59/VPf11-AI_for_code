"""
Роуты для математических операций
"""
from fastapi import APIRouter, HTTPException
from models.schemas import (
    OperationRequest,
    SingleNumberRequest,
    PowerRequest,
    RootRequest,
    MultipleNumbersRequest,
    OperationResponse,
    ErrorResponse
)
from utils import calculator

router = APIRouter(prefix="/api/calculate", tags=["Математические операции"])


@router.post("/add", response_model=OperationResponse, summary="Сложение")
async def add_numbers(request: OperationRequest):
    """Сложение двух чисел"""
    result = calculator.add(request.a, request.b)
    return OperationResponse(result=result, operation="сложение")


@router.post("/subtract", response_model=OperationResponse, summary="Вычитание")
async def subtract_numbers(request: OperationRequest):
    """Вычитание двух чисел"""
    result = calculator.subtract(request.a, request.b)
    return OperationResponse(result=result, operation="вычитание")


@router.post("/multiply", response_model=OperationResponse, summary="Умножение")
async def multiply_numbers(request: OperationRequest):
    """Умножение двух чисел"""
    result = calculator.multiply(request.a, request.b)
    return OperationResponse(result=result, operation="умножение")


@router.post("/divide", response_model=OperationResponse, summary="Деление")
async def divide_numbers(request: OperationRequest):
    """Деление двух чисел"""
    try:
        result = calculator.divide(request.a, request.b)
        return OperationResponse(result=result, operation="деление")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/power", response_model=OperationResponse, summary="Возведение в степень")
async def power_number(request: PowerRequest):
    """Возведение числа в степень"""
    result = calculator.power(request.base, request.exponent)
    return OperationResponse(result=result, operation="возведение в степень")


@router.post("/sqrt", response_model=OperationResponse, summary="Квадратный корень")
async def square_root_number(request: SingleNumberRequest):
    """Извлечение квадратного корня"""
    try:
        result = calculator.square_root(request.number)
        return OperationResponse(result=result, operation="квадратный корень")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/root", response_model=OperationResponse, summary="Корень n-й степени")
async def nth_root_number(request: RootRequest):
    """Извлечение корня n-й степени"""
    try:
        result = calculator.nth_root(request.number, request.degree)
        return OperationResponse(result=result, operation=f"корень {request.degree}-й степени")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/factorial", response_model=OperationResponse, summary="Факториал")
async def factorial_number(request: SingleNumberRequest):
    """Вычисление факториала числа"""
    try:
        result = calculator.factorial(request.number)
        return OperationResponse(result=result, operation="факториал")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/log", response_model=OperationResponse, summary="Логарифм")
async def logarithm_number(request: OperationRequest):
    """Логарифм числа по основанию"""
    try:
        result = calculator.logarithm(request.a, request.b)
        return OperationResponse(result=result, operation="логарифм")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/sum", response_model=OperationResponse, summary="Сумма нескольких чисел")
async def sum_multiple_numbers(request: MultipleNumbersRequest):
    """Сумма нескольких чисел"""
    result = calculator.sum_multiple(request.numbers)
    return OperationResponse(result=result, operation="сумма")


@router.post("/product", response_model=OperationResponse, summary="Произведение нескольких чисел")
async def product_multiple_numbers(request: MultipleNumbersRequest):
    """Произведение нескольких чисел"""
    result = calculator.product_multiple(request.numbers)
    return OperationResponse(result=result, operation="произведение")


@router.post("/average", response_model=OperationResponse, summary="Среднее арифметическое")
async def average_numbers(request: MultipleNumbersRequest):
    """Среднее арифметическое нескольких чисел"""
    try:
        result = calculator.average(request.numbers)
        return OperationResponse(result=result, operation="среднее арифметическое")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/modulo", response_model=OperationResponse, summary="Остаток от деления")
async def modulo_numbers(request: OperationRequest):
    """Остаток от деления (модуло)"""
    try:
        result = calculator.modulo(request.a, request.b)
        return OperationResponse(result=result, operation="остаток от деления")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/abs", response_model=OperationResponse, summary="Абсолютное значение")
async def absolute_number(request: SingleNumberRequest):
    """Абсолютное значение числа"""
    result = calculator.absolute(request.number)
    return OperationResponse(result=result, operation="абсолютное значение")


@router.post("/sin", response_model=OperationResponse, summary="Синус")
async def sine_angle(request: SingleNumberRequest):
    """Синус угла (в радианах)"""
    result = calculator.sine(request.number)
    return OperationResponse(result=result, operation="синус")


@router.post("/cos", response_model=OperationResponse, summary="Косинус")
async def cosine_angle(request: SingleNumberRequest):
    """Косинус угла (в радианах)"""
    result = calculator.cosine(request.number)
    return OperationResponse(result=result, operation="косинус")


@router.post("/tan", response_model=OperationResponse, summary="Тангенс")
async def tangent_angle(request: SingleNumberRequest):
    """Тангенс угла (в радианах)"""
    result = calculator.tangent(request.number)
    return OperationResponse(result=result, operation="тангенс")
