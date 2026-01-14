"""
Утилиты для математических вычислений
"""
import math
from typing import List


def add(a: float, b: float) -> float:
    """Сложение двух чисел"""
    return a + b


def subtract(a: float, b: float) -> float:
    """Вычитание двух чисел"""
    return a - b


def multiply(a: float, b: float) -> float:
    """Умножение двух чисел"""
    return a * b


def divide(a: float, b: float) -> float:
    """Деление двух чисел"""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def power(base: float, exponent: float) -> float:
    """Возведение в степень"""
    return base ** exponent


def square_root(number: float) -> float:
    """Квадратный корень"""
    if number < 0:
        raise ValueError("Нельзя извлечь квадратный корень из отрицательного числа")
    return math.sqrt(number)


def nth_root(number: float, degree: float) -> float:
    """Корень n-й степени"""
    if number < 0 and degree % 2 == 0:
        raise ValueError("Нельзя извлечь корень четной степени из отрицательного числа")
    if degree == 0:
        raise ValueError("Степень корня не может быть равна нулю")
    return number ** (1.0 / degree)


def factorial(number: float) -> float:
    """Факториал числа"""
    if number < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    if number != int(number):
        raise ValueError("Факториал определен только для целых чисел")
    return math.factorial(int(number))


def logarithm(number: float, base: float = math.e) -> float:
    """Логарифм числа по основанию"""
    if number <= 0:
        raise ValueError("Логарифм определен только для положительных чисел")
    if base <= 0 or base == 1:
        raise ValueError("Основание логарифма должно быть положительным и не равным 1")
    return math.log(number, base)


def sum_multiple(numbers: List[float]) -> float:
    """Сумма нескольких чисел"""
    return sum(numbers)


def product_multiple(numbers: List[float]) -> float:
    """Произведение нескольких чисел"""
    result = 1.0
    for num in numbers:
        result *= num
    return result


def average(numbers: List[float]) -> float:
    """Среднее арифметическое"""
    if not numbers:
        raise ValueError("Список чисел не может быть пустым")
    return sum(numbers) / len(numbers)


def modulo(a: float, b: float) -> float:
    """Остаток от деления (модуло)"""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a % b


def absolute(number: float) -> float:
    """Абсолютное значение числа"""
    return abs(number)


def sine(angle: float) -> float:
    """Синус угла (в радианах)"""
    return math.sin(angle)


def cosine(angle: float) -> float:
    """Косинус угла (в радианах)"""
    return math.cos(angle)


def tangent(angle: float) -> float:
    """Тангенс угла (в радианах)"""
    return math.tan(angle)
