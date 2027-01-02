def arithmetic_progression(a, d, n):
    """
    Calculate the nth term and sum of the first n terms of an AP.
    a: first term
    d: common difference
    n: number of terms
    """
    nth_term = a + (n - 1) * d
    sum_n = (n / 2) * (2 * a + (n - 1) * d)
    return nth_term, sum_n


def geometric_progression(a, r, n):
    """
    Calculate the nth term and sum of the first n terms of a GP.
    a: first term
    r: common ratio
    n: number of terms
    """
    nth_term = a * (r ** (n - 1))
    if r == 1:
        sum_n = a * n
    else:
        sum_n = a * (1 - r ** n) / (1 - r)
    return nth_term, sum_n


def main():
    print("AP & GP Calculator")
    print("1. Arithmetic Progression (AP)")
    print("2. Geometric Progression (GP)")
    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        a = float(input("Enter the first term (a): "))
        d = float(input("Enter the common difference (d): "))
        n = int(input("Enter the number of terms (n): "))
        nth_term, sum_n = arithmetic_progression(a, d, n)
        print(f"The {n}th term of the AP is: {nth_term}")
        print(f"The sum of the first {n} terms of the AP is: {sum_n}")

    elif choice == "2":
        a = float(input("Enter the first term (a): "))
        r = float(input("Enter the common ratio (r): "))
        n = int(input("Enter the number of terms (n): "))
        nth_term, sum_n = geometric_progression(a, r, n)
        print(f"The {n}th term of the GP is: {nth_term}")
        print(f"The sum of the first {n} terms of the GP is: {sum_n}")

    else:
        print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()