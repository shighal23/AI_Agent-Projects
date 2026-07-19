import ast
import math
import operator as op

# Safe evaluation of numeric expressions without external dependencies

def add(a, b):
    return a + b

def substracts(a, b):
    return a - b

# Keep a correctly spelled alias
def subtract(a, b):
    return substracts(a, b)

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
    """Safely evaluate a numeric expression containing + - * / ** and parentheses."""
    # Define allowed operators
    operators = {
        ast.Add: op.add,
        ast.Sub: op.sub,
        ast.Mult: op.mul,
        ast.Div: op.truediv,
        ast.Pow: op.pow,
        ast.USub: op.neg,
        ast.UAdd: op.pos,
    }

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Num):
            return node.n
        if isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            op_type = type(node.op)
            if op_type in operators:
                return operators[op_type](left, right)
        if isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            op_type = type(node.op)
            if op_type in operators:
                return operators[op_type](operand)
        raise ValueError(f"Unsupported expression: {ast.dump(node)}")

    parsed = ast.parse(expression, mode='eval')
    return _eval(parsed)