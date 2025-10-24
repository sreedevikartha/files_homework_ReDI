with open ("sphinx.txt","r") as file:
   lines= file.readlines()
with open ("sphinx_numbered.txt","w") as file1:
   for i , line in enumerate(lines,start=1):
      numbered_line=f"{i}.{line}"
      file1.write(numbered_line)
      print(numbered_line,end="")

