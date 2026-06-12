import sqlite3

def check_db():
    conn = sqlite3.connect('urls.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM urls")
    rows = cursor.fetchall()
    print("Database contents:")
    for row in rows:
        print(row)
    conn.close()

if __name__ == "__main__":
    check_db()
