print("Hello, my name is Javis, I am an AI assistant, Whats your name :")
name = input()
print(f"Nice to meet you{name}")
print("How is mercury today?(hot/cold):")
mercury=input().lower()
if mercury=="hot":
    print("Its 330 degrees celsius there!🥵")
elif mercury=="cold":
    print("Wear 10 wooly jackets cause it going to be-150 degrees celsius🥶") 
else:
    print("Go to mercury and look")
print(f"It was nice chatting with you{name}, goodbye")           