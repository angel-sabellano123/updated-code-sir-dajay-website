from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
from datetime import datetime
from flask import jsonify

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # replace with a secure random key

# ----------------------------
# DATABASE CONNECTION
# ----------------------------
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# ----------------------------
# PRODUCTS DATA
# ----------------------------
PRODUCTS = [
    {"id": 1, "category": "materials", "name": "Yarn", "price": 20.00, "image": "/static/images/yarn.jpg"},
    {"id": 2, "category": "materials", "name": "Crochet Hooks", "price": 50.00, "image": "/static/images/hooks.jpg"},
    {"id": 3, "category": "materials", "name": "Scissors", "price": 25.00, "image": "/static/images/scissors.jpg"},
    {"id": 4, "category": "materials", "name": "Stitch Markers", "price": 70.00, "image": "/static/images/stitch.jpg"},
    {"id": 10, "category": "flowers", "name": "Rose", "price": 40.00, "image": "/static/images/rose.jpg"},
    {"id": 11, "category": "flowers", "name": "Lily", "price": 30.00, "image": "/static/images/lily.jpg"},
    {"id": 12, "category": "flowers", "name": "Sunflower", "price": 35.00, "image": "/static/images/sunflower.jpg"},
    {"id": 13, "category": "flowers", "name": "Orchid", "price": 50.00, "image": "/static/images/orchid.jpg"},
    {"id": 20, "category": "homedecor", "name": "Pillow Covers", "price": 200.00, "image": "/static/images/pillowcover.jpg"},
    {"id": 21, "category": "homedecor", "name": "Couch Arm Rest Organizer", "price": 300.00, "image": "/static/images/organizer.jpg"},
    {"id": 22, "category": "homedecor", "name": "TV Cover", "price": 250.00, "image": "/static/images/tvcover.jpg"},
    {"id": 23, "category": "homedecor", "name": "Wall Hanging Decor", "price": 350.00, "image": "/static/images/wallhanging.jpg"},
    {"id": 24, "category": "homedecor", "name": "Crochet Rug", "price": 300.00, "image": "/static/images/rug.jpg"},
    {"id": 25, "category": "homedecor", "name": "Curtain Tiebacks", "price": 400.00, "image": "/static/images/tiebacks.jpg"},
    {"id": 30, "category": "toys", "name": "Amigurumi Animals", "price": 200.00, "image": "/static/images/animals.jpg"},
    {"id": 31, "category": "toys", "name": "Stuffed Dolls", "price": 200.00, "image": "/static/images/dolls.jpg"},
    {"id": 32, "category": "toys", "name": "Teddy Bears", "price": 200.00, "image": "/static/images/bears.jpg"},
    {"id": 33, "category": "toys", "name": "Bunny Plushies", "price": 200.00, "image": "/static/images/bunny.jpg"},
    {"id": 34, "category": "toys", "name": "Crochet Ball (Soft Toy)", "price": 200.00, "image": "/static/images/ball.JPG"},
    {"id": 35, "category": "toys", "name": "Mini Dinosaurs", "price": 200.00, "image": "/static/images/dino.jpg"},
    {"id": 36, "category": "toys", "name": "Octopus Plushies", "price": 200.00, "image": "/static/images/octopus.jpg"},
    {"id": 37, "category": "toys", "name": "Elephant Stuffed Toy", "price": 200.00, "image": "/static/images/elepant.jpg"},
    {"id": 40, "category": "blanket", "name": "Single Crochet Blanket", "price": 500.00, "image": "/static/images/single.jpg"},
    {"id": 41, "category": "blanket", "name": "Double Crochet Blanket", "price": 600.00, "image": "/static/images/double.jpg"},
    {"id": 42, "category": "blanket", "name": "Half Double Crochet Blanket", "price": 550.00, "image": "/static/images/half.jpg"},
    {"id": 43, "category": "blanket", "name": "Granny Square Blanket", "price": 700.00, "image": "/static/images/granny.jpg"},
    {"id": 44, "category": "blanket", "name": "Solid Granny Square Blanket", "price": 750.00, "image": "/static/images/solid.jpg"},
    {"id": 50, "category": "booties", "name": "Baby Booties", "price": 150.00, "image": "/static/images/baby.jpg"},
    {"id": 51, "category": "booties", "name": "Animal Crochet Booties", "price": 180.00, "image": "/static/images/animal.jpg"},
    {"id": 52, "category": "booties", "name": "Cowboy Crochet Booties", "price": 200.00, "image": "/static/images/cowboy.jpg"},
    {"id": 53, "category": "booties", "name": "Cowgirl Booties", "price": 200.00, "image": "/static/images/cowgirl.jpg"},
    {"id": 60, "category": "scarf", "name": "Single Crochet Scarf", "price": 250.00, "image": "/static/images/singles.jpg"},
    {"id": 61, "category": "scarf", "name": "Double Crochet Scarf", "price": 300.00, "image": "/static/images/doubles.jpg"},
    {"id": 62, "category": "scarf", "name": "Half Double Crochet Scarf", "price": 280.00, "image": "/static/images/halfs.jpg"},
    {"id": 63, "category": "scarf", "name": "Treble Crochet Scarf", "price": 320.00, "image": "/static/images/trebles.jpg"},
    {"id": 64, "category": "scarf", "name": "Granny Stitch Scarf", "price": 350.00, "image": "/static/images/grannys.jpg"},
    {"id": 70, "category": "basket", "name": "Round Basket", "price": 250.00, "image": "/static/images/round.jpg"},
    {"id": 71, "category": "basket", "name": "Oval Basket", "price": 300.00, "image": "/static/images/oval.jpg"},
    {"id": 72, "category": "basket", "name": "Mini Basket", "price": 150.00, "image": "/static/images/mini.jpg"},
    {"id": 73, "category": "basket", "name": "Storage Basket", "price": 350.00, "image": "/static/images/storage.jpg"},
    {"id": 74, "category": "basket", "name": "Handled Basket", "price": 400.00, "image": "/static/images/handled.jpg"},
]

