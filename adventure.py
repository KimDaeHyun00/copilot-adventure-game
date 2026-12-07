def choose(prompt, choices):
    print(prompt)
    for key, text in choices.items():
        print(f"{key}. {text}")

    while True:
        answer = input("> ").strip().lower()
        if answer in choices:
            return answer
        print("Please choose one of the listed options.")


print("THE MYSTERIOUS ISLAND")
print("====================")
print("You awaken on a foggy shore with a backpack at your feet.\n")

first = choose(
    "What do you do?",
    {
        "1": "Explore the jungle",
        "2": "Follow the beach",
        "3": "Search the backpack",
    },
)

if first == "3":
    print("\nThe backpack contains a map, a compass, and a flare.")
    second = choose(
        "Which item do you use?",
        {"1": "Follow the map", "2": "Light the flare", "3": "Use the compass"},
    )

    if second == "1":
        print("\nThe map leads to a hidden rescue boat.")
        ending = "GOOD"
    elif second == "2":
        print("\nA rescue aircraft sees the flare and lands nearby.")
        ending = "GOOD"
    else:
        print("\nThe compass leads you deep inland, away from safety.")
        ending = "BAD"

elif first == "1":
    print("\nDeep in the jungle, you find an ancient stone bridge.")
    second = choose(
        "Cross the bridge or turn back?",
        {"1": "Cross the bridge", "2": "Turn back"},
    )

    if second == "1":
        print("\nThe bridge collapses, but you grab a rope and survive.")
        ending = "GOOD"
    else:
        print("\nYou become lost among the trees as night falls.")
        ending = "BAD"

else:
    print("\nThe beach leads to a cave marked with strange symbols.")
    second = choose(
        "Enter the cave or ignore it?",
        {"1": "Enter the cave", "2": "Ignore it"},
    )

    if second == "1":
        print("\nYou find a working radio and call for help.")
        ending = "GOOD"
    else:
        print("\nThe tide rises, trapping you against the cliffs.")
        ending = "BAD"

if ending == "GOOD":
    print("\nENDING: You are rescued and escape the island!")
else:
    print("\nENDING: The island keeps another secret forever.")
