import os


file_name=input("Enter a file name: ")
text=input("\n\nEnter text: ")
with open(file_name,"w") as file:
 file.write(text)
 path=os.path.abspath(file_name)
 print(path)