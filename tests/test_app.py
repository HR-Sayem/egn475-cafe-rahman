import sqlite3


# HAPPY-PATH TEST 1: Home page loads successfully.
def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200


# HAPPY-PATH TEST 2: Customer can place an order and save their name.
def test_customer_can_place_order(client, login, app):
    login()

    response = client.post(
        "/order/new",
        data={
            "customer_name": "Sayem",
            "item": "1",
            "quantity": "2"
        }
    )

    assert response.status_code == 302
    assert "/orders" in response.location

    connection = sqlite3.connect(app.config["DATABASE"])
    order = connection.execute(
        "SELECT customer_name FROM orders WHERE customer_name = ?",
        ("Sayem",)
    ).fetchone()
    connection.close()

    assert order is not None
    assert order[0] == "Sayem"


# HAPPY-PATH TEST 3: Staff can access the kitchen board.
def test_staff_can_access_kitchen(client, login):
    login("staff", "Staff12345")

    response = client.get("/kitchen")

    assert response.status_code == 200


# EDGE CASE (mine): An order cannot have zero quantity.
def test_zero_quantity_is_rejected(client, login):
    login()

    response = client.post(
        "/order/new",
        data={
            "item": "1",
            "quantity": "0"
        }
    )

    assert response.status_code == 400


# EDGE CASE (mine): An unavailable menu item cannot be ordered.
def test_unavailable_item_is_rejected(client, login, app):
    login()

    connection = sqlite3.connect(app.config["DATABASE"])
    connection.execute(
        "UPDATE menu_items SET available = 0 WHERE id = 1"
    )
    connection.commit()
    connection.close()

    response = client.post(
        "/order/new",
        data={
            "item": "1",
            "quantity": "1"
        }
    )

    assert response.status_code == 400


# EDGE CASE (mine): Customers cannot access the staff kitchen.
def test_customer_cannot_access_kitchen(client, login):
    login()

    response = client.get("/kitchen")

    assert response.status_code == 403


# EDGE CASE (mine): Invalid order status transitions are rejected.
def test_invalid_status_transition_is_rejected(client, login):
    login("staff", "Staff12345")

    response = client.post(
        "/kitchen/101/status",
        data={"status": "Picked Up"}
    )

    assert response.status_code == 400


# EDGE CASE (mine): Logged-out users cannot place orders.
def test_logged_out_user_cannot_place_order(client):
    response = client.post(
        "/order/new",
        data={
            "item": "1",
            "quantity": "1"
        }
    )

    assert response.status_code == 302
    assert "/login" in response.location
    # REGRESSION TEST: Customer names longer than 50 characters are rejected.
def test_customer_name_over_50_characters_is_rejected(client, login):
    login()

    response = client.post(
        "/order/new",
        data={
            "customer_name": "A" * 500,
            "item": "1",
            "quantity": "1"
        }
    )

    assert response.status_code == 400


# REGRESSION TEST: Customer names containing only spaces are rejected.
def test_whitespace_only_customer_name_is_rejected(client, login):
    login()

    response = client.post(
        "/order/new",
        data={
            "customer_name": "          ",
            "item": "1",
            "quantity": "1"
        }
    )

    assert response.status_code == 400
   # REGRESSION TEST: Unavailable menu items cannot be opened directly.
def test_unavailable_menu_item_cannot_be_opened(client, app):
    import sqlite3

    connection = sqlite3.connect(app.config["DATABASE"])

    connection.execute(
        "UPDATE menu_items SET available = 0 WHERE id = 6"
    )

    connection.commit()
    connection.close()

    response = client.get("/menu/6")

    assert response.status_code == 404