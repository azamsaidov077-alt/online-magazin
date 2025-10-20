import psycopg2
import re


conn = psycopg2.connect(
    dbname="online_magazin",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(50) NOT NULL,
    is_admin BOOLEAN DEFAULT FALSE
);
""")
cur.execute("""
CREATE TABLE IF NOT EXISTS cards (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    number VARCHAR(16) UNIQUE NOT NULL,
    balance DECIMAL(10,2) DEFAULT 0
);
""")
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    count INTEGER DEFAULT 0
);
""")
cur.execute("""
CREATE TABLE IF NOT EXISTS history (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    product_id INTEGER REFERENCES products(id),
    qty INTEGER,
    subtotal DECIMAL(10,2)
);
""")
cur.execute("SELECT * FROM users WHERE is_admin=TRUE")
if not cur.fetchone():
    cur.execute(
        "INSERT INTO users (username, password, is_admin) VALUES (%s, %s, %s)",
        ("azam", "1234", True)
    )
    conn.commit()
    # print("✅ Default admin created: azam / 1234")
conn.commit()



class Card:
    def __init__(self, number, balance):
        self.number = number
        self.balance = balance

class User:
    def __init__(self, user_id, username, password, is_admin=False):
        self.id = user_id
        self.username = username
        self.password = password
        self.is_admin = is_admin
        self.cards = []
        self.cart = []
        self.history = []

class Product:
    def __init__(self, product_id, title, price, count):
        self.id = product_id
        self.title = title
        self.price = price
        self.count = count

class Market:
    def register(self):
        print("\n--- Register ---")
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        # Insert user into DB
        try:
            cur.execute("INSERT INTO users (username,password) VALUES (%s,%s) RETURNING id", (username,password))
            user_id = cur.fetchone()[0]
            conn.commit()
        except:
            print(" Username already exists")
            return
        user = User(user_id, username, password)
        print("Add 2 cards:")
        for i in range(2):
            while True:
                number = input(f"Card {i+1} number (16 digits): ").strip()
                if len(number) == 16 and number.isdigit():
                    break
                print(" Invalid card number. Must be 16 digits.")
            while True:
                try:
                    balance = float(input("Balance: "))
                    break
                except:
                    print(" Invalid balance")

            cur.execute("INSERT INTO cards (user_id,number,balance) VALUES (%s,%s,%s)", (user.id, number, balance))
            conn.commit()
            user.cards.append(Card(number, balance))
        print(f" User {username} registered with 2 cards!")

    def login(self):
        print("\n--- Login ---")
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        cur.execute("SELECT id, is_admin FROM users WHERE username=%s AND password=%s", (username,password))
        res = cur.fetchone()
        if res:
            user_id, is_admin = res
            user = User(user_id, username, password, is_admin)
            # Load user's cards
            cur.execute("SELECT number, balance FROM cards WHERE user_id=%s", (user.id,))
            for num, bal in cur.fetchall():
                user.cards.append(Card(num, bal))
            print(f" Welcome {username}!")
            return user
        print(" Login failed")
        return None

    def add_product(self):
        title = input("Product title: ").strip()
        try:
            price = float(input("Price: "))
            count = int(input("Count: "))
        except:
            print(" Invalid input")
            return
        cur.execute("INSERT INTO products (title,price,count) VALUES (%s,%s,%s)", (title,price,count))
        conn.commit()
        print(f" Product added: {title} | {price} | {count}")

    def show_products(self):
        cur.execute("SELECT id, title, price, count FROM products")
        rows = cur.fetchall()
        if not rows:
            print("No products available")
            return
        print("\nID | Name           | Price     | Count")
        print("----------------------------------------")
        for pid, title, price, count in rows:
            print(f"{pid:<3}| {title:<14}| {price:<9}| {count}")

    def delete_product(self):
        self.show_products()
        try:
            pid = int(input("Enter ID to delete: "))
        except:
            print(" Invalid input")
            return
        cur.execute("DELETE FROM products WHERE id=%s", (pid,))
        conn.commit()
        print(" Product deleted (if existed)")

    def add_to_cart(self, user):
        self.show_products()
        try:
            pid = int(input("Product ID: "))
            qty = int(input("Quantity: "))
        except:
            print(" Invalid input")
            return
        cur.execute("SELECT id, title, price, count FROM products WHERE id=%s", (pid,))
        res = cur.fetchone()
        if not res:
            print(" Product not found")
            return
        pid, title, price, count = res
        if count==0:
            print(" Out of stock")
            return
        buy_qty = min(qty, count)
        user.cart.append((Product(pid,title,price,count), buy_qty))
        print(f" Added {buy_qty} x {title} to cart")

    def show_cart(self, user):
        if not user.cart:
            print("Cart is empty")
            return
        print("\n# | Product       | Qty | Subtotal")
        print("-------------------------------")
        for i, (p,q) in enumerate(user.cart,1):
            subtotal = p.price * q
            print(f"{i:<2}| {p.title:<13}| {q:<3}| {subtotal:.2f}")
        total = sum(p.price*q for p,q in user.cart)
        print(f"Total: {total:.2f}")

    def checkout(self, user):
        if not user.cart:
            print("Cart empty")
            return
        total = sum(p.price*q for p,q in user.cart)
        print(f"\nTotal amount: {total:.2f}")
        print("Cards:")
        for i,c in enumerate(user.cards,1):
            print(f"{i}. {c.number} | Balance: {c.balance:.2f}")
        try:
            idx = int(input("Pay with card #: ")) - 1
            card = user.cards[idx]
        except:
            print(" Invalid selection")
            return
        if card.balance < total:
            print("❌ Insufficient balance")
            return

        for p,q in user.cart:
            deduct = min(q, p.count)

            cur.execute("UPDATE products SET count = count - %s WHERE id=%s", (deduct, p.id))

            cur.execute("INSERT INTO history (user_id, product_id, qty, subtotal) VALUES (%s,%s,%s,%s)",
                        (user.id, p.id, deduct, p.price*deduct))
        conn.commit()
        card.balance -= total
        user.cart = []
        print(f"✅ Payment done. Card balance: {card.balance:.2f}")

    def view_history(self, user):
        cur.execute("""
        SELECT p.title, h.qty, h.subtotal
        FROM history h
        JOIN products p ON h.product_id = p.id
        WHERE h.user_id=%s
        """, (user.id,))
        rows = cur.fetchall()
        if not rows:
            print("No history")
            return
        print("\nPurchase history:")
        for title, qty, subtotal in rows:
            print(f" {title} x{qty} = {subtotal:.2f}")


market = Market()
while True:
    print("\nMain menu: 1) Register  2) Login  3) Exit")
    ch = input(">>> ").strip()
    if ch=="1":
        market.register()
    elif ch=="2":
        user = market.login()
        if not user: continue
        if user.is_admin:
            while True:
                print("\nAdmin Panel: 1) Add 2) Show 3) Delete 4) Logout")
                cmd = input(">>> ").strip()
                if cmd=="1": market.add_product()
                elif cmd=="2": market.show_products()
                elif cmd=="3": market.delete_product()
                elif cmd=="4": break
        else:
            while True:
                print("\nUser Menu: 1) Show Products 2) Add to Cart 3) Show Cart 4) Checkout 5) History 6) Logout")
                cmd = input(">>> ").strip()
                if cmd=="1": market.show_products()
                elif cmd=="2": market.add_to_cart(user)
                elif cmd=="3": market.show_cart(user)
                elif cmd=="4": market.checkout(user)
                elif cmd=="5": market.view_history(user)
                elif cmd=="6": break
    elif ch=="3":
        print("Goodbye!")
        break
