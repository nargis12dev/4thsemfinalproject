import pyodbc
def test_sql_connection():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost\\SQLEXPRESS;"
            "DATABASE=CrimeRecordDB;"
            "Trusted_Connection=yes;" )
        cursor = conn.cursor()
        cursor.execute("SELECT TOP 5 * FROM FIRs")  # Fetch first 5 rows
        rows = cursor.fetchall()
        for row in rows:
            print(row)
        conn.close()
        print("SQL Server connection successful!")
    except pyodbc.Error as e:
        print("Error connecting to SQL Server:", e)
test_sql_connection()
