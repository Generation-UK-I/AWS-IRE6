food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("Enjoy your byriani!")
elif food.lower() == 'spice bag':
    print("Sorry, we're all out of spice... and bags!")
else:
    print(f"You have ordered {food}")