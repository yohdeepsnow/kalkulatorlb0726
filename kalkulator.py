# Additions
def add(a, b):
    return a + b
# Subtractions
def subtract(a, b):
    return a - b
# Multiplications
def multiply(a, b):
    return a * b
# Divisions
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b
# 🖩 Calculator — Enter your numbers and pick an operation here!
print("===== Simple Calculator =====")
print("Operations:")
print("  1. Addition (+)")
print("  2. Subtraction (-)")
print("  3. Multiplication (×)")
print("  4. Division (÷)")
print("=============================")

choice = input("Select operation (1/2/3/4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == '1':
    print(f"\n✅ {num1} + {num2} = {add(num1, num2)}")
elif choice == '2':
    print(f"\n✅ {num1} - {num2} = {subtract(num1, num2)}")
elif choice == '3':
    print(f"\n✅ {num1} × {num2} = {multiply(num1, num2)}")
elif choice == '4':
    print(f"\n✅ {num1} ÷ {num2} = {divide(num1, num2)}")
else:
    print("\n❌ Invalid choice! Please select 1, 2, 3, or 4.")
