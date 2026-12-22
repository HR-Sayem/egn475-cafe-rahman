# Café Calle Ocho

A Flask and SQLite pickup-order prototype for a small Cuban café in Little Havana, Miami. Customers can browse the menu and place pickup orders; staff can manage menu items and update order progress.

## Live application

**PythonAnywhere URL:** https://sayem24.pythonanywhere.com/

The deployed application was opened and its customer, kitchen, and menu-administration workflows were tested on December 21, 2026. See [DEPLOYMENT_LOG.md](DEPLOYMENT_LOG.md) for the deployment configuration, database initialization fix, and live checks.

## Project option and target users

**Option A: Café Calle Ocho**

- **Customer:** Carlos Martinez, a local resident who wants to check the menu and place a pickup order before arriving.
- **Kitchen staff:** Maria Rodriguez, who needs to review incoming orders and keep preparation statuses accurate.

## Features

- Customer registration, login, and logout.
- Menu with categories, prices, and item availability.
- Customer pickup ordering with quantity validation.
- Customer order history.
- Staff-only kitchen board with Received, Preparing, Ready, and Picked Up statuses.
- Staff-only menu administration: add, edit, and remove items.
- SQLite persistence and password hashing.

## Deployment screenshots

The following live-application screenshots are committed in the repository's `screenshots/` directory:

| Screenshot | What it documents |
|---|---|
| [home-page.png](screenshots/home-page.png) | Deployed Café Calle Ocho home page |
| [menu-page.png](screenshots/menu-page.png) | Menu and categories |
| [order-page.png](screenshots/order-page.png) | Customer pickup-order form |
| [orders-page.png](screenshots/orders-page.png) | Order history |
| [kitchen-page.png](screenshots/kitchen-page.png) | Staff kitchen board |
| [add-menu-item.png](screenshots/add-menu-item.png) | Staff menu-item administration |

Additional earlier project screenshots are stored in the existing `screenshots/ss/` and `screenshots/screenshots/` folders. The deployment screenshots above are separate from those earlier development screenshots.

Still to add if required by the assignment: a screenshot of the PythonAnywhere Web tab showing the source directory and virtualenv, a phone screenshot of the live site, and documented feedback from someone outside the class. Do not treat these as completed until captured or collected.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/HR-Sayem/egn475-cafe-rahman.git
   cd egn475-cafe-rahman
   ```

2. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   python -m venv .venv
   .venv\\Scripts\\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set a development secret key (use a different random value for a live deployment):

   **Windows PowerShell**
   ```powershell
   $env:SECRET_KEY = "local-development-only-key"
   ```

   **macOS/Linux**
   ```bash
   export SECRET_KEY="local-development-only-key"
   ```

5. Initialize the database with the sample menu, demo accounts, and sample orders:

   ```bash
   flask --app app init-db
   ```

   **Warning:** `init-db` recreates the schema and sample data. It deletes existing data in the configured database. Use it only when you want a fresh prototype database.

6. Run the development server:

   ```bash
   flask --app app run --debug
   ```

7. Open `http://127.0.0.1:5000`.

## Demo accounts

These are prototype-only test accounts created by `flask --app app init-db`. They are not real user credentials and must not be reused elsewhere.

| Role | Username | Test password |
|---|---|---|
| Customer | john | Customer12345 |
| Staff | staff | Staff12345 |

Change these passwords or use new test-only credentials before deploying publicly. Do not use personal passwords.

## Deployment on PythonAnywhere

1. Clone this public repository in a PythonAnywhere Bash console.
2. Create a Python 3.12 virtual environment and install `requirements.txt`.
3. In the Web tab, select Manual Configuration and set the source directory to the repository directory.
4. Set the virtualenv path to the PythonAnywhere virtual environment.
5. In the WSGI file, add the repository to `sys.path`, set `SECRET_KEY` to a long random value stored only on the server, and import `app` as `application`.
6. Map `/static/` to the repository's `static/` directory.
7. Run `flask --app app init-db` in the Bash console, then reload the web app.

Keep the real secret key in the server's WSGI file or environment. Never commit it to GitHub.

## Copilot use

Copilot was used during earlier project work for review and development suggestions. For this deployment assignment, record each actual Copilot prompt, its response, whether the suggestion was kept/changed/rejected, and the reason in the Week 8 PDF. Do not list suggested prompts as completed Copilot interactions.

## Deployment log

**Status:** Deployed and live checks completed on December 21, 2026.

The initial `/menu` request failed because the server database had not been initialized. The issue was resolved by running `flask --app app init-db` in the PythonAnywhere virtual environment. The full issue and resolution are documented in [DEPLOYMENT_LOG.md](DEPLOYMENT_LOG.md).

## Known limitations and next steps

- The prototype does not process online payments.
- Orders are pickup-only; delivery and scheduled pickup are not included.
- Demo accounts and sample data are for testing, not production use.
- Before public use, replace demo credentials, set a strong server-only secret, and add production security protections.
- Test the complete customer and staff workflows from a phone and ask someone outside the class to try the main task.
