dan ="hi"

with open ("file.txt")as f:   # to replace this
    content = f.read()

content = content.replace(dan,"hay")
   
with open ("file.txt","w") as f:
    f.write(content)   



# word =  "is"
# with open("file.txt") as f:
#     content = f .read()

# content= content.replace(word,"######")


# with open("file.txt","w") as f:
#     f.write(content)