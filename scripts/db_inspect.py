import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent.parent / "database" / "database.db"
print("Path:", db)
print("Exists:", db.exists(), "Size:", db.stat().st_size if db.exists() else 0)

conn = sqlite3.connect(db)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [r[0] for r in cur.fetchall()]
print("\nTables:")
for name in tables:
    cur.execute(f"SELECT COUNT(*) FROM [{name}]")
    print(f"  {name}: {cur.fetchone()[0]} rows")

print("\nUsers:")
for row in cur.execute("SELECT id, full_name, email, role FROM users"):
    print(" ", row)

conn.close()
