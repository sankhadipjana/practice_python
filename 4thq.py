dans =["hay","is"]   # list 

with open ("file.txt")as f:   
    content = f.read()         #read the content
for dan in dans:  # list store in dan
   content = content.replace(dan,"###")   # to replace this
   
with open ("file.txt","w") as f:
    f.write(content)   