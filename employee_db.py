import sqlite3

conn = sqlite3.connect("employees.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT,
    salary INTEGER
)
""")
conn.commit()

def read_number(prompt):
    # Keep asking until a whole number is typed, so a typo never stops the program
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("Please enter a whole number")

def add_employee():
    name = input("Name: ")
    role = input("Role: ")
    salary = read_number("Salary: ")
    cursor.execute("INSERT INTO employees VALUES (NULL, ?, ?, ?)", (name, role, salary))
    conn.commit()

def view_employees():
    cursor.execute("SELECT * FROM employees")
    for row in cursor.fetchall():
        print(row)

def update_employee():
    eid = read_number("Employee ID: ")
    salary = read_number("New Salary: ")
    cursor.execute("UPDATE employees SET salary=? WHERE id=?", (salary, eid))
    conn.commit()
    print("Employee updated" if cursor.rowcount else "Employee not found")

def delete_employee():
    eid = read_number("Employee ID: ")
    cursor.execute("DELETE FROM employees WHERE id=?", (eid,))
    conn.commit()
    print("Employee deleted" if cursor.rowcount else "Employee not found")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    ch = input("Choose: ")

    if ch == "1":
        add_employee()
    elif ch == "2":
        view_employees()
    elif ch == "3":
        update_employee()
    elif ch == "4":
        delete_employee()
    elif ch == "5":
        break
