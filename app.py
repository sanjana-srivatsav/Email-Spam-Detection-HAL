from flask import Flask, render_template, request, redirect, session
import sqlite3
import pickle

DB_PATH = r"C:\Users\Admin\OneDrive\Desktop\Email Spam Detection Project\users.db"
app = Flask(__name__)
app.secret_key = "spamproject"

# Load trained model
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


def init_db():
    global DB_PATH
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT, role TEXT)")

    cur.execute(
        "CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, message TEXT, result TEXT)")

    conn.commit()
    conn.close()

# Login page


@app.route("/")
def login():
    return render_template("login.html")


# Login check
@app.route("/login", methods=["POST"])
def login_check():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE username=? AND password=?",
                (username, password))
    user = cur.fetchone()

    conn.close()

    if user:
        session["user"] = username
        session["role"] = user[3]

        if user[3] == "admin":
            return redirect("/admin")
        else:
            return redirect("/home")
    else:
        return "Invalid login"

# Register page


@app.route("/register")
def register():
    return render_template("register.html")


# Register user
@app.route("/register_user", methods=["POST"])
def register_user():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("INSERT INTO users(username,password,role) VALUES(?,?,?)",
                (username, password, "user"))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/home")
def home():
    if "user" in session:
        return render_template("index.html")
    return redirect("/")


@app.route("/predict", methods=["POST"])
def predict():

    message = request.form["message"]

    data = vectorizer.transform([message])
    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Spam"
    else:
        result = "Not Spam"

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("INSERT INTO history(username,message,result) VALUES(?,?,?)",
                (session["user"], message, result))

    conn.commit()
    conn.close()

    return render_template("index.html", prediction=result)


@app.route("/admin")
def admin():

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT username, role FROM users")
    users = cur.fetchall()

    cur.execute("SELECT COUNT(*) FROM history WHERE result='Spam'")
    spam_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM history WHERE result='Not Spam'")
    ham_count = cur.fetchone()[0]

    conn.close()

    return render_template("admin.html",
                           users=users,
                           spam=spam_count,
                           ham=ham_count)


@app.route("/delete_user/<username>")
def delete_user(username):

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM users WHERE username=?", (username,))

    conn.commit()
    conn.close()

    return redirect("/admin")

# Logout


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    init_db()  # Ensure tables exist before starting the app
    app.run(debug=True)
