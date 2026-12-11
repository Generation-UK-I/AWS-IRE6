while True:
    prompt = "Welcome to my food truck\n"
    prompt += "What would you like to order\n"
    prompt += "Menu\n--------------\n1. fries\n2. tacos\n3. milkshake\n4. burger\n0. Exit\n>"
    order = input(prompt)
    if order == '1':
        print("You ordered: Fries")
    elif order == '2':
        print("You ordered: Tacos")
    elif order == '3':
        print("You ordered: Milkshake")
    elif order == '4':
        print("You ordered: Burger") 
    elif order == '0':
        break
    else:
        print("Please make a valid selection")