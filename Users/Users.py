from flask import Flask, request, redirect, session, render_template
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "replace-this-with-a-long-random-string"

# default user: the password is stored as a hash, not as plain text
users = {"admin": generate_password_hash("1234")}

@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    if username in users and check_password_hash(users[username], password):
        session["user"] = username      # remembers that this person is logged in
        return redirect("/home")
    return "Wrong username or password", 401

@app.route("/home")
def home():
    if "user" not in session:           # not logged in: send back to the login page
        return redirect("/")
    return "Welcome, " + session["user"]