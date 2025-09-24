import random
import time
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def commentary(run):
    if run == 0:
        return "Oh no! That's a dot ball."
    elif run == 1:
        return "Just a single taken."
    elif run == 2:
        return "Good running between the wickets, that's two."
    elif run == 3:
        return "Excellent running! Three runs."
    elif run == 4:
        return "That's a beautiful boundary!"
    elif run == 5:
        return "Five runs! That's rare, maybe overthrows?"
    elif run == 6:
        return "What a shot! It's a SIX!"
    else:
        return "Unusual score!"

def game():
    print("Welcome to mini cricket commentary bot")
    speak("Welcome to mini cricket commentary bot")
    print("It is only one over cricket game")
    speak("It is only one over cricket game")
    target = random.randint(10, 36)
    print(f"Your target is: {target} runs in 6 balls.\n")
    speak(f"Your target is {target} runs in 6 balls.")
    total_score = 0
    for ball in range(1, 7):
        run = random.randint(0, 6)
        total_score += run
        print(f"You have scored {run} runs in ball {ball}")
        speak(f"You have scored {run} runs in ball {ball}")
        comm = commentary(run)
        print(comm)
        speak(comm)
        print(f"Current total: {total_score}\n")
        speak(f"Current total is {total_score}")
        time.sleep(1)
    print(f"Your total score: {total_score}")
    speak(f"Your total score is {total_score}")
    print(f"Target was: {target}")
    speak(f"Target was {target}")
    if total_score >= target:
        print("Congratulations! You win!")
        speak("Congratulations! You win!")
    else:
        print("You lose! Better luck next time.")
        speak("You lose! Better luck next time.")

game()
