def calculator(operation, num1, num2):
    match operation:
        case "+" | "plus" | "add" | "addition":
            return(num1 + num2)
        case "*" | "times" | "multiply" | "multiplication":
            return(num1 * num2)
        case "-" | "take away" | "minus" | "subtract" | "subtraction":
            return(num1 - num2)
        case "/" | "divide" | "over" | "division":
            try:
                return(num1 / num2)
            except ZeroDivisionError:
                return ("Why? That's so mean. You should be ashamed.")
        case _:
            return("no")
operation = str(input("What operation? (+ * - /)"))
operation = operation.lower()
num1 = float(input("Num1 is: "))
num2 = float(input("Num2 is: "))
print(calculator(operation, num1, num2))
