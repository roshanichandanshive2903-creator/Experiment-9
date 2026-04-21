f = open("file1.txt", "a")

text = input("Enter data to append: ")
f.write("\n" + text)

f.close()
print("Data appended")