import math
import sympy as sp

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "DIvision by zero is not allowed"
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise ValueError("Square root requires a non-negative number")
    return math.sqrt(a)

def factorial(n):
    if n < 0 or not float(n).is_integer():
        raise ValueError("Factorial requires a non-negative integer")
    return math.factorial(int(n))

def logarithm(x, base=10):
    if x <= 0:
        raise ValueError("Logarithm requires a positive number")
    return math.log10(x) if base == 10 else math.log(x, base)

def percentage(a, b):
    if b == 0:
        raise ValueError("Percentage base cannot be zero")
    return (a / b) * 100

def sine(angle):
    return math.sin(math.radians(angle))

def cosine(angle):
    return math.cos(math.radians(angle))

def tangent(angle):
    return math.tan(math.radians(angle))

def solve_expression(expression):
    return sp.sympify(expression)
