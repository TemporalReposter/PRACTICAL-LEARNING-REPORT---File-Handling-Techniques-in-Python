# Creating and writing to a file
file = open("student.txt", "w")
file.write("Welcome to Python File Handling\n")
file.close()

# Reading the file
file = open("student.txt", "r")
print(file.read())
file.close()

# Appending new data
file = open("student.txt", "a")
file.write("Learning Python Programming")
file.close()

# Retrieving updated data
file = open("student.txt", "r")
print(file.read())
file.close()