import art
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1,n2):
    return n1 * n2
def divide(n1,n2):
    return n1 / n2
operations = {"+": add,
              "-": subtract,
              "*": multiply,
              "/": divide }
def calculator():
    print(art.logo)
    accumulate = True
    num1 = float(input("What is your first number?"))
    while accumulate:
        for symbol in operations:
            print(symbol)
        op_sym = input("Pick an operation: ")
        num2 = float(input("What is the next number?"))
        answer = operations[op_sym](num1, num2)
        print(f" {num1} {op_sym} {num2} = {answer}")
        choice = input(f"Type 'y' to continue calculating with {answer}, or Type 'n' to start a new calculations.\n")
        if choice == "y":
           num1 = answer
        else:
            accumulate = False
            print("\n" * 20)
            calculator()
calculator()