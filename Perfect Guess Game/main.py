import random

theNum = random.randint(1,100)
nog = 0


while(True):
    guessNum = int(input("Guess  number : "))
    if(guessNum==theNum):
        nog = nog+1
        print(f"You guessed Number {theNum} right in {nog} guesses 🎉" )
        break
    elif(guessNum<theNum):
        nog = nog+1 
        print("Higher Number please")

    else:
        nog = nog+1
        print("Lower Number Please")
    