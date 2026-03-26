from Operations.Add import Add
from Operations.Division import Divide
from Operations.Multiply import Multiply
from Operations.Subtract import Subtract


def main():
    operations = {
        '+': Add(),
        '-': Subtract(),
        '*': Multiply(),
        '/': Divide()
    }

    while True:
        op = input("Choose (+, -, *, /) or q to quit: ")
        if op == 'q':
            break

        if op not in operations:
            print("Invalid operation")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input")
            continue

        result = operations[op].execute(a, b)
        print("Result:", result)


if __name__ == "__main__":
    main()