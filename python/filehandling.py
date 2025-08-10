#file handling-> create,update,delete,read
#mode=r,w,a,r+,w+,a+
#delete-> os-> modules import-> delete
#r-> read-> existing file


fs=open("text/hello.txt",mode="r")
#read properties-> read(),readlines(),readline()
print(fs.read())
print(fs.readline())
print(fs.readlines())
fs.close



fs0=fs.read()
#w-> write-> existing file not needed it can be created itself
fs1=open("text/hi.txt",mode="w")
fs1.write("hello world")
fs1.close()

#w+-> write with read-> existing file not needed it can be created itself
fs1=open("text/hi.txt",mode="w+")
fs1.write("hi prinsa")
fs1.seek(0)
one=fs1.read()
print(one)
fs1.close()

# a-> append mode
fs3=open("text/hi.txt",mode="a+")
fs3.write(fs0)

#delete-> remove->import os
#import os
#os.remove("text/bye.txt")

#with -> open and close

with open("text/hello.txt","w+") as fs:
  for i in range(1,11):
   fs.write(f"7 * {i}={7*i}\n")
   print(fs.read())

#wap to print the table of 0 to 10 in seperate file using file handling

fs=open("text/mul.txt",mode="w+")
for i in range(0,11):
    fs.write(f"the table of {i} is :\n" )
    for j in range(0,11):
        fs.write(f"{i}*{j}={i*j}\n")
    print(fs.read())
   
for i in range(1,11):
   with open(f"text/multiply{i}.txt","w+")as fs:
      for j in range(1,11):
         fs.write(f"{i}*{j}={j*i}\n")
         print(fs.read())

