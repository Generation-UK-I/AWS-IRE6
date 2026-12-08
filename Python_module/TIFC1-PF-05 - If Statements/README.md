# If Statements

## Learning Objectives

- What is an IF Statement and how are they used?
  - What is the correct syntax?
  - How do you structure if-elif-else to carry out multiple tests?
- What are Boolean Expressions?
- What are comparison operators?
- Using IF statements with Lists and Loops

## Booleans

Boolean values are data type which we can assign to variables, the value is either TRUE or FALSE

### Boolean Expressions

This is a name for a conditional test which checks whether or not something is `TRUE` or `FALSE`; These values can be the answer for pretty much any question or statement that describes the real world, e.g.

- It is daytime: TRUE/FALSE
- The sky is blue: TRUE/FALSE
- Scout is a sausage: TRUE/FALSE
- Most people like biryani: TRUE/FALSE
- Fred is in a list of names: TRUE/FALSE
- 10 is greater than 20: TRUE/FALSE

## Writing If Statements

If statements are conditional statements or tests, they check whether an expression is true or false, then carry out operations based on the outcome.

The syntax for a basic if statement is as follows:

```text
if [logical test]:
    code to run if the test is true
```

We can describe if statements with simple real-world analogies.

1. I'm going to to get a drink from the local cafe, **if** they have hot chocolate I'll have one.
1. I'm going to the supermarket, **if** they have fresh bread I'll grab a loaf.
1. I'm driving to work, **if** the traffic is heavy I'll take the back roads
1. **If** it's raining I'll take an umbrella
1. **If** I'm hungry, (and I'm Katie) I'll get a spice bag

Rewritingh these scenarios as if statements would look like this:

```py
if hungry: # When this statement is true...
    Buy a spice bag # this line of code runs.
```

Now, let's take a look at a real one.

```py
food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("Enjoy your byriani!")
```

Try running the above code.

The code will prompt you in the terminal to order something, if you type in the word 'byriani', then you should see the response in the terminal is, ' "Enjoy your byriani!".

The first line of code created a variable called `food`, and the value of the  variable is provided by the user with the `input()` function. When executing the code Python will pause at this point and wait for a response.

Once you have typed in your order it will be stored in the `food` variable, and you can use it throughout the life of your code.

The second part of this code is the if statement, which in this case is checking whether your input is equal to byriani - which means we have a very limited menu right now. If you want a spice bag our code can't yet handle it!

The if statements always start with `if` and then a condition to evaluate, iIn this case the value of the `food` variable is compared to the word 'byriani', and if they match then the condition is True, and the indented line of code can run.

The comparison is done with a comparison operator, in this case a double equals sign: `==` which is how we check if one thing is the same as another. If they are then the result is the boolean `True`, if not then it's `False`.

## Comparison Operators

There are many different comparison operators in Python for comparing two values and returning True or False.

Try running each of the examples to see the behavior of the code; Try changing the numbers to see how the code would react differently!

1. Equal (`==`): Checks if two values are equal.

```py
x = 10
if x == 10:
    print("x is equal to 10")
```

2. Not Equal (`!=`): Checks if two values are not equal.

```py
y = 5
if y != 10:
    print("y is not equal to 10")
```

3. Greater Than (`>`): Checks if the value on the left is greater than the one on the right.

```py
a = 15
if a > 10:
    print("a is greater than 10")
```

4. Less Than (`<`): Checks if the value on the left is less than the one on the right.

```py
b = 3
if b < 10:
    print("b is less than 10")
```

5. Greater Than or Equal To (`>=`): Checks if the value on the left is greater than or equal to the one on the right.

```py
c = 7
if c >= 5:
    print("c is greater than or equal to 5")
```

6. Less Than or Equal To (`<=`): Checks if the value on the left is less than or equal to the one on the right.

```py
d = 4
if d <= 4:
    print("d is less than or equal to 4")
```

### Logical Operators

Python also includes logical operators which can be combined with comparison operators to create more complex if statements.

1. `and`: Combines two conditions, returns `True` only if both are true.

```py
number = 15

if number > 10 and number < 20:
    print("The number is between 10 and 20.")
```

2. `or`: Combines two conditions, returns `True` if at least one of them is true.

```py
number = 3

if number < 5 or number > 100:
    print("The number is either less than 5 or greater than 100.")
```

3. `not`: Negates a condition, returning `True` if the condition is false, and `False` if it's true.

```py
is_raining = False

if not is_raining:
    print("Let's go for a walk!")
```

The above three operators can be used with any data types in Python. They can also be combined with any of the other operators to add more conditions to your statement.

Here is an example using all three:

```py
age = 20
has_ticket = True
is_banned = False

if age >= 18 and has_ticket and not is_banned:
    print("You may enter the concert")
```

We also have...

### Identity operators

1. `is`: Checks if two variables point to the same object.

```py
number = 10

if number is 10:
    print("The number is exactly 10.")
```

