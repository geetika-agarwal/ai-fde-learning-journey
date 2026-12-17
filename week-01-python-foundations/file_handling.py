# Opening a file
'''Modes of a File:
1. 'r' - Read mode (default). Throws an error if the file does not exist.
2. 'a' - Append mode. Creates a new file if it does not exist.
3. 'w' - Write mode. Creates a new file if it does not exist.
4. 'x' - Create mode. Creates a new file, returns an error if the file exists.
5. 't' - Text mode (default).
6. 'b' - Binary mode.
'''

f = open("demofile.txt", "rt")
print(f.read())
f.close()

# Using with statement to open a file. It will automatically close the file after the nested block of code.
with open("demofile.txt", "rt") as f:
    print(f.read())

# Reading Lines
with open("demofile.txt", "rt") as f:
    print(f.readline()) # Reads the first line of the file

with open("demofile.txt", "rt") as f:
    for line in f:
        print(line) # Prints each line of the file

# Writing to a file
with open("demofile.txt", "a") as f:
    f.write("Now the file has more content!")

# Overwriting a file
with open("demofile.txt", "w") as f:
    f.write("Oops! I have deleted the content!")

# Deleting a file
import os
if os.path.exists("demofile.txt"):
    os.remove("demofile.txt")
else:
    print("The file does not exist")

# Deleting a folder
import os
if os.path.exists("myfolder"):
    os.rmdir("myfolder")