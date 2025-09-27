import random
# Rock
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---._________;_)
"""

# Scissors
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
choices = [rock, paper , scissors]
cc = random.choice([rock, paper , scissors])
ucr = input("Enter your choice")

uc= choices[ucr]
if (uc == cc):
    print("Its a Draw....")

elif(uc == scissors and cc== paper):
    print(" You lost ")

elif(cc == scissors and uc== paper):
    print(" You win ")
    
elif(uc == rock and cc== scissors):
    print(" You lost ")

elif(cc == scissors and uc== rock):
    print(" You win ")

elif(uc == paper and cc== rock):
    print(" You lost ")

elif(cc == rock and uc== paper):
    print(" You win ")
