print("welcome to the tip calculator")
bill = float(input("Whats the bill"))
tip = int(input("how much tip would you like to give ?"))
people = int(input ("number of people you wanna split the bill between they can be your friends or family or the mr Richie rich")
)
per = (bill+tip)/people 
print(f"Each person should pay {per}")