class NegativeNumberError(Exception):
    pass

try:
    n = int(input("Enter number: "))
    if n < 0:
        raise NegativeNumberError
    print("Number:", n)
except NegativeNumberError:
    print("Negative number not allowed")