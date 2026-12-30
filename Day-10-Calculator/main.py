from art import logo

# write out the function for operations
print(logo)

def add(n1, n2):
    return n1 + n2

def subtract (num1, num2):
    return num1 - num2

def multiply (number1, number2):
    return number1 * number2

def divide(number1 , number2):
    return number1 / number2


Operations= {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide
}

while True:
    Number1 = float(input("Enter your first number: "))

    while True:
        operation = input("Choose an operation (+, -, *, /): ")
        Number2 = float(input("Enter your second number: "))
        calculation = Operations[operation](Number1, Number2)
        print(Number1, operation, Number2, "=", calculation)

        repeat = input(f"Continue with {calculation}? Type yes or no: ")
        if repeat.lower() != "yes":
            break
        Number1 = calculation
