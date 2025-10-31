from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session, Response
import sqlite3
import json
import qrcode
import os
import time

app = Flask(__name__)
app.secret_key = "supersecretkey"
app.static_folder = 'static'

# ---------- Database Setup ----------
def setup_database():
    try:
        # Menu Database
        menu_conn = sqlite3.connect('menu.db')
        menu_cursor = menu_conn.cursor()
        with open('database/setup.sql', 'r') as sql_file:
            menu_cursor.executescript(sql_file.read())
        menu_conn.commit()
        menu_conn.close()

        # Orders Database
        orders_conn = sqlite3.connect('orders.db')
        orders_cursor = orders_conn.cursor()

        # Create orders table if it doesn't exist
        orders_cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            items TEXT NOT NULL,
            total REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            table_number INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')

        # Check if the table_number column exists, if not, add it
        orders_cursor.execute("PRAGMA table_info(orders)")
        columns = [column[1] for column in orders_cursor.fetchall()]

        if 'table_number' not in columns:
            orders_cursor.execute('ALTER TABLE orders ADD COLUMN table_number INTEGER DEFAULT 1')

        orders_conn.commit()
        orders_conn.close()
        print("✅ Databases set up successfully!")
    except Exception as e:
        print(f"❌ Error setting up databases: {e}")

# ---------- Database Helpers ----------
def get_menu_conn():
    conn = sqlite3.connect('menu.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_orders_conn():
    conn = sqlite3.connect('orders.db')
    conn.row_factory = sqlite3.Row
    return conn

# ---------- Routes ----------
@app.route("/")
def home():
    return redirect(url_for("menu", shop_id=1))

@app.route("/menu/")
@app.route("/menu/<int:shop_id>")
def menu(shop_id=1):
    try:
        conn = get_menu_conn()
        menu_items = conn.execute("SELECT * FROM menu_items ORDER BY category, name").fetchall()
        categories = set(item["category"] for item in menu_items)
        return render_template("menu.html", menu_items=menu_items, categories=categories, shop_id=shop_id)
    except Exception as e:
        print(f"❌ Error fetching menu: {e}")
        return render_template("menu.html", menu_items=[], categories=set(), shop_id=shop_id)
    finally:
        if 'conn' in locals():
            conn.close()

@app.route("/place_order", methods=["POST"])
def place_order():
    data = request.json
    try:
        conn = get_orders_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO orders (items, total, status, table_number) VALUES (?, ?, ?, ?)",
            (json.dumps(data['items']), data['total'], 'pending', data.get('table_number', 1))
        )
        conn.commit()
        order_id = cursor.lastrowid
        return jsonify({"success": True, "order_id": order_id}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
    finally:
        if 'conn' in locals():
            conn.close()

@app.route("/admin")
def admin():
    try:
        conn = get_orders_conn()
        orders = conn.execute("SELECT * FROM orders ORDER BY created_at DESC").fetchall()

        # Parse the JSON string for each order
        for order in orders:
            order['items'] = json.loads(order['items'])

        return render_template("admin.html", orders=orders)
    except Exception as e:
        print(f"❌ Error fetching orders: {e}")
        return render_template("admin.html", orders=[])
    finally:
        if 'conn' in locals():
            conn.close()

@app.route("/update_order", methods=["POST"])
def update_order():
    data = request.json
    try:
        conn = get_orders_conn()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE orders SET status = ? WHERE id = ?",
            (data['status'], data['order_id'])
        )
        conn.commit()
        return jsonify({"success": True}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
    finally:
        if 'conn' in locals():
            conn.close()

@app.route("/stream_new_orders")
def stream_new_orders():
    def generate():
        last_order_id = 0
        while True:
            try:
                conn = get_orders_conn()
                cursor = conn.cursor()
                cursor.execute("SELECT id, total, table_number, items, status FROM orders WHERE id > ? ORDER BY created_at DESC", (last_order_id,))
                new_orders = cursor.fetchall()
                for order in new_orders:
                    order_dict = dict(order)
                    order_dict['items'] = json.loads(order_dict['items'])
                    yield f"data: {json.dumps(order_dict)}\n\n"
                    last_order_id = order_dict['id']
                conn.close()
            except Exception as e:
                print(f"Error streaming orders: {e}")
            time.sleep(1)  # Check for new orders every second
    return Response(generate(), mimetype='text/event-stream')

@app.route("/check_new_orders")
def check_new_orders():
    try:
        conn = get_orders_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT id, total, table_number FROM orders WHERE status = 'pending' ORDER BY created_at DESC LIMIT 5")
        new_orders = [{"id": row[0], "total": row[1], "table_number": row[2]} for row in cursor.fetchall()]
        return jsonify({"new_orders": new_orders}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'conn' in locals():
            conn.close()

@app.route("/generate_qr/<int:shop_id>")
def generate_qr(shop_id):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(f"http://127.0.0.1:5000/menu/{shop_id}")
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img_path = f"QR_codes/shop_{shop_id}.png"
    img.save(img_path)
    return f"QR code generated and saved to {img_path}"

# ---------- Run ----------
if __name__ == "__main__":
    setup_database()
    os.makedirs("QR_codes", exist_ok=True)
    os.makedirs("static/css", exist_ok=True)
    os.makedirs("static/js", exist_ok=True)
    app.run(debug=True, threaded=True)
