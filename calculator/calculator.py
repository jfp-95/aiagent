import sys

def calculate(expression):
    try:
        code = compile(expression, '<string>', 'eval')
        return eval(code)
    except (SyntaxError, TypeError, NameError, ZeroDivisionError):
        return "Invalid expression"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        print(calculate(expression))
    else:
        print("Please provide an expression as a command-line argument.")