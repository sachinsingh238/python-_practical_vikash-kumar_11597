# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 2
# Question Number: 2.3


import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate():
    print("\n1 Add  2 Subtract  3 Multiply  4 Divide")
    print("5 Power  6 Square root  7 Logarithm  8 Sine  9 Cosine")
    choice = input("Select operation: ")

    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1":
                result, expression = a + b, f"{a} + {b}"
            elif choice == "2":
                result, expression = a - b, f"{a} - {b}"
            elif choice == "3":
                result, expression = a * b, f"{a} * {b}"
            elif choice == "4":
                result, expression = a / b, f"{a} / {b}"
            else:
                result, expression = a ** b, f"{a} ** {b}"
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0:
                raise NegativeSqrtError("Square root of a negative number is not real.")
            result, expression = math.sqrt(a), f"sqrt({a})"
        elif choice == "7":
            a = float(input("Number (must be > 0): "))
            result, expression = math.log(a), f"log({a})"
        elif choice in {"8", "9"}:
            a = float(input("Angle in degrees: "))
            radians = math.radians(a)
            if choice == "8":
                result, expression = math.sin(radians), f"sin({a})"
            else:
                result, expression = math.cos(radians), f"cos({a})"
        else:
            print("Invalid operation.")
            return

        if not math.isfinite(result):
            raise OverflowError("Result is too large or invalid.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except ValueError:
        print("Error: Please enter valid numeric input.")
    except OverflowError as error:
        print("Overflow error:", error)
    except Exception as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Audit status: calculation attempt completed.")

while True:
    calculate()
    again = input("\nAnother calculation? (y/n): ").lower()
    if again != "y":
        break

print("\nValid calculation history:")
for expression, result in history:
    print(expression, "=", result)