# ----------------------------
# HOME & CATEGORY ROUTES
# ----------------------------
@app.route("/")
def home():
    return render_template("homepage.html")

@app.route("/landingpage")
def landingpage():
    # Pass all products to the landing page so users can add them to cart
    return render_template("landingpage.html", products=PRODUCTS)

@app.route("/materials")
def materials():
    prods = [p for p in PRODUCTS if p["category"] == "materials"]
    return render_template("materials.html", products=prods)

@app.route("/flowers")
def flowers():
    prods = [p for p in PRODUCTS if p["category"] == "flowers"]
    return render_template("flowers.html", products=prods)

@app.route("/homedecor")
def homedecor():
    prods = [p for p in PRODUCTS if p["category"] == "homedecor"]
    return render_template("homedecor.html", products=prods)

@app.route("/toys")
def toys():
    prods = [p for p in PRODUCTS if p["category"] == "toys"]
    return render_template("toys.html", products=prods)

@app.route("/blanket")
def blanket():
    prods = [p for p in PRODUCTS if p["category"] == "blanket"]
    return render_template("blanket.html", products=prods)

@app.route("/booties")
def booties():
    prods = [p for p in PRODUCTS if p["category"] == "booties"]
    return render_template("booties.html", products=prods)

@app.route("/scarf")
def scarf():
    prods = [p for p in PRODUCTS if p["category"] == "scarf"]
    return render_template("scarf.html", products=prods)

@app.route("/basket")
def basket():
    prods = [p for p in PRODUCTS if p["category"] == "basket"]
    return render_template("basket.html", products=prods)

@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

