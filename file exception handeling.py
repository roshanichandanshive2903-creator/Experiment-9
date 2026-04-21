try:
    f = open("file1.txt", "r")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("File not found")