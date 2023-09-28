import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime
from functools import wraps


# Configure application
app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///ivolunteers.db")


def apology(message, code=400):
    """Render message as an apology to user."""
    def escape(s):
        """
        Escape special characters.

        https://github.com/jacebrowning/memegen#special-characters
        """
        for old, new in [("-", "--"), (" ", "-"), ("_", "__"), ("?", "~q"),
                         ("%", "~p"), ("#", "~h"), ("/", "~s"), ("\"", "''")]:
            s = s.replace(old, new)
        return s
    return render_template("apology.html", top=code, bottom=escape(message)), code

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

def login_required(f):
    """
    Decorate routes to require login.

    http://flask.pocoo.org/docs/0.12/patterns/viewdecorators/
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(rows[0]["password"], request.form.get("password")):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to correct homepage
        temp = db.execute("SELECT type FROM users WHERE username = ?", request.form.get("username"))
        account_type = temp[0]["type"]
        if account_type == "Student":
            return redirect("/student")
        else:
            return redirect("/beneficiary")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        existing_usernames = [user["username"] for user in (db.execute("SELECT username FROM users"))]
        if not username or username in existing_usernames:
            return apology("Invalid username")

        password = request.form.get("password")
        if not password:
            return apology("Invalid password")

        hashedpassword = generate_password_hash(password)

        account = request.form.get("accounttype")
        if not account:
            return apology("Invalid Account Type")

        current_datetime = datetime.now()

        db.execute("INSERT INTO users (username, password, type, date_joined) VALUES (?, ?, ?, ?)", username, hashedpassword, account, current_datetime)
        return render_template("login.html")

    if request.method == "GET":
        return render_template("register.html")


@app.route("/student", methods=["GET", "POST"])
def student():
    if request.method == "GET":
        status0 = "Active"
        active_listings = db.execute("SELECT * FROM listings WHERE status = ?", status0)
        return render_template("student.html", active_listings=active_listings)

    else:
        seek = request.form.get("search")
        answer = db.execute("SELECT * FROM listings WHERE description LIKE ?", f"%{seek}%")
        return render_template("student.html", active_listings=answer)


@app.route("/beneficiary", methods=["GET", "POST"])
def beneficiary():
    status0 = "Active"
    status1 = "Inactive"
    active_listings = db.execute("SELECT * FROM listings WHERE lister = ? AND status = ?", session["user_id"], status0)
    historic_listings = db.execute("SELECT * FROM listings WHERE lister = ? AND status = ?", session["user_id"], status1)
    if request.method == "GET":
        return render_template("beneficiary.html", active_listings=active_listings, historic_listings=historic_listings)
    else:
        if request.form.get("duration"):
            current_datetime = datetime.now()
            status = "Active"
            duration = (int)(request.form.get("duration"))
            commitment = (int)(request.form.get("commitment"))
            db.execute("INSERT INTO listings (duration, commitment, location, description, date_of_listing, status, lister) VALUES (?, ?, ?, ?, ?, ?, ?)", duration, commitment, request.form.get("location"), request.form.get("description"), current_datetime, status, session["user_id"])
            return redirect("/beneficiary")
        if request.form.get("Remove"):
            status1 = request.form.get("Remove")
            Inactive = "Inactive"
            db.execute("UPDATE listings SET status = ? WHERE listing_id = ?", Inactive, status1)
            return redirect("/beneficiary")
        if request.form.get("List"):
            Active = "Active"
            status2 = request.form.get("List")
            datenow = datetime.now()
            db.execute("UPDATE listings SET status = ?, date_of_listing = ? WHERE listing_id = ?", Active, datenow, status2)
            return redirect("/beneficiary")

