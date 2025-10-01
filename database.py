import sqlite3
from datetime import datetime

# Connect and create DB if not exists
conn = sqlite3.connect('leave_mgmt.db')
cursor = conn.cursor()

# --- Database Helper Functions ---

def create_connection():
    return sqlite3.connect("leave_mgmt.db", check_same_thread=False)

def add_user(name, email, password, role, manager_id=None):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                (name, email, password, role, manager_id))
    conn.commit()
    conn.close()

def get_user(email, password):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    user = cur.fetchone()
    conn.close()
    return user

def get_managers():
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users WHERE role='Manager'")
    managers = cur.fetchall()
    conn.close()
    return managers

# USERS TABLE
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL,
    manager_id INTEGER,
    FOREIGN KEY(manager_id) REFERENCES users(id)
)
''')

# LEAVE REQUESTS TABLE
cursor.execute('''
CREATE TABLE IF NOT EXISTS leave_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER NOT NULL,
    date_applied TEXT NOT NULL,
    leave_type TEXT NOT NULL,
    comment TEXT,
    status TEXT DEFAULT 'Waiting',
    FOREIGN KEY(employee_id) REFERENCES users(id)
)
''')

# Check if users table is empty, then insert sample users
cursor.execute("SELECT COUNT(*) FROM users")
if cursor.fetchone()[0] == 0:
    # Insert 2 managers
    cursor.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                   ("Alice Manager", "alice@company.com", "alice123", "Manager", None))
    cursor.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                   ("Bob Manager", "bob@company.com", "bob123", "Manager", None))

    # Get manager IDs
    cursor.execute("SELECT id FROM users WHERE email = 'alice@company.com'")
    alice_id = cursor.fetchone()[0]
    cursor.execute("SELECT id FROM users WHERE email = 'bob@company.com'")
    bob_id = cursor.fetchone()[0]

    # Insert 3 employees assigned to managers
    cursor.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                   ("Charlie Employee", "charlie@company.com", "charlie123", "Employee", alice_id))
    cursor.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                   ("Diana Employee", "diana@company.com", "diana123", "Employee", bob_id))
    cursor.execute("INSERT INTO users (name, email, password, role, manager_id) VALUES (?, ?, ?, ?, ?)",
                   ("Evan Employee", "evan@company.com", "evan123", "Employee", bob_id))

# Check if leave_requests table is empty, then insert some sample data
cursor.execute("SELECT COUNT(*) FROM leave_requests")
if cursor.fetchone()[0] == 0:
    cursor.execute("SELECT id FROM users WHERE email = 'charlie@company.com'")
    charlie_id = cursor.fetchone()[0]

    cursor.execute("SELECT id FROM users WHERE email = 'diana@company.com'")
    diana_id = cursor.fetchone()[0]

    now = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("INSERT INTO leave_requests (employee_id, date_applied, leave_type, comment, status) VALUES (?, ?, ?, ?, ?)",
                   (charlie_id, now, "Sick", "Had fever", "Approved"))
    cursor.execute("INSERT INTO leave_requests (employee_id, date_applied, leave_type, comment, status) VALUES (?, ?, ?, ?, ?)",
                   (diana_id, now, "Personal", "Family event", "Waiting"))

conn.commit()
conn.close()
