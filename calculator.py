def add(a, b):
    return a + b


def subtract(a, b):
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError("First argument must be a number")

    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError("Second argument must be a number")

    return a - b
def multiple(a, b):
    return a * b