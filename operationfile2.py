#read first line of file
file = open("Codingal.txt", "r")
print("Reading first line...")
print(file.readline())
file.close()

#read first three lines of file
file = open("Codingal.txt", "r")
print("Reading multiple lines at once...")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

#looping through all the lines of file
file = open("Codingal.txt", "r")
print("Looping through the lines...")
for line in file:
    print(file)
file.close()