# Basic Chatbot

## Description

This project is a simple rule-based chatbot developed using Python. The chatbot interacts with the user through the console and provides predefined responses based on the user's input.

The chatbot continues the conversation until the user enters `bye`.

## Features

* Greets the user when they enter `hello` or `hi`
* Responds to "how are you"
* Responds when the user says they are fine
* Tells the chatbot's name
* Explains who the chatbot is
* Explains what the chatbot can do
* Provides help when the user enters `help`
* Responds to "thank you" and "thanks"
* Responds to "good morning"
* Responds to "good night"
* Handles unknown messages
* Ends the conversation when the user enters `bye`

## Technologies Used

* Python
* Functions
* `if-elif-else` statements
* `while` loop
* `input()` and `print()`
* Strings
* String methods: `.lower()` and `.strip()`

## Concepts Used

### 1. Function

The chatbot is created using a function:

```python
def chatbot():
```

### 2. While Loop

A `while True` loop is used to keep the chatbot running until the user enters `bye`.

### 3. If-Elif-Else

`if-elif-else` statements are used to compare the user's input with predefined messages and provide appropriate responses.

### 4. User Input

The `input()` function is used to take messages from the user.

### 5. String Handling

`.lower()` converts the user's input into lowercase, while `.strip()` removes unnecessary spaces from the beginning and end of the input.

## Example Conversation

```text
===================================
        BASIC CHATBOT
===================================
Hello! I am a simple chatbot.
You can talk to me using simple messages.
Type 'bye' anytime to exit.
-----------------------------------

You: hello
Bot: Hi! Nice to meet you!

You: how are you
Bot: I'm fine, thanks! How are you?

You: what is your name
Bot: My name is Python Bot.

You: who are you
Bot: I am a simple rule-based chatbot.

You: what can you do
Bot: I can respond to simple messages and have a basic conversation.

You: thank you
Bot: You're welcome!

You: bye
Bot: Goodbye! Have a nice day!

===================================
       Chatbot session ended.
===================================
```

## How to Run

1. Open the project in VS Code.
2. Open `chatbot.py`.
3. Run the Python file.
4. Enter a message in the terminal.
5. Continue interacting with the chatbot.
6. Type `bye` to end the conversation.

## Project Structure

```text
Python2
│
├── chatbot.py
└── README.md
```

## Conclusion

This project demonstrates the basic implementation of a rule-based chatbot using Python. It uses functions, loops, conditional statements, user input, output, and string handling to create a simple interactive conversation.
