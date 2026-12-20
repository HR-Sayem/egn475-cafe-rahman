import os
import functools
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from sqlite3 import IntegrityError

import db
from db import get_db

from flask import (
    Flask,
    abort,
    redirect,
    render_template,
    request,
    url_for,
    flash,
    session,
    g
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# --------------------------------------------------
# APPLICATION SETUP
# --------------------------------------------------

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")
app.config["DATABASE"] = os.path.join(app.instance_path, "cafe.sqlite")

os.makedirs(app.instance_path, exist_ok=True)

db.init_app(app)


# --------------------------------------------------
# LOAD LOGGED-IN USER
# --------------------------------------------------

@app.before_request
def load_logged_in_user():
    user_id = session.get("user_id")

    if user_id is None:
        g.user = None
    else:
        g.user = get_db().execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()


# --------------------------------------------------
# LOGIN REQUIRED DECORATOR
# --------------------------------------------------

def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for("login"))

        return view(**kwargs)

    return wrapped_view


# --------------------------------------------------
# STAFF REQUIRED DECORATOR
# --------------------------------------------------

def staff_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):

        if g.user is None:
            return redirect(url_for("login"))

        if g.user["role"] != "staff":
            abort(403)

        return view(**kwargs)

    return wrapped_view


# --------------------------------------------------
# USER REGISTRATION
# --------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        error = None

        if not username:
            error = "Username is required."

        elif len(username) > 50:
            error = "Username cannot exceed 50 characters."

        elif len(password) < 8:
            error = "Password must be at least 8 characters."

        if error is None:

            try:
                connection = get_db()

                connection.execute(
                    """
                    INSERT INTO users (username, password_hash, role)
                    VALUES (?, ?, 'customer')
                    """,
                    (
                        username,
                        generate_password_hash(password)
                    )
                )

                connection.commit()

            except IntegrityError:
                error = "That username is taken."

            else:
                flash("Registration successful! Please log in.")
                return redirect(url_for("login"))

        flash(error)

    return render_template("register.html")


# --------------------------------------------------
# USER LOGIN
# --------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = get_db().execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if user is None or not check_password_hash(
            user["password_hash"],
            password
        ):

            flash("Incorrect username or password.")

        else:

            session.clear()
            session["user_id"] = user["id"]

            flash("You are now logged in!")

            return redirect(url_for("index"))

    return render_template("login.html")


# --------------------------------------------------
# USER LOGOUT
# --------------------------------------------------

@app.post("/logout")
@login_required
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect(url_for("index"))


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.get("/")
def index():
    return render_template("index.html")


# --------------------------------------------------
# MENU PAGE
# --------------------------------------------------

@app.get("/menu")
def menu():

    items = get_db().execute(
        """
        SELECT *
        FROM menu_items
        WHERE available = 1
        ORDER BY name
        """
    ).fetchall()

    return render_template(
        "menu.html",
        items=items
    )


# --------------------------------------------------
# MENU ITEM DETAILS
# --------------------------------------------------

@app.get("/menu/<int:item_id>")
def item_detail(item_id):
    item = get_db().execute(
        """
        SELECT *
        FROM menu_items
        WHERE id = ? AND available = 1
        """,
        (item_id,)
    ).fetchone()

    if item is None:
        abort(404)

    return render_template(
        "item.html",
        item=item
    )


# --------------------------------------------------
# VALIDATE MENU ITEM
# --------------------------------------------------

def validate_menu_item(form):

    errors = []

    name = form.get("name", "").strip()
    category = form.get("category", "").strip()
    price = form.get("price", "").strip()

    if not name:
        errors.append("Name is required.")

    elif len(name) > 60:
        errors.append("Name cannot exceed 60 characters.")

    if category not in ["Drinks", "Food", "Bakery"]:
        errors.append("Select a valid category.")

    try:
        price_value = Decimal(price)

        if not price_value.is_finite():
            errors.append("Enter a valid price.")

        elif price_value <= 0 or price_value > 50:
            errors.append(
                "Price must be greater than $0 and at most $50."
            )

    except (InvalidOperation, ValueError):
        errors.append("Enter a valid price.")

    return errors


# --------------------------------------------------
# ADD MENU ITEM - STAFF ONLY
# --------------------------------------------------

