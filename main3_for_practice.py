'''
Enter a number between 1 and 10: 4
Choose odd or even: even
Computer chose: 7
Total is: 11 → It's ODD!
Computer wins!

'''
import random

#computer=random.choice(1,2,3,4,5,6,7,8,9,10)
computer = random.randint(1,10)

no=int(input("Enter a number between 1-10: "))
youstr=input("Choose even or odd: ")

youdict={"even":0, "odd": 1}

you=youdict[youstr]
reversedict={0:"Even", 1: "Odd"}

print(f"You entered {reversedict[you]} and {no}\nComputer choose {computer}")

sum=no+computer
if(you==0 and sum%2==0):
    print("You win!")
elif(you==0 and sum%2==1):
    print("You lose And Computer win")
elif(you==1 and sum%2==0):
    print("You lose And Computer win!")
elif(you==1 and sum%2==1):
    print("You win!")
else:
    print("invalid")
