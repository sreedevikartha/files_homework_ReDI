with open ("sphinx.txt","r") as file:
    lines= file.readlines()
with open ("sphinx_with_a.txt","w") as file1, open("sphinx_without_a.txt","w") as file2:
        for line in lines:
            if "a" in line.lower():
                    file1.write(line)
            else:
                    file2.write(line)