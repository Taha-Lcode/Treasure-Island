print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

print("You're at a cross road. Where do you want to go?")
user_choice = input("\t\tType 'left' or 'right'\n").lower()
if user_choice == "left":
    print("You've come to a lake. There is an island in the middle of the lake.")
    user_choice = input("\tType 'wait' to wait for a boat. Type 'swim' to swim across\n")
    if user_choice == "wait":
        print("You've crossed the lake and come to an island. There is a wall with three doors ahead red, blue and yellow.")
        user_choice = input("\tType 'red' to go to red door. Type 'blue' to go to blue door. Type 'yellow' to go to yellow door.\n")
        if user_choice == "red":
            print("You have fallen to Lava. Game Over.")
        elif user_choice == "blue":
            print("You have died because of spikes. Game Over.")
        else:
            print("You've found the treasure. You Win!")
    else:
        print("You got eaten by Crocodiles in the lake. Game Over.")
else:
    print("You've fallen to a hole in the ground. Game Over.")