2. `is not`: Checks if two variables point to different objects.

```py
number = 20

if number is not 10:
    print("The number is not 10.")
```

### Membership operators

3. `in`: Checks if a value is present within an iterable (like a list, string, etc.)

```py
text = "hello world"

if "hello" in text:
    print("'hello' is found in the text.")
```

4. `not in`: Checks if a value is not present within an iterable.

```py
text = "hello world"

if "goodbye" not in text:
    print("'goodbye' is not found in the text.")
```

There are many different operators we can use to compare values, they are very versatile and can be used in different use cases and wih different data types.

## If-Else Statements

Here's our code for ordering a byriani:

```py
food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("Enjoy your byriani!")
```

How can we make it handle different meals?

```py
food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("Enjoy your byriani!")
else:
    print(f"You have ordered {food}")
```

What happens now?

The else statement provides an alternative action if the condition in the if statement is False (i.e. `food` is not "byriani"). When we provide our input, the if statement runs, but if the comparison is False the first indented line of code is skipped, and the line following the `else` statement is executed instead.

But wait, there's more! We have other items from our scenerio to consider that we might want to introduce different actions for. This is where to 'elif' statement comes in. Take a look at our revised code below:

```py
food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("Enjoy your byriani!")
elif food.lower() == 'spice bag':
    print("Sorry, we're all out of spice... and bags!")
else:
    print(f"You have ordered {food}")
```

The elif statement stands for "else if." It provides an additional condition to check if the first if condition is False. If the first if condition is False and this elif condition is True (meaning the user input matches "cinnamon roll" in any case), the code inside this elif block action will be executed. If the elif condition is True, this line prints the message: You have ordered a cinnamon roll warmed up!. 

The else block provides a fallback action if none of the preceding if or elif conditions are True. If both the if and elif conditions are False, the code inside the else block will run. If the user's input does not match either "croissant" or "cinnamon roll," this line prints: This is not available... So I will go home!.

Now, think back to our scenario from the beginning. Let's put our entire scenario together into a single piece of code, adding all the options: 

```py
food = input("What would you like to order? \n")

if food.lower() == 'croissant':
    print("You have bought a croissant!")
elif food.lower() == 'cinnamon roll':
    print("You have ordered a cinnamon roll warmed up!")
elif food.lower() == ' brownie':
    print("You have ordered a brownie, warmed up with a scoop of ice cream.")
elif food.lower() == 'cheese danish':
    print("You have ordered a cheese danish to go!")
else:
    print("This is not available... So I will go home!")
```
In this code we have added more options to emulate the scenario we had before. For each of the different options, we have added another elif statement to create individual actions to execute in the event you choose brownie, cheese danish, or one of the other options. Your else statement is a fallback, so if any other foods are chosen the the else block will be executed, saying that the item is not available. Try running the above code to see how it works, keep notice of the behavior of the code. 

There is so much more we can do with lists though! We can combine it with topics we have learned before, for example!

## Checking Whether an Item is not in a list

```py
foods = ['tuna', 'sardines', 'chicken', 'beef']
unhappy_foods = 'avocado'

if unhappy_foods not in foods:
    print(unhappy_foods + " is not on the list, sorry!")
```

```py
foods = ['tuna', 'sardines', 'chicken', 'beef', 'avocado']
unhappy_foods = 'avocado'

if unhappy_foods not in foods:
    print(unhappy_foods + " is not on the list, sorry!")
else:
    print("Hooray we have it!")
```

## Using if statements with loops and lists

```py
foods = ['tuna', 'sardines', 'chicken', 'beef', 'avocado']

for food in foods:
    if food == 'chicken':
        print(f"I know you don't like chicken, but this is good for you!")
    else:
        print(f"We have {food} in the pantry, let's eat!")
       
print("No more food! Goodbye!")
```

## Having Multiple Lists!

```py
available_foods = ['tuna', 'sardines', 'halloumi', 'chicken', 'beef', 'salmon', 'avocado']
disliked_foods = ['chicken', 'beef', 'turkey', 'bacon']

for food in available_foods:
    if food in disliked_foods:
        print(f"I know you don't like this, but it is good for you!!")
    else:
        print(f"Yay! We have something you like!")
       
print("No more food! Goodbye!")
```


## Back to Our Code from the Start!

```py
foods = ['tuna', 'mackerel', 'salmon', 'sardines']

answer = input("What would you like to eat today boys?\n")

if answer.lower() == 'tuna':
    print(f"Okay, let's have {foods[0]} for dinner!" )
elif answer.lower() == 'mackerel':
    print(f"Okay, let's have {foods[1]} for dinner!")
elif answer.lower() == 'salmon':
    print(f"Okay, let's have {foods[2]} for dinner!")
elif answer == foods[3]:
    print(f"Okay, let's have {foods[3]} for dinner!")
else:
    print("Sorry boys! I only have chicken for dinner!")
```

# Next Up: Complete the Exercises!!
