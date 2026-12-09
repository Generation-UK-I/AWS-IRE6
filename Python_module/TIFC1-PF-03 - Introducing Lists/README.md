# Introducing Lists

## Learning Objectives

- Explain what a Python list is and why they’re used
- Be able to create a list and populate it with elements
- Add, remove, and modify items in a list
- Apply a number of methods to manipulate or summarise lists

## I Also Have Another Cat Named Weasley

<img src="img/happy_weasley.jpg" width="300" />

Weasley's favorite time of day is also dinner time! Weasley's dinner time problems will help us with learning lists.

## Lists

Well, what is it? A list is one way of storing multiple pieces of data in a single variable. A list is a collection of items in a particular order. You can make a list that includes the letters of the alphabet, the digits from 0–9, or the names of all the people in your family (for me, my cats). In Python, square brackets `[ ]` indicate a list, and individual elements in the list are separated by commas. Here is an example of a simple list:

```py
#this is an example of a list
foods = ['tuna', 'chicken', 'beef', 'salmon']

print(foods)
```

You can see here that where our list is located and that it is encased in square brackets.

## Accessing Elements Within a List

Lists are ordered collections, when we create a list to hold items like numbers or words, each item in the list automatically gets a number to show its position within the list.

This number is called an **index**. To access an element in a list, write the name of the list followed by the index of the item enclosed in square brackets:

```py
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods[1])
```

One might think that tuna = `1`, salmon = `2`, mackerel = `3`, trout = `4`, but in Python (and many other programming languages) this is not the case.

Python follows a zero-based indexing convention, which means that that start of a list will be `0`, rather than `1`.

So: tuna = `0`, salmon = `1`, mackerel = `2`, trout = `3`.

Try the following code and change the numbers in the brackets to access different elements within a list.

```py
#this is an example of accessing items in a list
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods[0])
```

>Using the wrong index number is a common error (known called an *off by one*), but it's not an error as far as Python is concerned, it is valid code. This is why it is important to test your code with known values.

You can use negative numbers to access items in a list from the opposite direction - This means that [-1] will always retrieve the last item, even if you don’t know the length of the list. Give it a try in the above code to see how this works!

Index errors can also occur if you try to access an index that does not exist. Look at the following example:

```py
#this is an example of an index error
foods = ['tuna', 'salmon', 'mackerel', 'trout']
print(foods[4])
```

You should see from this code that an index error has occurred.

This is great, but what if I ran out of one of the items in the list? Is there a way I can modify or delete an item? What about add any additional items?

## Changing/Modifying Elements in a List

The syntax for modifying an element is similar to the syntax for accessing an element in a list. To change an element, use the name of the list followed by the index of the element you want to change, and then provide the new value you want that item to have.
Here is a simple example:

```py
#a simple example of how to modify an element in a list
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

foods[0] = 'chicken'
print(foods)
```

Try changing the numbers to access different elements within the list.

## Adding Elements to a List

Use `.append()` to add an item to the end of the list, it will not affect any of the other items.

```py
#this is an example of adding items to a list
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods)

foods.append('chicken')
print(foods)
```

Let's jump ahead a bit to make this code more interactive by adding user input!

```py
#this is an example of adding items to a list with user input
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods)

foods.append(input("Add another food item: "))
print(foods)
```

Reflect upon what you've learned so far... can you explain what is happening here?

## Inserting Elements into a List

`.append()` adds to the end of a list by default, but what if you want to insert elements in the middle of a list? What about the start of a list? You can do this using `.insert()` and the index position you want to insert the new element into the list.

Take a look at the following code and think about the syntax for inserting elements into a list. We start by choosing the list we want to insert a new item into followed by the `.insert()` method. Insert then requires two values, the index position you want to place the new item into and the item itself. Try running the following code, then tweaking it to verify how it works:

```py
#this is an example of inserting items anywhere to a list
foods = ["tuna", "salmon", "mackerel", "trout"]

print(foods)

foods.insert(1, 'chicken')
print(foods)
```

Try changing the index number to see how 'chicken' can be placed into different positions. You can also try using negative numbers too!

Challenge: Use the `input()` function to add a user selectable item into index position 0.

## Removing an Item in a List

There are a few ways to be able to remove an item from a list. You can use:

- `.pop()` - remove the last item
- `del` - remove an item by index number
- `.remove()` - remove an item by value

### Del Statements

If you know the position of the element you wish to delete from a list, you can use the `del` statement. However, after you use the `del` statement you can no longer access that element in the list for the rest of the code!

```py
#this is an example of using the del statement
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

del foods[1]
print(foods)
```

### The .pop() Method

You can also use the `.pop()` method to remove an item from a list. This will remove the last item in your list, but also lets you continue working with that item after removing it. Think of this like a stack of books - you take (or pop!) one book off the stack and start reading it, when done you may put it somewhere else, or discard it.

By default the `.pop()` method removes the last item, or an item from any position if you know the index number of the element to remove:

```py
#this is an example of using the pop() method in default mode
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

popped_food = foods.pop() #storing the food that was popped into the variable popped_food
print(foods)
print(popped_food) #notice here you can still access the element that was popped!
```

```py
#this is an example of using the pop() method
#This will show how to remove an item from a specified position
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

popped_food = foods.pop(1)
print(f"Sorry Noche, we do not have {popped_food} anymore!")
print(foods)
```

### The remove() Method

If you do not know the position of the element you wish to remove from a list, only the value, then use the `.remove()` method.

```py
#this is an example of using the remove() method
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

foods.remove('mackerel')
print(foods)
```

Try changing the 'mackerel' to other items in the list to remove them!

### The sort() Method

If you want to sort list permanently, use the `.sort()` method!

```py
#this is an example of using the sort() method
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)
foods.sort()
print(foods)
```

### The sorted() function

To sort a list temporarily, for example to allow easier manual review while maintaining the orginial list, use the `sorted()` function.

```py
#Example of using the sorted() function
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

print(sorted(foods))

print(foods)
```

### reverse()

To print a list in reverse order, use `.reverse()`

```py
#this is an example of printing a list in reverse order
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)

foods.reverse()
print(foods)
```

### len()

If you would like to find the length of a list, use `len()`.

```py
foods = ["tuna", "salmon", "mackerel", "trout"]
print(foods)
print(len(foods))
```

Try modifying the following code to use as many [list methods](https://www.w3schools.com/python/python_ref_list.asp) as you can.

```py
foods = ["tuna", "salmon", "mackerel", "trout"]

print("Okay Weasley, you can eat any of the following for dinner:")
print(f"You can eat {foods[0]} for dinner.")
print(f"You can eat {foods[1]} for dinner.")
print(f"You can eat {foods[2]} for dinner.")
print(f"You can eat {foods[3]} for dinner.")
```

Next: Intro to lists [exercises](./exercises/intro-lists-exercises.md)
