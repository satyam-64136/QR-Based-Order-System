import sqlite3
import os

def setup():
    # Create databases
    menu_conn = sqlite3.connect('menu.db')
    orders_conn = sqlite3.connect('orders.db')

    # Setup menu database
    with open('database/setup.sql', 'r') as sql_file:
        menu_conn.executescript(sql_file.read())

    # Setup orders database
    orders_conn.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        items TEXT NOT NULL,
        total REAL NOT NULL,
        status TEXT DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    # Commit and close
    menu_conn.commit()
    orders_conn.commit()
    menu_conn.close()
    orders_conn.close()

    # Create directories
    os.makedirs("QR_codes", exist_ok=True)
    os.makedirs("static/css", exist_ok=True)
    os.makedirs("static/js", exist_ok=True)

    print("✅ Setup completed successfully!")

if __name__ == "__main__":
    setup()
