# PythonAnywhere deployment notes — Café Calle Ocho

These instructions are customized for this repository. Replace `YOUR_PYTHONANYWHERE_USERNAME` with the username you choose on PythonAnywhere. Do not commit your actual WSGI file or secret key.

## 1. Clone the repository

Open a Bash console on PythonAnywhere:

```bash
git clone https://github.com/HR-Sayem/egn475-cafe-rahman.git
cd egn475-cafe-rahman
```

## 2. Create and populate the virtual environment

```bash
mkvirtualenv --python=/usr/bin/python3.12 egn475-venv
workon egn475-venv
cd ~/egn475-cafe-rahman
pip install -r requirements.txt
```

Run the tests if the development requirements are installed:

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

## 3. Configure the Web app

On the Web tab:
- Add a new web app.
- Choose Manual Configuration and Python 3.12.
- Set Source code to `/home/YOUR_PYTHONANYWHERE_USERNAME/egn475-cafe-rahman`.
- Set Virtualenv to `/home/YOUR_PYTHONANYWHERE_USERNAME/.virtualenvs/egn475-venv`.

## 4. WSGI configuration file

Generate a strong random key in the Bash console:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Open the WSGI configuration file linked on the Web tab. Replace its sample contents with the following, substituting your actual username and the generated key. Keep this file on PythonAnywhere only; never commit the real key to GitHub.

```python
import os
import sys

project_path = "/home/YOUR_PYTHONANYWHERE_USERNAME/egn475-cafe-rahman"

if project_path not in sys.path:
    sys.path.insert(0, project_path)

os.environ["SECRET_KEY"] = "PASTE_YOUR_RANDOM_KEY_HERE"

from app import app as application
```

## 5. Static files mapping

On the Web tab, add:
- URL: `/static/`
- Directory: `/home/YOUR_PYTHONANYWHERE_USERNAME/egn475-cafe-rahman/static`

## 6. Initialize the server database

Back in the Bash console:

```bash
workon egn475-venv
cd ~/egn475-cafe-rahman
flask --app app init-db
```

Important: `init-db` drops and recreates the tables, then inserts the sample menu, demo users, and sample orders. Run it only when you intend to create a fresh deployment database. Do not run it against a database containing user data you need to keep.

Demo test accounts created by this command:
- Customer: `john` / `Customer12345`
- Staff: `staff` / `Staff12345`

These are public prototype-only passwords. Use no personal or reused passwords.

## 7. Reload and test

Click the green Reload button on the Web tab. Test:
1. Register a new customer and log in.
2. Place an order and confirm it appears in Order History.
3. Log in as staff and open the Kitchen Board.
4. Move a sample order through valid status transitions.
5. Add, edit, and remove a menu item.
6. Repeat the customer flow on a phone.
7. Ask someone outside the class to try the main task and record what confused them.

If an error appears, open the error log on the Web tab, inspect the newest lines, fix the issue, reload, and record the exact error and fix in the deployment log.

## 8. Submission evidence still to capture

Capture real screenshots of:
- Web tab showing Source code and Virtualenv paths.
- Customer menu and completed customer ordering flow.
- Staff kitchen board and menu admin.
- Live application opened on a phone.
- Any deployment errors and fixes, or write "No errors" only after completing the checks.

Do not use local screenshots or mockup previews as evidence of a live PythonAnywhere deployment.
