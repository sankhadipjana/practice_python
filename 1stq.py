# creat raindom no 
import random
def game():
    print("you are playing the game")
    score =  random.randint(1,20)                  # to genarate raindom no
    with open("out.txt") as f:                     # to read the txt file
        hiscore = f.read()                         #
        if(hiscore !=""):                          # condition check
            hiscore = int(hiscore)
        else:
            hiscore = 0

    print(f"score{score}")                           #prit the score
    if(score>hiscore):                               # condition chech
            with open("out.txt","w+") as f:          #print new valus sa a string
                 
                 f.write(str (score))
    return score             
        

game()
        