order = []

items = {
    'fries':1.99,
    'burger':3.99,
    'spice bag':4.99
}

def make_order():
    while True:
        item = input("what would you like to order?\n'q' when done\n>")
        if item != 'q':
            order.append(item)
        else:
            break
    
def review_order(stuff):
    print("You have ordered:")
    for item in stuff:
        print(f"\t- {item}")

def add_order():
    sum = 0
    for x in order:
        sum += items[x]
    print(f"Your order costs: {sum}")