order = []

products = {
    'fries':1.99,
    'burger':3.99,
    'pizza':6.99,
    'spice bag':4.99
}

def make_order():
    while True:
        prompt = "Welcome to my cafe\n-----------\nWhat would you like to order?\n\t- fries\n\t- burger\n\t- pizza\n\t- spice bag\n'q' to quit\n>"
        selection = input(prompt)
        if selection != 'q':
            order.append(selection)
        else:
            break

def review_order(ordered):
    print("You have ordered:")
    for item in ordered:
        print(f"- {item}")

def calc_total(order_total):
    running_total = 0
    for item in order_total:
        running_total += products[item]
    print(f"Your order total is: {running_total}")

make_order()
review_order(order)
calc_total(order)




