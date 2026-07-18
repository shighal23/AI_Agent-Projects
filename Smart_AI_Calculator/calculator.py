import math
import sympy as sp

def add(a, b):
    return a + b

def substracts(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not allowed."
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    return math.sqrt(a)

def percentage(percentage, total):
    return (percentage / 100) * total

def evaluate(expression):
    return sp.sympify(expression)