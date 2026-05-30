from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

def get_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="NewPassword123",
        database="ecommerce"
    )
    return conn

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Customers page
@app.route('/customers')
def customers():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers")
    data = cursor.fetchall()
    conn.close()
    return render_template('customers.html', customers=data)

# Products page
@app.route('/products')
def products():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.name, c.category_name, p.price, p.stock
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
    """)
    data = cursor.fetchall()
    conn.close()
    return render_template('products.html', products=data)

# Orders page
@app.route('/orders')
def orders():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.name, o.order_id,
        o.status, o.order_date
        FROM orders o
        JOIN customers c
        ON o.customer_id = c.customer_id
    """)
    data = cursor.fetchall()
    conn.close()
    return render_template('orders.html', orders=data)

# Revenue page
@app.route('/revenue')
def revenue():
    conn = get_db()
    cursor = conn.cursor()

    # Total revenue
    cursor.execute("""
        SELECT SUM(amount) FROM payments
        WHERE status='Completed'
    """)
    total = cursor.fetchone()[0]

    # Revenue per payment method
    cursor.execute("""
        SELECT payment_method, SUM(amount)
        FROM payments
        WHERE status='Completed'
        GROUP BY payment_method
    """)
    by_method = cursor.fetchall()

    conn.close()
    return render_template('revenue.html',
        total=total,
        by_method=by_method
    )

# Payments page
@app.route('/payments')
def payments():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.payment_id, c.name,
        p.amount, p.payment_method,
        p.status, p.payment_date
        FROM payments p
        JOIN orders o ON p.order_id = o.order_id
        JOIN customers c ON o.customer_id = c.customer_id
    """)
    data = cursor.fetchall()
    conn.close()
    return render_template('payments.html', payments=data)

if __name__ == '__main__':
    app.run(debug=True)