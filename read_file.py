fs = open("sample.txt","r")

content = fs.read()
print("File content:\n")
print(content)

fs.close()