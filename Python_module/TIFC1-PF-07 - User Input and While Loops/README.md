# User Input and While Loops

## Learning Objectives

- To understand the purpose of while loops and when it can be helpful
- To understand the use case of the `input()` function
- To be able to use continue, break, and flags within a while loop

## `input()` Function

You have used the `input()` function a serveral times already, it pauses your program and waits for the user to enter some text. Once Python receives the user’s input, it stores it in a variable to make it convenient for you to work with. One key point with user provided input it that Python interprets everything the user submits as a string!

```py
answer = input("What would you like to eat today? ")

print("Great! We will have " + answer.lower() + " for dinner")
```

The `int()` function is used to tell Python to treat the input as a numerical value, not as a string, which may be required to utilise comparison operators.

```py
age = input("How old are you? ")

if int(age) <= 18:
    print("You are too young to play!")
else:
    print("You are allowed to play, you are old.")
```

The `+=` syntax below is an assignment operator, which adds the value on the right to the variable on the left. When used with strings, it is often used to provide longer messages to the user, for example when providing a more detailed prompt.

```py
prompt = "We've covered a lot of Python, including:\nVariables\nData types\nLists\nFor loops\nif statements\ndictionaries\n"
prompt += "What is your level of confidence with these topics, from 1-5?\n>"

answer = input(prompt)

if answer.isnumeric():
    if int(answer) < 6 and int(answer) > 0:
        print(f"You answered: {answer}!")
else:
    print("Not a valid rating")
```

The above example includes a method we haven't used so far: `.isnumeric()`, what do you think it does?

## While Loops

So far we've looped using for, which processes each item in an interable object once, then stops. Another way to run code repeatedly is the while loop, which we can control in a few different ways.

### Using a Counter

The below example initiates a while loop which continues until an external variable reaches a defined limit, and the variable is incremented on each loop.

```py
current_number = 1

while current_number <= 10:
    print(current_number)
    current_number += 1
```

### Letting a User Choose When to Quit

Another use case for a while loop is to provide the user with greater control over the app, such as letting them choose when to stop it.

```py
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "
message = ""

while message != 'quit':
    message = input(prompt)
    print(message)
```

#### Flags

Similar to a counter, you can also use an external flag, which is typically a boolean value, to define whether the loop should be running.

```py
loop_running = True

while loop_running:
    prompt = "This app will run until you quit by entering 'stop'."
    prompt += "Any other input will be repeated back\n>"
    my_phrase = input(prompt)
    if my_phrase != 'stop':
        print(f"You typed: {my_phrase}")
    else:
        loop_running = False
```

#### Infinite loop

The last two examples will run for as long as the system is powered up, unless the user meets one of the quit conditions. You should ensure that a quit condition has been included, or else you end up with an infinite loop, which for complex code that generates lots of data, can consume significant resources and cause slow down or even failure.

```py
#infinite loop... stop it with CTRL+C!
counter = 1

while counter:
    print(counter)
    counter += 1
```

### Continue Statements

`continue` is a method of skipping an iteration of the loop and jumping to the next one.

```py
#This is an example of using continue in a for loop
for letter in 'Noche':     
   if letter == 'h':
      continue
   print('Current Letter :', letter)
```

### Break Statements

`break` statements are yet another way of stopping a loop. One use case for this is when you want to create an app which runs indefinitely, provides multiple options to the user, such as through a menu, and one of the options is to quit.

```py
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
```

---

The last example has taken a few concepts that we've covered so far and brings them all together, including `while` loops, `input()`, `if-elif-else` statements, **assignment** operators, and **comparison** operators. If you can follow the logic, then you've made great progress. Try extending the code to add additional menu options.

---

Here's one more example of using the while loop to create more feature rich applications.

```py
destinations = []

while True:
    location = input("Tell me somewhere you have traveled to, or 'q' to quit\n>")
    if location != "q":
        destinations.append(location)
    else:
        break

print("You have visited:")
for x in destinations:
    print(f"\t-{x}")
```
