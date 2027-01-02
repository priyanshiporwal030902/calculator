import math

def square_root(number):
    """
    Calculate the square root of a number.

    Raises:
        ValueError: If the number is negative.
    """
    if number < 0:
        raise ValueError("Cannot calculate square root of a negative number")

    return math.sqrt(number)


if __name__ == "__main__":
    print("Square Root Calculator")
    number = float(input("Enter a number: "))
    print("Square root:", square_root(number))
