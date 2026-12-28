def percentage(a, b):
    """Calculate what percentage a is of b."""
    if b == 0:
        raise ValueError("The total cannot be zero")
    return (a / b) * 100
