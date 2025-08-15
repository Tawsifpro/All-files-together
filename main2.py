with open("demo.txt", "w") as f: #as means alias
    f.write("Hello I am here. And we are learning file operations")

#extracting words from the file
with open("demo.txt", "r") as f:
    line = f.readlines()
    for l in line:
        word = l.split()
        print(word)

import os # its a python predefined module: q[
#Module: Module is a set of statements combining different functions/methods which
#was written by somebody else.
os.remove("file1.txt")
os.rmdir("deleteKoreDibo")