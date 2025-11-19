import sqlite3

def create_table():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT, task TEXT, status TEXT DEFAULT 'PENDING')")

    conn.commit()
    conn.close()

def add_task(task):
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    conn.close()
    print("Task added successfully.")

def view_tasks():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    for task in tasks:
        print(task)

    conn.close()

def mark_done(task_id):
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET status = 'DONE' WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

create_table()

while True:
    choice = input("1. Add Task\n2. View Tasks\n3. Mark Task as Done\n4. Exit\nChoose an option: ")

    if choice == '1':
        task = input("Enter task: ")
        add_task(task)
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        task_id = int(input("Enter task ID to mark as done: "))
        mark_done(task_id)
    elif choice == '4':
        break
    else:
        print("Invalid choice. Please try again.")
