"""we will store the data in the sec storage"""
"""absolute path is prefered over relative path"""
fp=open("file name.txt","w")#this is the relative path
print("fp")
fp.write("hello ")
fp.write('hello world')
fp.close()
fp=open("file name.txt","r")
text=fp.read()
print(text)
fp.close()
#append vs write mode 
file1=open("myfile1.txt","w")
file1.close()
file1=open("myfile1.txt","a+")
file1.write("Today\n")
print(file1.read())
#coding and decoding
#seek and tell 
fr=open('myfile1.txt',"r")
fw=open("new file.txt","w")
fw.write(fr.read())
fr.close()
fw.close()
fr1=open('new file.txt','r+')
print(fr1.read(12))
print(fr1.tell())
print(fr1.write("this is the new text"))
print(fr1.seek(12))
print(fr1.read(1))
print(fr1.seek(15))
print(fr1.read(10))
#inner html




