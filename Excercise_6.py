import string

with open ("sphinx.txt","r") as file:
    lines=file.read()
with open("sphinx_b_words.txt","w") as file1:
   words=lines.split()
   b_word=[word.strip(string.punctuation).lower() for word in words if word.lower().startswith("b")]
   b_word=sorted(set(b_word))
   file1.write(" \n".join(b_word))
