def calculate(expression):
    try:
        # Evaluate the math expression safely
        allowed_chars = "0123456789+-*/%.() "
        for char in expression:
            if char not in allowed_chars:
                return "Error: Invalid characters!"

        result = eval(expression)
        return result
    except ZeroDivisionError:
        return "Error: Division by zero!"
    except Exception:
        return "Error: Invalid expression!"

def main():
    print("=== Simple CLI Calculator ===")
    print("Type 'exit' to quit.")

    while True:
        expr = input("Enter expression: ")

        if expr.lower() == "exit":
            print("Goodbye!")
            break

        output = calculate(expr)
        print("Result:", output)

if __name__ == "__main__":
    main()
