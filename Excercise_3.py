with open("sphinx.txt","r") as file:
    lines=file.readlines()
    lines = [line for line in lines if line.strip() != ""]
    num_lines=len(lines)
    print(f"Number of lines in the poem = {num_lines}")
    poem_text="".join(lines).replace("\n","")
    characters=len(poem_text)
    print(f"Number of characters in the poem = {characters}")
