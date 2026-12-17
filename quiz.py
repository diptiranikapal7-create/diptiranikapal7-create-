print("Welcome to my computer quiz!")
playing = input("Do you want to play ? ")
if playing.lower() == "yes":
    print("Okay! Let's play!")
elif playing.lower() == "no":
    print("Thankyou! ")
    quit()
score = 0
answer = input("What does CPU stands for ? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does GPU stands for ? ")
if answer.lower() == "general processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does RAM stands for ? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
answer = input("What does ROM stands for ? ")
if answer.lower() == "read only memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does LCD stands for ? ")
if answer.lower() == "liquid crystal display":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does LPG stands for ? ")
if answer.lower() == "liquid petroleum gas":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does CD stands for ? ")
if answer.lower() == "compact disk":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
print("You got " + str(score) + " questions correct!")
print("You got " + str((score / 7) * 100) + "%")