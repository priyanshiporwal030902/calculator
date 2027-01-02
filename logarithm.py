import math


def log10(value):
    """Return the base-10 logarithm of a positive number."""
    if value <= 0:
        raise ValueError("value must be greater than zero")
    return math.log10(value)


def natural_log(value):
    """Return the natural logarithm of a positive number."""
    if value <= 0:
        raise ValueError("value must be greater than zero")
    return math.log(value)


def log_base(value, base):
    """Return the logarithm of value for a positive base not equal to 1."""
    if value <= 0:
        raise ValueError("value must be greater than zero")
    if base <= 0 or base == 1:
        raise ValueError("base must be positive and not equal to 1")
    return math.log(value, base)
