print("Welcome to the Quiz.")
playing = input("Do you want to play? ").lower()

if playing != "y":
    quit()
else:
    print("OK. Let's play")
answer = input("What does CPU stand for? ").lower()
score = 0
if answer != "central processing unit":
    print("Wrong Answer")
    print("Score = " + str(score))
else:
    print("Correct Answer")
    score = score + 1
    print("Score = " + str(score))
answer = input("What does GPU stand for? ").lower()

if answer != "graphics processing unit":
    print("Wrong Answer")
    print("Score = " + str(score))
else:
    print("Correct Answer")
    score = score + 1
    print("Score = " + str(score))
answer = input("What does RAM stand for? ").lower()

if answer != "random access memory":
    print("Wrong Answer")
    print("Score = " + str(score))
else:
    print("Correct Answer")
    score = score + 1
    print("Score = " + str(score))
answer = input("What does ROM stand for? ").lower()
if answer != "read only memory":
    print("Wrong Answer")
    print("Score = " + str(score))
else:
    print("Correct Answer")
    score = score + 1
    print("Score = " + str(score))
answer = input("What does LAN stand for? ").lower()

if answer != "local area network":
    print("Wrong Answer")
    print("Score = " + str(score))
else:
    print("Correct Answer")
    score = score + 1
    print("Score = " + str(score))