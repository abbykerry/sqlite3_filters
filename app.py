import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS tasks (
#     task_id INTEGER PRIMARY KEY,
#     title TEXT NOT NULL, 
#     description TEXT,
#     status TEXT
# )
# """)

# cursor.execute("""
# INSERT INTO tasks (title, description, status)
# VALUES (?, ?, ?)
# """, ("Study SQL", "Learn databases deeply", "pending"))

# update a task
# cursor.execute("""
# UPDATE tasks
# SET status = "pending"
# WHERE task_id = 2; """)

# cursor.execute("""
# UPDATE tasks
# SET status = "in-progress"
#  WHERE task_id = 4; """)                            

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks2 (
    task_id INTEGER PRIMARY KEY,
    title TEXT,
    category TEXT,
    status TEXT
)
""")

tasks = [
    ("Study SQL", "school", "pending"),
    ("Study Python", "school", "done"),
    ("Build Flask App", "project", "in progress"),
    ("Buy groceries", "personal", "pending"),
    ("Read SQL Basics", "school", "done"),
    ("Workout", "health", "pending"),
    ("Build Portfolio", "project", "pending"),
    ("Cook dinner", "personal", "done")
]

# cursor.executemany("""
# INSERT INTO tasks2 (title, category, status)
# VALUES (?, ?, ?)
# """, tasks)

cursor.execute("SELECT COUNT(*) FROM tasks2")
if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO tasks2 (title, category, status)
    VALUES (?, ?, ?)
    """, tasks)

# cursor.execute("""
# SELECT * FROM tasks2
# WHERE title LIKE '%Build%';
# """)
# print(cursor.fetchall())

# cursor.execute("""
# SELECT * FROM tasks2
# WHERE status IN ("pending", "done");
# """)
# print(cursor.fetchall())

# cursor.execute("""
# DELETE FROM tasks
# WHERE task_id = ?
# """, (1,))

# cursor.execute("SELECT * FROM tasks2")
# print(cursor.fetchall())

#using IN to filter values instead of OR

cursor.execute("""
SELECT * FROM tasks2
WHERE category IN ("personal", "health");
""")
print(cursor.fetchall())

cursor.execute("""
Select * FROM tasks2
WHERE task_id IN (1,3,5,7);

""")
print(cursor.fetchall())

# cursor.execute("DROP TABLE IF EXISTS tasks2")

# cursor.execute("DELETE FROM tasks2")
# cursor.execute("DELETE FROM sqlite_sequence WHERE name='tasks2'")
#cursor.execute("SELECT * FROM tasks") #It retrieves all columns (*) from every row in the tasks table.

#rows = cursor.fetchall() #fetchall() retrieves all rows returned by the SQL query and stores them in a Python list.

#print(rows)

conn.commit() #saves the table structure permanently
conn.close() #ends communication with the database