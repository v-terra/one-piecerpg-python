strength = 1
speed = 1
endurance = 1

print("welcome to One Piece World!")
name = input("how would you like to be called? \n")

print(f"Nice to meet you {name}!")
print("In that world,you may be a Pirate or a Marine")
print("What function will you choose?(select one number): ")
print("1 - Pirate ")
print("2 - Marine \n")
function = 0
while True:
    function = int(input())
    if function == 1:
        print("Nice choice! Now you are a Pirate!\n")
        break
    elif function == 2:
        print("Nice choice! Now you are a Marine!\n")
        break
    else:
        print("Select a valid option.")

print("To stay alive in this world, it takes a lot of training, to increase your strength, speed and endurance.")
print("Become stronger and try to defeat any of the sea emperors!\n")

while True:
    print("What's your next step going to be?(select one number): ")
    print("1 - Train")
    print("2 - Fight with an emperor\n")
    mission = int(input())

    if mission == 1:
        print("Let's train!")
        while True:
            print("What you'll train?(select one number): ")
            print("1 - strength")
            print("2 - speed")
            print("3 - endurance")
            print("4 - check status")
            train = int(input())

            if train == 1:
                strength = strength + 1
                print("Your strength status was increased by 1\n")
                break

            elif train == 2:
                speed = speed + 1
                print("Your speed status was increased by 1\n")   
                break

            elif train == 3:
                endurance = endurance + 1
                print("Your endurance status was increased by 1\n")
                break

            elif train == 4:
                print(f"strength status:{strength}")
                print(f"speed status:{speed}")
                print(f"endurance status:{endurance}\n")
                break

            else:
                print("Select a valid option.")

        
    elif mission == 2:
        print("Let's fight!")
        while True:
            print("Who you'll fight?(select one number): ")
            print("1 - Buggy")
            print("2 - Luffy")
            print("3 - BigMom")
            print("4 - Kaido")
            print("5 - Black Beard")
            print("6 - White Beard")
            print("7 - Shanks\n")
            fight = int(input())

            if fight == 1:
                if strength > 3 and speed > 3 and endurance > 3:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break
            elif fight == 2:
                if strength > 5 and speed > 5 and endurance > 3:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            elif fight == 3:
                if strength > 7 and speed > 1 and endurance > 4:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            elif fight == 4:
                if strength > 8 and speed > 5 and endurance > 5:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            elif fight == 5:
                if strength > 6 and speed > 6 and endurance > 6:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            elif fight == 6:
                if strength > 12 and speed > 10 and endurance > 10:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            elif fight == 7:
                if strength > 10 and speed > 12 and endurance > 10:
                    print("Congratulations! You defeated an Emperor!\n")
                    break
                else:
                    print("You lost! You need to train more\n")
                    break

            else:
                print("Select a valid option.")
                    

    else:
        print("Select a valid option.")

    