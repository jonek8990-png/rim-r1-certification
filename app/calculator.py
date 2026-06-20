def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # INTENTIONAL DEFECT: No check for division by zero
    if b == 0:
        raise ValueError('Division by zero')
    return a / b
