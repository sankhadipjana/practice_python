with open("5th.txt") as f:
      lines =f.readlines()

lineno = 1

for line in lines:
      if ("python" in line):
            print(f"yeas line no {lineno}")
            break
      lineno +=1
else:
      print("python is not there")      
      