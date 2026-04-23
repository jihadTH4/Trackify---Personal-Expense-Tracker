# Trackify

#### Video Demo: https://youtu.be/G96hKjw-pJ4?si=KHGDSovQpp3g5qGa

#### Description:

Trackify is a personal expense tracking web application built with Python and Flask.
It allows users to register, log in, and manage their financial transactions by adding
income and expenses, viewing their balance, and browsing their transaction history.

## Files

### app.py

The main Flask application file. Contains all the routes and logic for the app:

- `/register` — handles user registration with password hashing
- `/login` — handles authentication using session
- `/logout` — clears the session
- `/` — displays the dashboard with total income, expenses, and balance
- `/add` — allows the user to add a new transaction
- `/history` — displays all transactions ordered by newest first

### schema.sql

Contains the SQL schema for the SQLite database with two tables:

- `users` — stores usernames and hashed passwords
- `expenses` — stores all transactions linked to each user

### templates/layout.html

The base HTML template that all pages extend. Contains the navbar and flash messages.

### templates/index.html

The dashboard page showing the user's balance, total income, and total expenses.

### templates/login.html

The login form page.

### templates/register.html

The registration form page.

### templates/add.html

The form for adding a new income or expense transaction.

### templates/history.html

Displays all transactions in a styled table with color-coded badges.

### static/style.css

Custom CSS styles including the navbar shadow and the balance circle on the dashboard.

## Design Choices

- **SQLite** was chosen for simplicity since this is a single-user local application.
- **Flask-Session** is used to handle server-side sessions securely.
- **Werkzeug** is used for password hashing to ensure passwords are never stored in plain text.
- The dashboard was designed with a balance circle instead of a plain table to make
  the data more readable and visually appealing.
- Bootstrap was used for styling to keep the UI clean and responsive without writing
  excessive custom CSS.

## How to Run

```bash
flask run
```
