# Working with Lists

## Learning Objectives

In this session we will:

- Understand and use For Loops
- Use the Range function
- Use some more list functions
- Slice and Copy lists
- Understand Tuples vs. Lists

So far we have created several lists, and wrote a line of code for each element we want to interact with, for example:

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print("Okay Weasley, you can eat any of the following for dinner:")
print(f"You can eat {foods[0]} for dinner.")
print(f"You can eat {foods[1]} for dinner.")
print(f"You can eat {foods[2]} for dinner.")
print(f"You can eat {foods[3]} for dinner.")
```

The problem is this code is long and repetitive.

To reduce repetition and carry out an operation multiple times we can use a loop.

## For Loops

A **for loop** is used for iterating over a sequence, such as a list. Python will loop through each of the items in the sequence you have provided and carry out any specified processing. For example, imagine we have a list of Noche and Weasley's favorite food items:

The syntax for a for loop is as follows:

```py
for <each_item> in <list_of_items>:
    <execute_this_code_against_each_item>
    <run_many_lines_of_code_if_needed>
```

Re-writing the previous example using a for loop to access each element in the `foods` list looks like this.

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

for item in foods:
    print(f"You can eat {item} for dinner.")
```

When the code runs, it will iterate through each `item` in the `foods` list until each item in the list has been processed. In the code, `item` can be seen as a temporary variable that adopts each value in the list, one at a time, so that each element can be processed through the loop, without modifying the original list.

Try applying the logic to write a new basic for loop to iterate through one of your previous lists.

### Numerical Lists

Often our lists contain numbers rather than strings. we can make a numerical list using exactly the same syntax:

```py
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# We can simply print the numbers...
for number in numbers:
    print(number)

# Or carry out additional processing against each value...
for number in numbers:
    print(number * 10)
```

### The range() function

We could use a numerical list, such as in the previous example, simply to make our loop run a set number of times, such as in this example:

```py
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# The values in the list are not used in the following code
for number in numbers:
    print("Making a pizza...")
```

However, this is not very efficient code, and if you need to run your loops hundreds of times you would need to write a massive list.

Python’s `range()` function makes it easy to generate a series of numbers within limits you define. The syntax to use `range()` is as follows:

```py
range(start, stop, step)
```

- The start integer is what number you want to start from, by default the starting number is 0 unless specified.
- The stop integer is where you  want to end or what you wnat to count until.
- The step number specifies the incrementation or what would you like to count up by.

The start and step integers are optional, only the stop integer is mandatory.

Run the following code to see how range works:

```py
for value in range(1,10):
    print(value)
```

You may notice that the output stops one before the stop integer:

```py
1
2
...
8
9
```

Python has a 'one off' behavior, so will not show the last value; The reason goes back to zero-based indexing, which was discussed in the last module. In the following code instead of specifying a starting number, only a final number is given.

```py
for value in range(5):
    print(value)
```

Without a starting number the output is:

```py
0
1
2
3
4
```

Python did count 5 numbers, but starts from 0 when counting.

If you would like to count from 1-5 exactly, you will need to put the final number as 6 like so.

```py
for value in range(1,6):
    print(value)
```

Run the following code to demonstrate the step value:

```py
for value in range(2,21,2):
    print(value)
```

### The list() function

`list()` is a Python function that makes a new list, the syntax for using `list()`, is as follows:

```py
list([iterable])
```

Iterables are an optional parameter that can be any iterable (like a list, tuple, set, or string). If no argument is provided, it creates an empty list. For example:

```py
new_list = list()
```

This piece of code create an empty list that you can append items into. If you would like to create a list from an iterable, you could try:

```py
my_list = list('hello noche')

print(my_list)
```

If you want to make a list of numbers, you can convert the results of `range()` directly into a list using the `list()` function. When you wrap `list()` around a call to the `range()` function, the output will be a list of numbers. Here is an example of this:

```py
numbers = list(range(1,6))
print(numbers)
```

The output of this will be:

```py
[1, 2, 3, 4, 5]
```

You could even use these functions to skip numbers in a given range using `list()`, here is an example of this:

```py
even_numbers = list(range(2,11,2))
print(even_numbers)
```

### Finding min, max, and sum of digits

Python includes many statistical functions built in, such as tools that allow you to to find the minimum, maximum and the sum of values in a list:

```py
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))
print(max(digits))
print(sum(digits))
```

Try creating a list, then use `min()`, `max()`, and `sum()` to print different outputs.

## Back to Our Teaching Assistants

<img src="img/happy_weasley.jpg" width="300" />

## Slicing a List

Slicing a list in Python creates a new list from a chunk of the original one. You can choose where to start, where to stop, and how many steps to take between elements. The syntax is very similar to what we learned with `range()`, the syntax for slicing a list is:

```py
your_list[start:stop:step]
```

Let's take a look at Weasley and Noche's list of dinner items to show some examples. We will start with a list of their favorite foods, then will practice slicing the list. RUN each of the following example codes to see how it works. Feel free to change the index numbers to see what happens! Here is an example of omitting the start or stop index number:

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods[0:2])
```

The output will begin from the start of the list. The slice was made at index number 2 of our list, so considering the off by one behaviour, this means that the output will be:

```py
['tuna', 'salmon']
```

Try changing the stop index number to see how you can manipulate the output.

If you omit either the starting index the slice will begin from the start of the list; if you omit the ending index it will slice to the end, as seen in this example:

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods[1:])
```

Expected output:

```py
['salmon', 'mackerel', 'trout']
```

Finally try using the step element when slicing:

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods[::2])
# This would be the same as writing print(foods[0:3:2])
```

### Copying a List

To copy a list, you can make a slice that includes the entire original list by omitting the first index and the second index (`[:]`). This tells Python to make a slice that starts at the first item and ends with the last item, producing a copy of the entire list.

```py
weasley_foods = ["tuna", "salmon", "mackerel", "trout"]
# Make a new list which is a copy of the first
noche_foods = weasley_foods[:]

# Add an additional item to list 1
weasley_foods.append('chicken')
# Add an additional item to list 2
noche_foods.append('cheese')

# Print both lists to verify they are unique
print("The foods Weasley likes to eat are: ")
print(weasley_foods)
print("The foods Noche likes to eat are: ")
print(noche_foods)
```

### Looping Through a Slice

You can use a slice in a for loop if you want to loop through a subset of the elements in a list.

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print("Alright Weasley and Noche, this is what we can have for dinner: ")
for food in foods[0:4]:
    print(food.title())
```

>Notice: There is no index 4, but the slice stops one before that.

Another example:

```py
plants = ['hawthoria', 'palm', 'pothos', 'barrel cactus', 'prayer plant']
print("Here are my top 3 plants:")
for plant in plants[0:3]:
    print(plant.title())
```

## Tuples

A tuple looks just like a list except you use parentheses instead of square brackets.

Tuples are immutable lists, or a list that cannot change.

Use them if you do not want the values to changes throughout the life of a program.

```py
# A simple tuple
plants = ('cacti', 'pothos', 'eucalyptus')
print(plants)
```

```py
# Accessing an element in a tuple is the same as accessing one in a list
plants = ('cacti', 'pothos', 'eucalyptus')
print(plants[0])
```

### Redefining a Tuple

Although you cannot change the elements in a tuple, you can assign a new value to the variable that represents the tuple.

```py
plants = ('cacti', 'pothos', 'eucalyptus')
for plant in plants:
    print(plant)

plants = ('palm', 'tree', 'lily pad')
for plant in plants:
    print(plant)
   
print(plants)
```

---

Now move onto the Working with Lists [Exercises](./exercises/working-with-lists-exercises.md)
