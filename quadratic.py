import cmath


def solve_quadratic(a, b, c):
    """Return the roots of ax² + bx + c = 0."""
    if a == 0:
        raise ValueError("a must not be zero")

    discriminant = b * b - 4 * a * c
    root = cmath.sqrt(discriminant)

    return (
        (-b + root) / (2 * a),
        (-b - root) / (2 * a),
    )


if __name__ == "__main__":
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    c = float(input("Enter c: "))

    try:
        roots = solve_quadratic(a, b, c)
        print(f"The roots are {roots[0]} and {roots[1]}")
    except ValueError as error:
        print(error)
