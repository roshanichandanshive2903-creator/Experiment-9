try:
    n = int(input("Enter number: "))
    print("Square:", n * n)
except:
    print("Error occurred")
finally:
    print("Program finished")