def generatetable(n):
     table ="" 
     for i in range(1,11):
        table += f"{n} x {i} = {n*i}\n"# f means open file

     with open(f"tabels.table_{n}","w") as f: 
         f.write(table)
          
     

# for  i in range(2,21): # to genarate 20 
#      generatetable(i)