from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import sqlite3
from datetime import datetime

app = Flask(__name__)

# --------------------------
# MongoDB Connection
# --------------------------
client = MongoClient("mongodb://localhost:27017/")
mongo_db = client["crime_db"]
investigations = mongo_db["investigations"]

# --------------------------
# SQLite Connection
# --------------------------
def get_db_connection():
    conn = sqlite3.connect("crime.db")
    conn.row_factory = sqlite3.Row
    return conn

# --------------------------
# Dashboard Route
# --------------------------
@app.route("/")
def dashboard():
    conn = get_db_connection()

    firs = conn.execute("""
        SELECT f.FIRID, c.CrimeName, f.Area, f.FIRDate, o.OfficerName
        FROM FIR f
        LEFT JOIN CrimeTypes c ON f.CrimeTypeID = c.CrimeTypeID
        LEFT JOIN Officers o ON f.OfficerID = o.OfficerID
        ORDER BY f.FIRID DESC
    """).fetchall()

    total_firs = conn.execute("SELECT COUNT(*) FROM FIR").fetchone()[0]
    active_cases = investigations.count_documents({"status": "Under Investigation"})
    conn.close()

    return render_template("dashboard.html",
                           firs=firs,
                           total_firs=total_firs,
                           active_cases=active_cases)

# --------------------------
# Add FIR (SQL) - FIXED KEYS
# --------------------------
@app.route("/add-fir", methods=["GET", "POST"])
def add_fir():
    if request.method == "POST":
        # Updated keys to match add_fir.html name attributes
        crime_type = request.form["crime_type_id"] # Matches name="crime_type_id"
        area = request.form["area"]                # Matches name="area"
        date = request.form["date"]                # Matches name="date"
        officer = request.form["officer_id"]      # Matches name="officer_id"

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO FIR (CrimeTypeID, Area, FIRDate, OfficerID)
            VALUES (?, ?, ?, ?)
        """, (crime_type, area, date, officer))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_fir.html")

# --------------------------
# Add Investigation (MongoDB)
# --------------------------
@app.route("/add-investigation", methods=["GET", "POST"])
def add_investigation():
    if request.method == "POST":
        fir_id = request.form["fir_id"]
        status = request.form["status"]
        notes = request.form["notes"]

        investigations.insert_one({
            "fir_id": fir_id,
            "status": status,
            "notes": notes,
            "lastUpdated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        return redirect("/view-investigations")

    return render_template("add_investigation.html")

# --------------------------
# View Investigations
# --------------------------
@app.route("/view-investigations")
def view_investigations():
    cases = list(investigations.find())
    return render_template("view-investigation.html", cases=cases)

# --------------------------
# About Page
# --------------------------
@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)