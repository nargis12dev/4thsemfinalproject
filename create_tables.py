import sqlite3

conn = sqlite3.connect("crime.db")
cursor = conn.cursor()

# Create CrimeTypes Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS CrimeTypes (
    CrimeTypeID INTEGER PRIMARY KEY AUTOINCREMENT,
    CrimeName TEXT NOT NULL
)
""")

# Create Officers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Officers (
    OfficerID INTEGER PRIMARY KEY AUTOINCREMENT,
    OfficerName TEXT NOT NULL
)
""")

# Create FIR Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS FIR (
    FIRID INTEGER PRIMARY KEY AUTOINCREMENT,
    CrimeTypeID INTEGER,
    Area TEXT,
    FIRDate TEXT,
    OfficerID INTEGER,
    FOREIGN KEY (CrimeTypeID) REFERENCES CrimeTypes(CrimeTypeID),
    FOREIGN KEY (OfficerID) REFERENCES Officers(OfficerID)
)
""")

conn.commit()
conn.close()

print("Tables created successfully!")
