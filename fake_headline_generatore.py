# 1 - import the random module 
import random

#2- create subjects
subjects = [
    "Shahrukh khan",
    "Virat kohli",
    "Nirmala Sitaraman",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw driver from Delhi",

]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on ",
    "orders",
    "celebrates",
]

places_or_things = [
    "at Red fort",
    "in Mumbai Local Train",
    "a plate fo samosa",
    "inside parliament",
    "at ganga Ghat ",
    "During IPL Match",
    "at india gate",
    
]

#3 start the headline generation loop 
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {places_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline?(yes/no)").strip().lower()
    if user_input == "no":
        break

    #print goodbye message
    print("\n Thank for using fake headline generator . Have a fun day ")