# Café Calle Ocho — Week 8 Deployment Log

**Deployment platform:** PythonAnywhere  
**Live application:** https://sayem24.pythonanywhere.com/  
**Repository:** https://github.com/HR-Sayem/egn475-cafe-rahman  
**Deployment date:** December 21, 2026

## Deployment configuration

- PythonAnywhere web app created using Python 3.12.
- Source code directory: `/home/Sayem24/egn475-cafe-rahman`
- Working directory: `/home/Sayem24/egn475-cafe-rahman`
- Virtual environment: `/home/Sayem24/egn475-cafe-rahman/.venv`
- WSGI file imports the Flask app as `application`.
- A server-side `SECRET_KEY` was configured in the WSGI file. The value is intentionally not recorded here.

## Deployment issue and resolution

**Issue:** The first request to `/menu` returned an Internal Server Error. The PythonAnywhere error log showed:

```
sqlite3.OperationalError: no such table: menu_items
```

**Cause:** The SQLite database had not yet been initialized on the PythonAnywhere server.

**Resolution:** In the PythonAnywhere Bash console, the project virtual environment was activated and the database initialization command was run:

```bash
cd ~/egn475-cafe-rahman
source .venv/bin/activate
flask --app app init-db
```

The console confirmed that the database was initialized with sample menu items, demo users, and sample orders. The live menu then loaded successfully.

> Warning: the `init-db` command recreates the database schema and sample data. Do not run it against a database containing data that needs to be preserved.

## Live checks performed

The following checks were performed in the deployed browser application:

- Home page opened successfully.
- Menu page displayed the seeded menu items and categories.
- Menu item detail page opened successfully.
- Customer order form accepted a test pickup order.
- Order history displayed the submitted test order.
- Staff kitchen board displayed orders and status controls.
- A test order was moved through Preparing, Ready, and Picked Up.
- Staff menu administration page opened.
- A test menu item (Test Espresso) was added successfully.
- The test item was edited successfully; its category changed from Drinks to Food while the price remained $2.50.
- The test item was deleted successfully after the confirmation dialog.

## Automated tests

The PythonAnywhere Bash console screenshot shows:

```
11 passed in 6.11s
```

This is the test result captured during the deployment setup session.

## Evidence still to add

The browser screenshots were captured during the live checks, but should be added to the repository's `screenshots/` directory before final submission. Recommended evidence:

1. Live home page and menu.
2. Customer order form and successful order history.
3. Kitchen board and order status progression.
4. Add, edit, and delete menu item results.
5. PythonAnywhere Web tab showing source directory, Python version, and virtualenv.
6. Live site opened on a phone.
7. Feedback from a person outside the class, if required by the assignment.

Do not claim phone testing or outside-classmate feedback until those activities have actually been completed.
