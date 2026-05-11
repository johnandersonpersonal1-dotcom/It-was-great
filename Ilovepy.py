file = open("IN.txt", "r")
print(file.read())
file.close()

file = open("IN.txt", "w")
file.write("I love python")
file.close()

file = open("IN.txt", "a")
file.write("\nI love python, as well as java.")
file.close()

file = open("IN.txt", "r")
print("after additions: ")
print(file.read())
file.close()