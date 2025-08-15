# First Class

# #Open file and storing file in a virable
# file_r = open ("demo.txt","r")
# print(file_r.read())
# file_r.close()

# #Opening a file with writing in a virable
# file_w = open("demo.txt","w")
# file_w.write("itz zzplay78, Auraframer,ROBIKLAS,sunny.xxx_from(America),splst1 and others in Roblox they all are my school friend.I like them very much.")
# file_w.close()

# #Opening a file in append mode
# file_a = open("demo.txt","a")
# file_a.write("My friend give me robux($$$)")
# file_a.close()

file_line = open("demo.txt","r")
counter = 0
# reading from file
lines = file_line.read()
line_list = lines.split(".")
for i in line_list:
    if i:
        counter +=1
        print(i)
print(f"This is the number of lines in the file:{counter-1}")

 # Second Class

file1 = open("new.file_txt","r")
print(f"Reading 4 character only = {file1.read()}")
file1.close()

file2 = open("new.file_txt","r")
print(file2.readline())
file2.close()

file3 = open("new.file_txt","r")
for x in file3:
   print(x)
file3.close()

file4 = open("new.file_txt","r")
print(file4.readlines())
file4.close()

file5 = open("new.file_txt","r")
file6 = open("updated_file.txt","w")
for line in file5.readlines():
    if not line.startswith("Bangladesh"):
        print(line)
        file6.write(line)
file5.close()
file6.close()

file7 = open("new.file_txt","r")
file8 = open("fresh_file.txt","w")
contents = file7.readlines()
for i in range(1,len(contents)+1):

    if(i%2 == 1):
        file8.write(contents[i-1])
    else:
        pass
file7.close()
file8.close()

 # Third Class

 #program in python to merge two different files.

#reading from file 1
with open("file1.txt","r") as f1:
    data1 = f1.read()

#reading from file 2
with open("file2.txt","r") as f2:
    data2 = f2.read()

#merging 2 files
#to add the data of file2 from a new line
data1 += "\n"
data1 += data2

print("Merging two files...")
with open("MergedFile.txt","w") as f:
    f.write(data1)

 
 

