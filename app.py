from flask import Flask, render_template, request, redirect
import pyodbc
from pymongo import MongoClient
from datetime import datetime
app = Flask(__name__)
# ---------------- SQL Server connection ----------------
def get_sql_connection():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost\\SQLEXPRESS;"
            "DATABASE=CrimeRecordDB;"
            "Trusted_Connection=yes;"
        )
        return conn
    except pyodbc.Error as e:
        print("Error connecting to SQL Server:", e)
        return None
# ---------------- MongoDB connection ----------------
client = MongoClient("mongodb://localhost:27017/")
mongo_db = client["CrimeRecordDB"]
investigations = mongo_db["investigations"]
# ---------------- Dashboard ----------------
@app.route("/")
def dashboard():
    conn = get_sql_connection()
    total_firs = 0
    firs_list = []
    if conn:
        cursor = conn.cursor()
        # SQL se saara data le rahe hain
        cursor.execute("SELECT f.FIRID, ct.CrimeName, f.Area, f.FIRDate, o.OfficerName FROM FIRs f JOIN CrimeTypes ct ON f.CrimeTypeID = ct.CrimeTypeID JOIN Officers o ON f.OfficerID = o.OfficerID")
        columns = [column[0] for column in cursor.description]
        firs_list = [dict(zip(columns, row)) for row in cursor.fetchall()]
        total_firs = len(firs_list)
        conn.close()
    # MongoDB se active cases count kar rahe hain
    active_cases = investigations.count_documents({"status": "Under Investigation"})
    return render_template(
        "dashboard.html",
        total_firs=total_firs,
        active_cases=active_cases,
        firs=firs_list
    )
# ---------------- Add FIR ----------------
@app.route("/add-fir", methods=["GET", "POST"])
def add_fir():
    if request.method == "POST":
        crime_type = request.form.get("crimeType")
        area = request.form.get("area")
        date = request.form.get("date")
        officer = request.form.get("officer")
        conn = get_sql_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO FIRs (CrimeTypeID, Area, FIRDate, OfficerID) VALUES (?, ?, ?, ?)", (crime_type, area, date, officer))
            conn.commit()
            conn.close()
        return redirect("/")
    return render_template("add_fir.html")
# ---------------- Add Investigation ----------------
@app.route("/add-investigation", methods=["GET", "POST"])
def add_investigation():
    if request.method == "POST":
        fir_id = request.form.get("fir_id")
        notes = request.form.get("notes")
        status = request.form.get("status")
        investigations.insert_one({
            "fir_id": int(fir_id),
            "notes": notes,
            "status": status,
            "lastUpdated": datetime.utcnow()
        })
        return redirect("/")
    return render_template("add_investigation.html")
if __name__ == "__main__":
    app.run(debug=True)