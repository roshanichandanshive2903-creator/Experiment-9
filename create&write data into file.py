f = open("file1.txt", "w")

text = input("Enter data: ")
f.write(text)

f.close()
print("Data written successfully")