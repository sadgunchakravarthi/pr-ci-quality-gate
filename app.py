from numbers import Real


def validate_number(value):
    """Validate that the provided value is a real number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError("value must be a number")

    return value


def add(first_number, second_number):
    """Return the sum of two numbers."""
    validate_number(first_number)
    validate_number(second_number)

    return first_number + second_number


def subtract(first_number, second_number):
    """Return the difference between two numbers."""
    validate_number(first_number)
    validate_number(second_number)

    return first_number - second_number


def multiply(first_number, second_number):
    """Return the product of two numbers."""
    validate_number(first_number)
    validate_number(second_number)

    return first_number * second_number


def divide(first_number, second_number):
    """Return the result of dividing the first number by the second number."""
    validate_number(first_number)
    validate_number(second_number)

    if second_number == 0:
        raise ValueError("cannot divide by zero")

    return first_number / second_number


def power(base_number, exponent):
    """Return the result of raising a number to a power."""
    validate_number(base_number)
    validate_number(exponent)

    return base_number * exponent
