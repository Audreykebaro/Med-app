from flask import Flask, render_template, request, redirect, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "your_secret_key"

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="med_app"
)
cursor = db.cursor(dictionary=True)

@app.route("/")
def index():
    meds = []
    if "user_id" in session:
        cursor.execute("SELECT * FROM medications WHERE user_id=%s", (session["user_id"],))
        meds = cursor.fetchall()
    return render_template("index.html", meds=meds)

@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    password = request.form["password"]
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    db.commit()
    return redirect("/")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()
    if user:
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect("/")
    return "Login failed!"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/add_medication", methods=["POST"])
def add_medication():
    name = request.form["name"]
    dosage = request.form["dosage"]
    time = request.form["time"]
    cursor.execute("INSERT INTO medications (user_id, name, dosage, time, status) VALUES (%s, %s, %s, %s, %s)",
                   (session["user_id"], name, dosage, time, "Pending"))
    db.commit()
    return redirect("/")

@app.route("/update_status/<int:med_id>", methods=["POST"])
def update_status(med_id):
    status = request.json.get("status")
    cursor.execute("UPDATE medications SET status=%s WHERE id=%s AND user_id=%s",
                   (status, med_id, session["user_id"]))
    db.commit()
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)
