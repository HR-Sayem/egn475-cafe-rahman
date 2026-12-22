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

On December 21, 2026, the final Week 8 code was tested in the PythonAnywhere Bash console using `pytest -v`.

**Result: 11 passed in 6.28s.** All 11 collected tests passed with no failures.

## Git release tag

The annotated Git tag `v1.0` was pushed successfully to the GitHub repository. The Bash console confirmed the remote reference `refs/tags/v1.0`.

## Evidence committed to GitHub

Screenshots of the deployed application and deployment configuration have now been uploaded and committed to the repository's `screenshots/` directory.

The committed evidence includes:

- Desktop home page.
- Mobile home page.
- Menu page.
- Customer order page.
- Order confirmation.
- Order history.
- Kitchen board.
- Kitchen order status showing Ready.
- Add menu item page.
- PythonAnywhere Web configuration page.

These files are available in the [screenshots directory](https://github.com/HR-Sayem/egn475-cafe-rahman/tree/main/screenshots).

## Remaining checks

1. Obtain and record genuine feedback from a person outside the class, if required by the assignment.

Do not claim outside-class feedback until it has actually been received.