@app.route("/admin/menu/new", methods=["GET", "POST"])
@login_required
@staff_required
def new_menu_item():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        price = request.form.get("price", "").strip()
        available = request.form.get("available") == "on"

        errors = validate_menu_item(request.form)

        if errors:

            return render_template(
                "menu_item_new.html",
                error=" ".join(errors),
                name=name,
                category=category,
                price=price,
                available=available
            ), 400

        price_cents = int(
            (Decimal(price) * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

        connection = get_db()

        connection.execute(
            """
            INSERT INTO menu_items
            (name, category, price_cents, available)
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                category,
                price_cents,
                int(available)
            )
        )

        connection.commit()

        flash("Menu item added successfully!")

        return redirect(url_for("menu"))

    return render_template(
        "menu_item_new.html",
        name="",
        category="",
        price="",
        available=True
    )


# --------------------------------------------------
# EDIT MENU ITEM - STAFF ONLY
# --------------------------------------------------

@app.route(
    "/admin/menu/<int:item_id>/edit",
    methods=["GET", "POST"]
)
@login_required
@staff_required
def edit_menu_item(item_id):

    connection = get_db()

    item = connection.execute(
        "SELECT * FROM menu_items WHERE id = ?",
        (item_id,)
    ).fetchone()

    if item is None:
        abort(404)

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        price = request.form.get("price", "").strip()
        available = request.form.get("available") == "on"

        errors = validate_menu_item(request.form)

        if errors:

            return render_template(
                "menu_item_edit.html",
                item=item,
                error=" ".join(errors),
                name=name,
                category=category,
                price=price,
                available=available
            ), 400

        price_cents = int(
            (Decimal(price) * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

        connection.execute(
            """
            UPDATE menu_items
            SET name = ?,
                category = ?,
                price_cents = ?,
                available = ?
            WHERE id = ?
            """,
            (
                name,
                category,
                price_cents,
                int(available),
                item_id
            )
        )

        connection.commit()

        flash("Menu item updated successfully!")

        return redirect(url_for("menu"))

    return render_template(
        "menu_item_edit.html",
        item=item
    )


# --------------------------------------------------
# DELETE MENU ITEM - STAFF ONLY
# --------------------------------------------------

@app.post("/admin/menu/<int:item_id>/delete")
@login_required
@staff_required
def delete_menu_item(item_id):

    connection = get_db()

    item = connection.execute(
        "SELECT * FROM menu_items WHERE id = ?",
        (item_id,)
    ).fetchone()

    if item is None:
        abort(404)

    used_in_order = connection.execute(
        """
        SELECT 1
        FROM order_items
        WHERE menu_item_id = ?
        LIMIT 1
        """,
        (item_id,)
    ).fetchone()

    if used_in_order:

        connection.execute(
            """
            UPDATE menu_items
            SET available = 0
            WHERE id = ?
            """,
            (item_id,)
        )

        flash(
            "This item has existing orders, "
            "so it was marked unavailable."
        )

    else:

        connection.execute(
            "DELETE FROM menu_items WHERE id = ?",
            (item_id,)
        )

        flash("Menu item deleted successfully!")

    connection.commit()

    return redirect(url_for("menu"))


# --------------------------------------------------
# PLACE AN ORDER - LOGGED-IN CUSTOMERS
# --------------------------------------------------
@app.route("/order/new", methods=["GET", "POST"])
@login_required
def place_order():
    connection = get_db()

    items = connection.execute(
        """
        SELECT *
        FROM menu_items
        WHERE available = 1
        ORDER BY name
        """
    ).fetchall()

    if request.method == "POST":
        customer_name = request.form.get("customer_name", "").strip()
        item_value = request.form.get("item", "").strip()
        quantity_value = request.form.get("quantity", "").strip()

        error = None
        item_id = None
        quantity = None

        if not customer_name:
            error = "Customer name is required."
        elif len(customer_name) > 50:
            error = "Customer name must be 50 characters or fewer."

        try:
            item_id = int(item_value)
        except (TypeError, ValueError):
            error = error or "Select a valid menu item."

        try:
            quantity = int(quantity_value)
            if quantity < 1 or quantity > 10:
                error = error or "Quantity must be between 1 and 10."
        except (TypeError, ValueError):
            error = error or "Enter a valid quantity."

        if error is None:
            selected_item = connection.execute(
                """
                SELECT id
                FROM menu_items
                WHERE id = ? AND available = 1
                """,
                (item_id,)
            ).fetchone()

            if selected_item is None:
                error = "Select an available menu item."

        if error:
            return render_template(
                "order_new.html",
                items=items,
                error=error,
                selected_item=item_id,
                quantity=quantity_value,
                customer_name=customer_name
            ), 400

        order_cursor = connection.execute(
            """
            INSERT INTO orders (user_id, customer_name, status)
            VALUES (?, ?, ?)
            """,
            (g.user["id"], customer_name, "Received")
        )

        connection.execute(
            """
            INSERT INTO order_items (order_id, menu_item_id, quantity)
            VALUES (?, ?, ?)
            """,
            (order_cursor.lastrowid, item_id, quantity)
        )

        connection.commit()
        flash("Your order has been placed successfully!")

        return redirect(url_for("orders"))

    return render_template(
        "order_new.html",
        items=items,
        selected_item=None,
        quantity=1,
        customer_name=""
    )
# --------------------------------------------------
# KITCHEN BOARD - STAFF ONLY
# --------------------------------------------------

@app.get("/kitchen")
@login_required
@staff_required
def kitchen():

    statuses = (
        "All",
        "Received",
        "Preparing",
        "Ready",
        "Picked Up"
    )

    selected_status = request.args.get("status", "All")

    if selected_status not in statuses:
        abort(400)

    orders = get_db().execute(
        """
        SELECT
            o.id,
            o.customer_name,
            o.created_at,
            o.status,
            GROUP_CONCAT(
                mi.name || ' x ' || oi.quantity,
                ', '
            ) AS items
        FROM orders AS o
        LEFT JOIN order_items AS oi
            ON oi.order_id = o.id
        LEFT JOIN menu_items AS mi
            ON mi.id = oi.menu_item_id
        WHERE (? = 'All' OR o.status = ?)
        GROUP BY
            o.id,
            o.customer_name,
            o.created_at,
            o.status
        ORDER BY
            CASE
                WHEN o.status IN ('Received', 'Preparing', 'Ready') THEN 0
                ELSE 1
             END ASC,
             o.created_at ASC,
              o.id ASC
        """,
        (selected_status, selected_status)
    ).fetchall()

    return render_template(
        "kitchen.html",
        orders=orders,
        statuses=statuses,
        selected_status=selected_status
    )


# --------------------------------------------------
# UPDATE ORDER STATUS - STAFF ONLY
# --------------------------------------------------

@app.post("/kitchen/<int:order_id>/status")
@login_required
@staff_required
def update_order_status(order_id):

    allowed_transitions = {
        "Received": "Preparing",
        "Preparing": "Ready",
        "Ready": "Picked Up"
    }

    new_status = request.form.get("status", "")

    if new_status not in allowed_transitions.values():
        abort(400)

    connection = get_db()

    order = connection.execute(
        "SELECT status FROM orders WHERE id = ?",
        (order_id,)
    ).fetchone()

    if order is None:
        abort(404)

    if allowed_transitions.get(order["status"]) != new_status:
        abort(400)

    cursor = connection.execute(
        """
        UPDATE orders
        SET status = ?
        WHERE id = ? AND status = ?
        """,
        (
            new_status,
            order_id,
            order["status"]
        )
    )

    if cursor.rowcount != 1:
        abort(409)

    connection.commit()

    selected_status = request.form.get("filter", "All")

    if selected_status not in (
        "All",
        "Received",
        "Preparing",
        "Ready",
        "Picked Up"
    ):
        selected_status = "All"

    return redirect(
        url_for("kitchen", status=selected_status)
    )


# --------------------------------------------------
# ORDER HISTORY
# --------------------------------------------------

@app.get("/orders")
@login_required
def orders():

    if g.user["role"] == "staff":

        order_rows = get_db().execute(
            """
            SELECT
                o.id,
                o.customer_name,
                o.status,
                GROUP_CONCAT(
                    mi.name || ' x ' || oi.quantity,
                    ', '
                ) AS items,
                SUM(
                    mi.price_cents * oi.quantity
                ) AS total_cents
            FROM orders AS o
            JOIN order_items AS oi
                ON oi.order_id = o.id
            JOIN menu_items AS mi
                ON mi.id = oi.menu_item_id
            GROUP BY
                o.id,
                o.customer_name,
                o.status,
                o.created_at
            ORDER BY o.created_at DESC, o.id DESC
            """
        ).fetchall()

    else:

        order_rows = get_db().execute(
            """
            SELECT
                o.id,
                o.customer_name,
                o.status,
                GROUP_CONCAT(
                    mi.name || ' x ' || oi.quantity,
                    ', '
                ) AS items,
                SUM(
                    mi.price_cents * oi.quantity
                ) AS total_cents
            FROM orders AS o
            JOIN order_items AS oi
                ON oi.order_id = o.id
            JOIN menu_items AS mi
                ON mi.id = oi.menu_item_id
            WHERE o.user_id = ?
            GROUP BY
                o.id,
                o.customer_name,
                o.status,
                o.created_at
            ORDER BY o.created_at DESC, o.id DESC
            """,
            (g.user["id"],)
        ).fetchall()

    return render_template(
        "orders.html",
        orders=order_rows
    )


# --------------------------------------------------
# CUSTOM 404 ERROR PAGE
# --------------------------------------------------

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


# --------------------------------------------------
# CUSTOM 403 ERROR PAGE
# --------------------------------------------------

@app.errorhandler(403)
def access_forbidden(error):
    return render_template("403.html"), 403