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

Checking Whether an item is/isn't in a list

```py
fridge = ['tuna', 'sardines', 'chicken', 'beef']
favourite_food = 'salmon'

if favourite_food not in fridge:
    print("We don't have any " + favourite_food + ", I'm sorry!")
```

```py
fridge = ['tuna', 'sardines', 'chicken', 'beef', 'salmon']
favourite_food = 'salmon'

if favourite_food not in fridge:
    print("We don't have any " + favourite_food + ", I'm sorry!")
else:
    print(f"Yay, we have {favourite_food}")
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

The elif statement stands for `else if`. It provides an additional condition to check if the first if condition is False, before we get to the `else`.

You can include as many `elif`s as you want, so the `else` block is often used as a fallback action if none of the preceding `if` or `elif` conditions are `True`. 

```py
food = input("What would you like to order? \n")

if food.lower() == 'byriani':
    print("You have bought a byriani!")
elif food.lower() == 'spice bag':
    print("You have ordered a spice bag!")
elif food.lower() == ' taytos':
    print("You have ordered Taytos.")
elif food.lower() == 'butlers hot chocolate':
    print("You have ordered a Butlers Hot Chocolate to go!")
else:
    print(f"{food.title()} is not available... So I will go home!")
```

## Using if statements with loops and lists

It is common to embed an if statement within a for loop so that every item in our iterable can be tested against the if condition.

```py
fridge = ['tuna', 'sardines', 'chicken', 'beef', 'avocado']

for food in fridge:
    if food == 'sardines':
        print(f"I don't like sardines, I'm not eating that!")
    else:
        print(f"Yummy, I love {food}!")
       
print("No more food! Goodbye!")
```

## Working with Multiple Lists

```py
fridge = ['tuna', 'turkey', 'sardines', 'halloumi', 'chicken', 'beef', 'salmon', 'avocado']
disliked_foods = ['chicken', 'beef', 'turkey']

for food in fridge:
    if food in disliked_foods:
        print(f"I don't like {food}!")
    else:
        print(f"{food} is delicious!")
       
print("No more food! Goodbye!")
```

---

Next Up: Complete the [Exercises](./exercises/if-statements-exercises.md)
