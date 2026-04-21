try:
    n = int(input("Enter number: "))
    print("You entered:", n)
except ValueError:
    print("Invalid input")