import re
from sympy import diff, limit, solve, symbols, sympify

def ping():
    """ping типо проверка связи"""
    return "pong"

x = symbols("x")
ALLOWED = r"(sin|cos|exp|log|sqrt|x|[0-9]|[-+*/(). ])+"
def parse(text):
    """превратить строку в выражение SymPy"""
    if len(text) > 100 or not re.fullmatch(ALLOWED, text):
        raise ValueError("Недопустимая функция")
    return sympify(text)

def derivative(function: str) -> str:
    """найти производную функции от x. Степень пишется как **, например x**2"""
    expression = parse(function)
    return str(diff(expression, x))

def limit_value(function: str, point: str) -> str:
    """найти предел функции от x в точке point"""
    expression = parse(function)
    number = parse(point)
    result = limit(expression, x, number)
    return str(result)

def extremums(function: str) -> list[str]:
    """найти максимумы и минимумы многочлена"""
    expression = parse(function)
    first = diff(expression, x)
    second = diff(first, x)
    result = []
    for point in solve(first, x):
        if not point.is_real:
            continue
        check = second.subs(x, point)
        y = expression.subs(x, point)
        if check > 0:
            result.append(f"минимум: x = {point}, y = {y}")
        elif check < 0:
            result.append(f"максимум: x = {point}, y = {y}")
    return result

def tangent(function: str, point: str) -> str:
    """найти уравнение касательной к графику функции в точкк"""
    expression = parse(function)
    a = parse(point)
    s = diff(expression, x).subs(x, a)
    val = expression.subs(x, a)
    line = s * (x - a) + val
    return f"y = {line}"