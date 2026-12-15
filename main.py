from database import Manager_database
from datetime import datetime

db = Manager_database()


def greeting():
    hour = datetime.now().hour

    if 4 <= hour < 12:
        print("Good Morning")
    elif 12 <= hour < 18:
        print("Good Afternoon")
    elif 18 <= hour < 24:
        print("Good Evening")
    else:
        print("Grinding this late")

    print("What would you like to do?")
    print("Add / Delete / Show / Pending / Mark done / Quit")


def show_result(result):
    
    if result is None:
        return
    if isinstance(result, list):
        for row in result:
            print(row)
    else:
        print(result)


def ask_id(message):
    # Keeps asking until the user types a whole number
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a number.")



commands = {
    "show": db.show_all_task,
    "pending": db.show_pending_task,
}

greeting()

while True:
    command = input("> ").strip().lower()

    if command == "quit":
        db.close()
        print("Goodbye!")
        break

    elif command == "add":
        title = input("Task : ")
        priority = input("Priority (high/medium/low) : ")
        show_result(db.add_tasks(title, priority))

    elif command == "delete":
        task_id = ask_id("ID of the task to delete : ")
        show_result(db.delete_task(task_id))

    elif command == "mark done":
        task_id = ask_id("ID of the task you completed : ")
        show_result(db.mark_done(task_id))

    elif command in commands:
        show_result(commands[command]())

    else:
        print("Unknown command. Try: add, delete, show, pending, mark done, quit")