# Simple CLI calculator
while True:
    try:
        expr = input("Enter expression (or 'exit' to quit): ")
        if expr.lower() == 'exit':
            break
        result = eval(expr)
        print("Result:", result)
    except Exception as e:
        print("Error:", e)
