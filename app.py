# Trackify - Personal Expense Tracker
# This project was developed with the assistance of Claude (Anthropic) as a helper tool.
# All logic, structure, and implementation decisions were made by ME! (the student).
# Jihad Thabit (Joe_37)!

from flask import Flask, render_template, request, redirect, session, url_for, flash
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3
from datetime import datetime

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
app.secret_key = "your_secret_key_here"
Session(app)

def get_db():
    db = sqlite3.connect("finance.db")
    db.row_factory = sqlite3.Row
    return db


# ─── AUTH ────────────────────────────────────────────────────────────────────

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        db = get_db()
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            flash("Must provide username")
            return render_template("register.html")

        if not password:
            flash("Must provide password")
            return render_template("register.html")

        if not confirmation:
            flash("Must confirm your password")
            return render_template("register.html")

        if password != confirmation:
            flash("Confirmation is wrong")
            return render_template("register.html")

        existing_user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if existing_user:
            flash("Username already taken")
            return render_template("register.html")

        pw_hash = generate_password_hash(password)
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", (username, pw_hash))
        db.commit()

        return redirect("/login")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        db = get_db()
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            flash("Must provide username")
            return render_template("login.html")

        if not password:
            flash("Must provide password")
            return render_template("login.html")

        existing_user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if not existing_user:
            flash("Username not found")
            return render_template("login.html")

        if not check_password_hash(existing_user["hash"], password):
            flash("Wrong password")
            return render_template("login.html")

        session["user_id"] = existing_user["id"]

        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ─── MAIN PAGES ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    db = get_db()

    total_income = db.execute("SELECT SUM(amount) FROM expenses WHERE type = 'income' AND user_id = ?", (session["user_id"],)).fetchone()[0] or 0

    total_expenses = db.execute("SELECT SUM(amount) FROM expenses WHERE type = 'expense' AND user_id = ?", (session["user_id"],)).fetchone()[0] or 0

    balance = total_income - total_expenses

    user = db.execute("SELECT username FROM users WHERE id = ?", (session["user_id"],)).fetchone()

    return render_template("index.html", total_income=total_income, total_expenses=total_expenses, balance=balance, username=user["username"])


@app.route("/add", methods=["GET", "POST"])
def add():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    if request.method == "POST":
        type_ = request.form.get("type")
        category = request.form.get("category")
        amount = request.form.get("amount")
        note = request.form.get("note")
        date = datetime.now().strftime("%Y-%m-%d")

        try:
            amount = float(amount) # type: ignore
        except ValueError:
            flash("Amount must be a number")
            return render_template("add.html")

        if amount <= 0:
            flash("Amount must be a positive number")
            return render_template("add.html")

        db = get_db()
        db.execute("INSERT INTO expenses (user_id, type, category, amount, note, date) VALUES (?, ?, ?, ?, ?, ?)", (session["user_id"], type_, category, amount, note, date))
        db.commit()

        return redirect("/history")

    return render_template("add.html")


@app.route("/history")
def history():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    db = get_db()

    transactions = db.execute("SELECT * FROM expenses WHERE user_id = ? ORDER BY date DESC", (session["user_id"],)).fetchall()

    return render_template("history.html", transactions=transactions)


# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)