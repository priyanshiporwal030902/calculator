from add import add
from substraction import substract
from multiply import multiplication
from divide import division

def main():
    print("Simple Calculator")
    a = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    b = float(input("Enter second number: "))

    if op == "+":
        print("Result:", add(a, b))
    elif op == "-":
        print("Result:", substract(a, b))
    elif op == "*":
        print("Result:", multiplication(a, b))
    elif op == "/":
        print("Result:", division(a, b))
    else:
        print("Invalid operator")

if __name__ == "__main__":
    main()