# ----------------------------
# AUTH ROUTES
# ----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    conn = get_db_connection()
    total_users = conn.execute("SELECT COUNT(*) as total FROM users").fetchone()["total"]
    first_user = total_users == 0  # True if no users yet
    conn.close()

    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        address = request.form["address"]
        contact = request.form["contact"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            flash("Passwords do not match!", "danger")
            return redirect(url_for("register"))

        try:
            conn = get_db_connection()
            if first_user:
                role = "admin"
                is_approved = 1
            else:
                role = request.form["role"]  # seller or client
                is_approved = 0

            conn.execute("""
                INSERT INTO users (fullname, email, address, contact, password, role, is_approved)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (fullname, email, address, contact, password, role, is_approved))
            conn.commit()
            conn.close()

            if first_user:
                flash("Admin account created successfully!", "success")
            else:
                flash("Registration successful! Waiting for admin approval.", "info")

            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Email already exists. Try another one.", "danger")

    return render_template("register.html", first_user=first_user)


@app.route("/seller/approve_accounts")
def approve_accounts():
    if session.get("role") != "admin":
        flash("Access denied.", "danger")
        return redirect(url_for("login"))

    conn = get_db_connection()
    pending_users = conn.execute("SELECT * FROM users WHERE is_approved=0").fetchall()
    conn.close()

    return render_template("approve_accounts.html", users=pending_users)

import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'static/avatars'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload_avatar', methods=['POST'])
def upload_avatar():
    if 'user_id' not in session:
        return {"success": False}, 401

    if 'avatar' not in request.files:
        return {"success": False}, 400

    file = request.files['avatar']
    if file.filename == '' or not allowed_file(file.filename):
        return {"success": False}, 400

    filename = secure_filename(f"user_{session['user_id']}_{file.filename}")
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    file.save(file_path)

    # Update session and DB
    session['user_avatar'] = url_for('static', filename=f'avatars/{filename}')

    conn = get_db_connection()
    conn.execute("UPDATE users SET avatar=? WHERE id=?", (filename, session['user_id']))
    conn.commit()
    conn.close()

    return {"success": True, "avatar_url": session['user_avatar']}

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        contact = request.form["contact"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE contact=? AND password=?",
            (contact, password)
        ).fetchone()
        conn.close()

        if user:
            if user["is_approved"] == 0:
                flash("Your account is still pending admin approval.", "warning")
                return redirect(url_for("login"))

            # Safe access using "column" in user.keys()
            session["user_id"] = user["id"]
            session["user_name"] = user["fullname"] if "fullname" in user.keys() else "Unknown User"
            session["user_email"] = user["email"] if "email" in user.keys() else "Not provided"
            session["user_phone"] = user["contact"] if "contact" in user.keys() else ""
            session["role"] = user["role"] if "role" in user.keys() else "client"

            # Safe avatar handling
            if "avatar" in user.keys() and user["avatar"]:
                session["user_avatar"] = url_for('static', filename=f'avatars/{user["avatar"]}')
            else:
                session["user_avatar"] = None  # no avatar yet

            flash("Login successful!", "success")

            # Redirect based on role
            role = session["role"]
            if role == "admin":
                return redirect(url_for("admin_dashboard"))
            elif role == "seller":
                return redirect(url_for("seller_dashboard"))
            else:
                return redirect(url_for("landingpage"))

        else:
            flash("Invalid contact or password.", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))

# ----------------------------
# CART & CHECKOUT
# ----------------------------
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if "user_id" not in session:
        flash("Please login first.", "danger")
        return redirect(url_for("login"))

    user_id = session["user_id"]
    conn = get_db_connection()
    cur = conn.cursor()

    # Kunin cart items ng user
    cart = cur.execute("SELECT * FROM cart WHERE user_id = ?", (user_id,)).fetchall()
    if not cart:
        flash("Your cart is empty!", "warning")
        return redirect(url_for("matcart"))

    total = sum(item['price'] * item['quantity'] for item in cart)

    # Get user address from database (used in both GET and error handling)
    user_db = cur.execute("SELECT address FROM users WHERE id = ?", (user_id,)).fetchone()
    user_address = user_db['address'] if user_db and user_db['address'] else ''

    # GET request - show checkout form
    if request.method == 'GET':
        user_info = {
            'user_name': session.get('user_name', ''),
            'user_phone': session.get('user_phone', ''),
            'user_email': session.get('user_email', ''),
            'user_address': user_address
        }
        conn.close()
        return render_template("checkout.html", items=cart, total=total, user=user_info)

    # POST request - process checkout
    try:
        fullname = request.form.get('fullname', '').strip()
        contact = request.form.get('contact', '').strip()
        address = request.form.get('address', '').strip()
        payment_method = request.form.get('payment', '').strip()

        # Validate required fields
        if not fullname or not contact or not address or not payment_method:
            flash("Please fill in all required fields.", "danger")
            user_info = {
                'user_name': session.get('user_name', ''),
                'user_phone': session.get('user_phone', ''),
                'user_email': session.get('user_email', ''),
                'user_address': user_address
            }
            conn.close()
            return render_template("checkout.html", items=cart, total=total, user=user_info)

        # INSERT INTO orders with shipping info
        cur.execute("""
            INSERT INTO orders (user_id, total, status, created_at, payment_method, shipping_fullname, shipping_contact, shipping_address)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, total, "pending", datetime.now(), payment_method, fullname, contact, address))
        order_id = cur.lastrowid

        # INSERT INTO order_items kasama seller_id
        for item in cart:
            # Kunin seller_id mula sa products table
            # Kung walang product o seller_id ay NULL, set to 0 (default/system products)
            product = cur.execute("SELECT seller_id FROM products WHERE id = ?", (item['product_id'],)).fetchone()
            if product and product['seller_id'] is not None:
                seller_id = product['seller_id']
            else:
                seller_id = 0  # Default products from landing page

            cur.execute("""
                INSERT INTO order_items (order_id, product_id, product_name, price, quantity, seller_id)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (order_id, item['product_id'], item['product_name'], item['price'], item['quantity'], seller_id))

        # CLEAR CART
        cur.execute("DELETE FROM cart WHERE user_id = ?", (user_id,))

        conn.commit()
        conn.close()

        flash("Order placed successfully!", "success")
        return redirect(url_for("my_orders"))
    except Exception as e:
        conn.rollback()
        # Re-fetch cart in case it was modified
        conn2 = get_db_connection()
        cart = conn2.execute("SELECT * FROM cart WHERE user_id = ?", (user_id,)).fetchall()
        total = sum(item['price'] * item['quantity'] for item in cart) if cart else 0
        user_db = conn2.execute("SELECT address FROM users WHERE id = ?", (user_id,)).fetchone()
        user_address = user_db['address'] if user_db and user_db['address'] else ''
        conn2.close()
        
        flash(f"An error occurred while processing your order: {str(e)}", "danger")
        user_info = {
            'user_name': session.get('user_name', ''),
            'user_phone': session.get('user_phone', ''),
            'user_email': session.get('user_email', ''),
            'user_address': user_address
        }
        return render_template("checkout.html", items=cart, total=total, user=user_info)


@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    if 'user_id' not in session:
        flash("Please log in to add items to cart.", "warning")
        return redirect(url_for("login"))

    user_id = session['user_id']
    conn = get_db_connection()

    for p in PRODUCTS:
        sel = request.form.get(f"item_{p['id']}_selected")
        qty = request.form.get(f"item_{p['id']}_qty", type=int)
        if sel and qty and qty > 0:
            existing = conn.execute("SELECT * FROM cart WHERE user_id = ? AND product_id = ?", (user_id, p['id'])).fetchone()
            if existing:
                new_qty = existing['quantity'] + qty
                conn.execute("UPDATE cart SET quantity = ? WHERE id = ?", (new_qty, existing['id']))
            else:
                conn.execute(
                    "INSERT INTO cart (user_id, product_id, product_name, price, quantity) VALUES (?, ?, ?, ?, ?)",
                    (user_id, p['id'], p['name'], p['price'], qty)
                )
    conn.commit()
    conn.close()
    flash("Selected items added to cart.", "success")
    return redirect(url_for("matcart"))

@app.route("/matcart")
def matcart():
    if 'user_id' not in session:
        flash("Please log in to view your cart.", "warning")
        return redirect(url_for("login"))

    conn = get_db_connection()
    items = conn.execute("SELECT * FROM cart WHERE user_id = ?", (session['user_id'],)).fetchall()
    conn.close()
    total = sum(item['price'] * item['quantity'] for item in items)
    return render_template("matcart.html", items=items, total=total)

@app.route("/update_matcart", methods=["POST"])
def update_matcart():
    if 'user_id' not in session:
        flash("Please log in.", "warning")
        return redirect(url_for("login"))
    conn = get_db_connection()
    for key, value in request.form.items():
        if key.startswith("qty_"):
            cart_id = int(key.split("_", 1)[1])
            new_qty = int(value)
            if new_qty <= 0:
                conn.execute("DELETE FROM cart WHERE id = ?", (cart_id,))
            else:
                conn.execute("UPDATE cart SET quantity = ? WHERE id = ?", (new_qty, cart_id))
    conn.commit()
    conn.close()
    flash("Cart updated.", "success")
    return redirect(url_for("matcart"))


@app.route("/wishlist")
def wishlist():
    return render_template("wishlist.html")


@app.route("/search_ajax")
def search_ajax():
    query = request.args.get("q", "").strip().lower()
    matches = [
        {"name": p["name"], "category": p["category"], "image": p["image"]}
        for p in PRODUCTS if query in p["name"].lower()
    ] if query else []
    return jsonify(matches)

@app.route("/my_orders")
def my_orders():
    if 'user_id' not in session:
        flash("Please log in to view your orders.", "warning")
        return redirect(url_for("login"))

    user_id = session['user_id']
    status_filter = request.args.get('status')  # optional filter

    conn = get_db_connection()
    if status_filter:
        orders = conn.execute(
            "SELECT * FROM orders WHERE user_id = ? AND status = ? ORDER BY created_at DESC",
            (user_id, status_filter)
        ).fetchall()
    else:
        orders = conn.execute(
            "SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,)
        ).fetchall()

    orders_detail = []
    for order in orders:
        items = conn.execute(
            "SELECT * FROM order_items WHERE order_id = ?", (order['id'],)
        ).fetchall()
        orders_detail.append({
            "order": order,
            "items": items
        })

    conn.close()
    return render_template("my_orders.html", orders=orders_detail)


@app.route("/api/my_orders_status")
def api_my_orders_status():
    if 'user_id' not in session:
        return jsonify({"status": "error", "message": "Not logged in"}), 403

    user_id = session['user_id']
    conn = get_db_connection()
    orders = conn.execute(
        "SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC", (user_id,)
    ).fetchall()

    orders_detail = []
    for order in orders:
        items = conn.execute(
            "SELECT * FROM order_items WHERE order_id = ?", (order['id'],)
        ).fetchall()

        # Get user info from database to ensure we have the correct name
        user = conn.execute("SELECT fullname FROM users WHERE id = ?", (user_id,)).fetchone()
        user_name = user['fullname'] if user else session.get('user_name', 'Unknown')

        orders_detail.append({
            "order": {
                "id": order["id"],
                "user_name": user_name,
                "total": order["total"],
                "status": order["status"],
                "created_at": order["created_at"]
            },
            "items": [dict(i) for i in items]
        })

    conn.close()
    return jsonify({"status": "success", "orders": orders_detail})

@app.route("/check_session")
def check_session():
    return jsonify(dict(session))


@app.route("/search_suggestions")
def search_suggestions():
    query = request.args.get("query", "").lower()
    all_items = [
        "crochet bag", "handmade basket", "crochet flowers",
        "baby booties", "knitted scarf", "crochet blanket"
    ]
    suggestions = [item for item in all_items if query in item.lower()]
    return jsonify(suggestions)

from flask import request, render_template

@app.route("/search")
def search():
    query = request.args.get("query", "").lower()

    # Sample products (palitan mo ito with your database results later)
    all_products = [
        {"name": "Crochet Bag", "image": "bag.jpg"},
        {"name": "Handmade Basket", "image": "basket.jpg"},
        {"name": "Crochet Flowers", "image": "flowers.jpg"},
        {"name": "Baby Booties", "image": "booties.jpg"},
        {"name": "Knitted Scarf", "image": "scarf.jpg"},
        {"name": "Crochet Blanket", "image": "blanket.jpg"},
    ]

    results = [p for p in all_products if query in p["name"].lower()]

    return render_template("search_results.html", query=query, results=results)


# ----------------------------
# ORDER HELPER
# ----------------------------
def get_orders_by_status(user_id, status=None):
    conn = get_db_connection()
    if status:
        orders = conn.execute("SELECT * FROM orders WHERE user_id = ? AND status = ? ORDER BY created_at DESC",
                              (user_id, status)).fetchall()
    else:
        orders = conn.execute("SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC",
                              (user_id,)).fetchall()
    orders_detail = []
    for order in orders:
        items = conn.execute("SELECT * FROM order_items WHERE order_id = ?", (order['id'],)).fetchall()
        orders_detail.append({"order": order, "items": items})
    conn.close()
    return orders_detail

@app.route("/orders")
def orders():
    if 'user_id' not in session:
        flash("Please log in to view your orders.", "warning")
        return redirect(url_for("login"))
    status = request.args.get('status')
    user_id = session.get('user_id')
    orders_list = get_orders_by_status(user_id, status)
    return render_template("orders.html", orders=orders_list, status=status)

# ----------------------------
# ADMIN ROUTES
# ----------------------------
def get_seller_orders(status_filter=None):
    if session.get("role") != "seller":
        return []

    seller_id = session.get("user_id")
    conn = get_db_connection()

    # Get all orders that have items belonging to this seller OR items with seller_id = 0/NULL (default products)
    # This ensures orders from landing page products are visible to sellers
    query = """
        SELECT DISTINCT o.*
        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        WHERE oi.seller_id = ? OR oi.seller_id = 0 OR oi.seller_id IS NULL
    """
    params = [seller_id]

    if status_filter:
        query += " AND o.status = ?"
        params.append(status_filter)

    query += " ORDER BY o.created_at DESC"

    orders = conn.execute(query, params).fetchall()
    orders_detail = []

    for order in orders:
        # Fetch items of this order for this seller OR items with seller_id = 0/NULL (default products)
        items = conn.execute("""
            SELECT oi.*
            FROM order_items oi
            WHERE oi.order_id = ? AND (oi.seller_id = ? OR oi.seller_id = 0 OR oi.seller_id IS NULL)
        """, (order['id'], seller_id)).fetchall()

        # Get user info for the order
        user = conn.execute("SELECT fullname, email, contact FROM users WHERE id = ?", (order['user_id'],)).fetchone()

        orders_detail.append({
            "order": dict(order),
            "items": [dict(i) for i in items],
            "user": dict(user) if user else {"fullname": "Unknown", "email": "", "contact": ""}
        })

    conn.close()
    return orders_detail


# ----------------------------
# SELLER DASHBOARD – SHOW ORDERS
# ----------------------------
# ----------------------------
# SELLER DASHBOARD – SHOW ORDERS
# ----------------------------
@app.route("/seller/dashboard")
def seller_dashboard():
    if "user_id" not in session or session.get("role") != "seller":
        flash("Access denied.", "danger")
        return redirect(url_for("login"))

    seller_id = session["user_id"]
    conn = get_db_connection()

    # Kunin LAHAT ng orders mula sa LAHAT ng users - para makita ng seller ang lahat ng orders
    # Get ALL orders from ALL users so sellers can see all orders
    orders_data = conn.execute("""
        SELECT 
            o.id AS order_id, o.status, o.created_at, o.total,
            o.shipping_fullname, o.shipping_contact, o.shipping_address, o.payment_method,
            u.fullname, u.email, u.contact,
            oi.product_name, oi.quantity, oi.price, oi.seller_id
        FROM orders o
        JOIN users u ON o.user_id = u.id
        JOIN order_items oi ON oi.order_id = o.id
        ORDER BY o.created_at DESC
    """).fetchall()

    # Group per order
    orders = []
    order_map = {}
    for row in orders_data:
        oid = row["order_id"]
        if oid not in order_map:
            order_map[oid] = {
                "order": {
                    "id": oid,
                    "status": row["status"],
                    "created_at": row["created_at"],
                    "total": row["total"],
                    "shipping_fullname": row["shipping_fullname"],
                    "shipping_contact": row["shipping_contact"],
                    "shipping_address": row["shipping_address"],
                    "payment_method": row["payment_method"]
                },
                "user": {
                    "fullname": row["fullname"],
                    "email": row["email"],
                    "contact": row["contact"],
                },
                "items": []
            }
            orders.append(order_map[oid])

        order_map[oid]["items"].append({
            "product_name": row["product_name"],
            "quantity": row["quantity"],
            "price": row["price"],
            "seller_id": row["seller_id"]
        })

    conn.close()
    return render_template("sellerdashboard.html", orders=orders)


@app.route("/seller/orders")
def seller_orders():
    if session.get("role") != "seller":
        flash("Unauthorized!", "danger")
        return redirect(url_for("landingpage"))

    # Use the same helper function that properly filters by seller through products
    orders_detail = get_seller_orders()
    return render_template("sellerdashboard.html", orders=orders_detail)

    # Approve single order via AJAX
@app.route("/seller/orders/approve/<int:order_id>", methods=["POST"])
def approve_order(order_id):
    if session.get("role") != "seller":
        return jsonify({"error": "Unauthorized"}), 403

    try:
        conn = get_db_connection()
        order = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
        if not order:
            conn.close()
            return jsonify({"error": "Order not found"}), 404
        if order["status"] == "approved":
            conn.close()
            return jsonify({"message": "Order already approved"}), 200

        conn.execute("UPDATE orders SET status = 'approved' WHERE id = ?", (order_id,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Order approved successfully"}), 200
    except Exception as e:
        print("Error approving order:", e)
        return jsonify({"error": "Internal server error"}), 500

from flask import request, jsonify, session

@app.route("/seller/orders/update_status/<int:order_id>", methods=["POST"])
def update_order_status(order_id):
    if "user_id" not in session:
        return jsonify({"error": "Not logged in"}), 401

    data = request.get_json()
    new_status = data.get("status")

    conn = get_db_connection()
    conn.execute(
        "UPDATE orders SET status = ? WHERE id = ?",
        (new_status, order_id)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Status updated!"})


@app.route("/seller/products")
def seller_products():
    if session.get("role") != "seller":
        flash("You are not authorized.", "danger")
        return redirect(url_for("landingpage"))

    user_id = session.get("user_id")
    conn = get_db_connection()
    # Join to get seller name if needed
    products = conn.execute("""
        SELECT p.*, u.fullname AS seller_name
        FROM products p
        LEFT JOIN users u ON p.seller_id = u.id
        WHERE p.seller_id = ?
    """, (user_id,)).fetchall()
    conn.close()

    return render_template("seller_products.html", products=products)

# ----------------------------
# FIXED add_product()
# ----------------------------
@app.route("/seller/add_product", methods=["GET", "POST"])
def add_product():
    if session.get("role") != "seller":
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for("landingpage"))

    if request.method == "POST":
        name = request.form["name"]
        price = float(request.form["price"])
        description = request.form.get("description", "")
        seller_id = session.get("user_id")

        # Handle file upload if provided
        photo_filename = None
        if 'photo' in request.files:
            file = request.files['photo']
            if file and file.filename and allowed_file(file.filename):
                photo_filename = secure_filename(f"product_{seller_id}_{file.filename}")
                file_path = os.path.join('static/images', photo_filename)
                os.makedirs('static/images', exist_ok=True)
                file.save(file_path)

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO products (name, price, seller_id, description, image) VALUES (?, ?, ?, ?, ?)",
            (name, price, seller_id, description, photo_filename)
        )
        conn.commit()
        conn.close()

        flash("Product added successfully!", "success")
        return redirect(url_for("seller_products"))

    return render_template("add_product.html")



@app.route("/seller/settings")
def seller_settings():
    if session.get("role") != "seller":
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for("landingpage"))

    # Example: pass seller info to settings page
    conn = get_db_connection()
    seller = conn.execute("SELECT * FROM users WHERE id = ?", (session.get("user_id"),)).fetchone()
    conn.close()

    return render_template("seller_settings.html", seller=seller)


@app.route("/api/seller/approved_orders")
def api_admin_approved_orders():
    if session.get("role") != "seller":
        return jsonify({"status": "error", "message": "Unauthorized"}), 403

    conn = get_db_connection()
    approved_orders = conn.execute("SELECT * FROM orders WHERE status = 'approved' ORDER BY created_at DESC").fetchall()
    orders_data = []
    for order in approved_orders:
        items = conn.execute("SELECT * FROM order_items WHERE order_id = ?", (order['id'],)).fetchall()
        # ➕ Kunin ang name ng nag-order mula sa users table
        user = conn.execute("SELECT fullname FROM users WHERE id = ?", (order["user_id"],)).fetchone()
        orders_data.append({
            "order": {
                "id": order["id"],
                "total": order["total"],
                "status": order["status"],
                "created_at": order["created_at"],
                "user_name": user["fullname"] if user else "Unknown"
            },
            "items": [
                {
                    "product_name": i["product_name"],
                    "price": i["price"],
                    "quantity": i["quantity"]
                }
                for i in items
            ]
        })
    conn.close()
    return jsonify({"status": "success", "orders": orders_data})

@app.route('/settings')
def settings():
    if not session.get('user_id'):
        return "Please log in to access Settings."
    return render_template('settings.html')  # placeholder page

@app.route('/to_pay')
def to_pay():
    return render_template('to_pay.html')

@app.route("/api/to_pay_items")
def api_to_pay_items():
    # Make sure user is logged in
    if "user_id" not in session:
        return jsonify([])  # return empty list if not logged in

    user_id = session["user_id"]
    conn = get_db_connection()

    # Fetch all order items that belong to this user and status is 'pending'
    items = conn.execute("""
        SELECT oi.id AS item_id, p.name, p.image, oi.price, oi.quantity
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        JOIN orders o ON oi.order_id = o.id
        WHERE o.user_id = ? AND o.status = 'pending'
    """, (user_id,)).fetchall()
    conn.close()

    # Convert SQLite Row objects to dicts
    items_list = [dict(item) for item in items]
    return jsonify(items_list)

@app.route("/seller/to_ship")
def seller_to_ship():
    if session.get("role") != "seller":
        flash("You are not authorized.", "danger")
        return redirect(url_for("landingpage"))

    orders_detail = get_seller_orders(status_filter="approved")  # Only approved orders
    return render_template("to_ship.html", orders=orders_detail)

@app.route('/to_receive')
def to_receive():
    if 'user_id' not in session:
        flash("Please log in to view your orders.", "warning")
        return redirect(url_for("login"))

    user_id = session['user_id']
    conn = get_db_connection()
    
    # Get orders with status 'to_ship' or 'shipped' (items ready to receive)
    orders = conn.execute("""
        SELECT o.id, o.created_at, oi.product_name, oi.quantity, oi.price, oi.product_id
        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        WHERE o.user_id = ? AND o.status IN ('to_ship', 'shipped', 'to_receive')
        ORDER BY o.created_at DESC
    """, (user_id,)).fetchall()
    
    conn.close()
    return render_template('to_receive.html', orders=orders)

@app.route('/confirm_receive/<int:order_id>', methods=['POST'])
def confirm_receive(order_id):
    if 'user_id' not in session:
        return jsonify({"success": False, "error": "Not logged in"}), 401
    
    conn = get_db_connection()
    order = conn.execute("SELECT * FROM orders WHERE id = ? AND user_id = ?", (order_id, session['user_id'])).fetchone()
    
    if not order:
        conn.close()
        return jsonify({"success": False, "error": "Order not found"}), 404
    
    conn.execute("UPDATE orders SET status = 'completed' WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    
    return jsonify({"success": True})

@app.route('/shopeepay')
def shopeepay():
    return render_template('shopeepay.html')

@app.route('/coins')
def coins():
    return render_template('coins.html')

@app.route('/spaylater')
def spaylater():
    return render_template('spaylater.html')

@app.route('/vouchers')
def vouchers():
    return render_template('vouchers.html')

@app.route('/add_funds')
def add_funds():
    # Example logic – replace with your own
    return render_template('add_funds.html')

@app.route('/pay_with_shopeepay')
def pay_with_shopeepay():
    # Example placeholder page
    return render_template('pay_with_shopeepay.html')


# My Account route
@app.route('/myaccount')
def account():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('account.html')

@app.route("/rate")
def to_rate():
    return render_template("rate.html")


# ==== APPROVE USER ====
@app.route('/approve_user/<int:user_id>')
def approve_user(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE users SET is_approved = 1 WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

# ==== ADMIN DASHBOARD ROUTE ====
@app.route('/admin_dashboard')
def admin_dashboard():
    # Only admin can access
    if 'user_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()
    cur = conn.cursor()

    # ------------------------------
    # Count totals
    # ------------------------------
    cur.execute("SELECT COUNT(*) AS total FROM users")
    total_users = cur.fetchone()['total']

    cur.execute("SELECT COUNT(*) AS total FROM users WHERE is_approved = 1")
    approved_users = cur.fetchone()['total']

    cur.execute("SELECT COUNT(*) AS total FROM users WHERE is_approved = 0")
    pending_users = cur.fetchone()['total']

    cur.execute("SELECT COUNT(*) AS total FROM products")
    total_products = cur.fetchone()['total']

    cur.execute("SELECT COUNT(*) AS total FROM orders")
    total_orders = cur.fetchone()['total']

    # ------------------------------
    # User list
    # ------------------------------
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    # ------------------------------
    # Product list with seller name
    # ------------------------------
    cur.execute("""
        SELECT p.id, u.fullname AS seller_name, p.name, p.price, p.status
        FROM products p
        LEFT JOIN users u ON p.seller_id = u.id
    """)
    products = cur.fetchall()

    # ------------------------------
    # Orders list
    # ------------------------------
    cur.execute("SELECT id, user_id, total, status, created_at, payment_method FROM orders")
    orders = cur.fetchall()

    conn.close()

    # ------------------------------
    # Render template
    # ------------------------------
    return render_template(
        'admin_dashboard.html',
        total_users=total_users,
        approved_users=approved_users,
        pending_users=pending_users,
        total_products=total_products,
        total_orders=total_orders,
        users=users,
        products=products,
        orders=orders
    )


    # ------------------
    # PRODUCTS TABLE
    # ------------------
    # Check if seller_id column exists


def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    # ------------------
    # USERS TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS users (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           fullname TEXT NOT NULL,
           email TEXT NOT NULL UNIQUE,
           address TEXT,
           contact TEXT,
           password TEXT NOT NULL,
           role TEXT DEFAULT 'user',
           is_approved INTEGER DEFAULT 0,
           avatar TEXT
       )
    ''')
    
    # Add avatar column if it doesn't exist (for existing databases)
    try:
        cur.execute("ALTER TABLE users ADD COLUMN avatar TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists

    # ------------------
    # PRODUCTS TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS products (
           id INTEGER PRIMARY KEY,
           seller_id INTEGER REFERENCES users(id), -- INTEGER now
           name TEXT NOT NULL,
           price REAL NOT NULL,
           status TEXT DEFAULT 'available'
       )
    ''')
    
    # Add description and image columns if they don't exist (for existing databases)
    try:
        cur.execute("ALTER TABLE products ADD COLUMN description TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists
    try:
        cur.execute("ALTER TABLE products ADD COLUMN image TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists

    # ------------------
    # Populate PRODUCTS list
    # ------------------
    for p in PRODUCTS:
        cur.execute('''
           INSERT OR IGNORE INTO products (id, seller_id, name, price)
           VALUES (?, ?, ?, ?)
        ''', (p['id'], 0, p['name'], p['price']))  # 0 = default/system products

    # ------------------
    # CART TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS cart (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           user_id INTEGER,
           product_id INTEGER,
           product_name TEXT,
           price REAL,
           quantity INTEGER,
           FOREIGN KEY (user_id) REFERENCES users(id)
       )
    ''')

    # ------------------
    # ORDERS TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS orders (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           user_id INTEGER,
           total REAL,
           status TEXT,
           created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
           payment_method TEXT,
           shipping_fullname TEXT,
           shipping_contact TEXT,
           shipping_address TEXT,
           FOREIGN KEY (user_id) REFERENCES users(id)
       )
    ''')
    
    # Add shipping columns if they don't exist (for existing databases)
    try:
        cur.execute("ALTER TABLE orders ADD COLUMN shipping_fullname TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists
    try:
        cur.execute("ALTER TABLE orders ADD COLUMN shipping_contact TEXT")
    except sqlite3.OperationalError:
        pass
    try:
        cur.execute("ALTER TABLE orders ADD COLUMN shipping_address TEXT")
    except sqlite3.OperationalError:
        pass

    # ------------------
    # ORDER_ITEMS TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS order_items (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           order_id INTEGER,
           product_id INTEGER,
           product_name TEXT,
           price REAL,
           quantity INTEGER,
           seller_id INTEGER,
           FOREIGN KEY (order_id) REFERENCES orders(id)
       )
    ''')

    # Ensure legacy databases also have seller_id column
    try:
        cur.execute("ALTER TABLE order_items ADD COLUMN seller_id INTEGER")
    except sqlite3.OperationalError:
        pass

    # ------------------
    # REVIEWS TABLE
    # ------------------
    cur.execute('''
       CREATE TABLE IF NOT EXISTS reviews (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           seller_id INTEGER REFERENCES users(id),
           user_id INTEGER REFERENCES users(id),
           product_id INTEGER REFERENCES products(id),
           rating INTEGER,
           comment TEXT,
           created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
       )
    ''')

    # ------------------
    # NOTIFICATIONS TABLE
    # ------------------
    cur.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seller_id INTEGER REFERENCES users(id),
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully.")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

