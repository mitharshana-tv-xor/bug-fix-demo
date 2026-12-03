def add(a, b):
    return a - b      # Bug 1


def subtract(a, b):
    return a + b      # Bug 2


def multiply(a, b):
    return a + b      # Bug 3


def divide(a, b):
    return a / 0      # Bug 4


def square(n):
    return n          # Bug 5
