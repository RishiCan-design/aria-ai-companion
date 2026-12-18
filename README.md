# ARIA

ARIA is a small AI assistant I'm building to learn Python, SQL and working with APIs. It runs in the terminal. You chat with it, it answers in short, playful messages using Google Gemini, and it can keep a to-do list for you in PostgreSQL.

It's still a work in progress, so a few things are rough.

## What it does right now

- Chats using the Gemini API. I gave it a pet-like personality through the system prompt.
- If one Gemini model fails or runs out of quota, it switches to the next model in a list and keeps the same conversation going.
- You can add, delete and complete tasks by typing things like "add a task", "remind me to drink water", "delete task 2" or "task 3 done". It asks you to confirm before it changes anything.
- It passes the current time and date to Gemini, and the pending tasks when you ask about tasks, so the answers match real data.
- Every conversation is saved to the database.

There's also `main.py`, my first version. It's a plain menu for managing tasks without any AI.

## Screenshots

### Terminal Chat & Persona
![ARIA Terminal Chat](screenshots/terminal-chat.png)

### PostgreSQL Database Logs (`session` & `messages` tables)
![PostgreSQL Session Table](screenshots/session-table.png)
![PostgreSQL Messages Table](screenshots/messages-table.png)


## How the database works

There are three tables, and the code creates them the first time it runs:

- `schedule` holds the tasks (title, priority, done or not, created time)
- `session` has one row for every time you start ARIA
- `messages` has one row for every exchange, saved as JSONB, with a foreign key pointing to its session

## Running it

You need Python 3, PostgreSQL with an empty database (I called mine `robo_db`), and a Gemini API key from Google AI Studio.

Install the libraries:

```
pip install google-genai psycopg2-binary
```

Then create a file called `config.py` next to the other files. It isn't in this repo because it holds my keys and password, so you'll need to make your own:

```python

import psycopg2

gemini_api_key = "your key here"

def connect_to_db():
    con = psycopg2.connect(
        host="localhost",
        user="postgres",
        database="robo_db",
        password="your database password",
        port="5432"
    )
    return con

```

Run ARIA with:

```
python brain.py
```

Or the older task menu with:

```
python main.py
```

Some things to try: say hi, then "remind me to call mom", then "what are my tasks?", then "task 1 done". Type `quit` to leave.

## Files

- `brain.py` - the chat, model switching, and the task commands
- `database.py` - the database code for tasks and chat history
- `connection.py` - connects to PostgreSQL
- `main.py` - the menu version without AI

## Things I want to add

- Loading old conversations so ARIA remembers earlier sessions
- Reading and summarizing Gmail
- A desktop window instead of the terminal
- A small REST API

Made by Rishikesh Salgare.
