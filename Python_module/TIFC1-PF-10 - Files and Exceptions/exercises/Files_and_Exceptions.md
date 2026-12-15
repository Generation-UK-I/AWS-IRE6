# Files and Exceptions - Tasks

1. Make an attendance record by adding 10 names to a list then write the list to a file. Verify that the names have been saved by reading them from the file and printing them to the terminal - do not print from the list.

1. Open a blank file in your text editor and write a list of the topics we have covered in Python so far. Save the file as learning_python.txt in the same directory as your exercises from this chapter. Write a program that:

- Prints the contents by reading the entire file
- Prints the contents by looping over the file object
- Prints the contents by storing the lines in a list and then working with them outside the with block.

1. Write a program that asks the user to type messages until they type "quit". Append each message to a file called log.txt with a line number prefix. Then print the full log at the end.

1. Write a program that prompts the user to enter the name of a file. Try to open the file for reading. If the file does not exist, catch the FileNotFoundError exception and print a message indicating that the file could not be found. If the file exists, read its contents and display them.

1. Make two files, cats.txt and dogs.txt. Store at least three names of cats in the first file and three names of dogs in the second file. Write a program that tries to read these files and print the contents of the file to the screen. Wrap your code in a try-except block to catch the FileNotFound error, and print a friendly message if a file is missing. Rename one of the files and re-run to make sure the code in the except block executes properly.

1. Create a dictionary containing 5x KVPs comprising a name and an exam score (e.g. `{'Amara':89,'Yusuf':76,...}`). Write the dictionary to a file called results.json, then read it back and print each user's name and score in the format "Amara scored 89".

1. Save the following list of 'contacts' dictionaries to a file called `contacts.json`, then read it back and print a formatted summary for each contact.

```py
contacts = [
    {"name": "Alice", "email": "alice@example.com", "phone": "555-1234"},
    {"name": "Bob", "email": "bob@example.com", "phone": "555-5678"},
    {"name": "Charlie", "email": "charlie@example.com", "phone": "555-9012"},
]
```
