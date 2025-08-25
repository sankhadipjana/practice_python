# create coppy the file foot.txt 
#fo.txt

with  open("foot.txt") as f:
    cot =f.read()
with  open("fo.txt","w") as f:
      f.write(cot)