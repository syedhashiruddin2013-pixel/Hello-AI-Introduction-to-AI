name=input("Hello Iam AI Chatbot,what is your name  ")
print(f"Nice to meet you, {name}")
mood=input("How are you feeling today? good/bad  ")

if mood=="good":
    print("I'm glad to here that!")
elif mood=="bad":
    print("Iam sorry to hear that")
else:
    print("I see sometimes it's hard to put feelings into words")
print(f"It was nice chatting with you {name} Goodbye!")