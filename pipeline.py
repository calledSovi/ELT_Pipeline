import psycopg2

# Config

conn = psycopg2.connect(
    host="localhost",
    database="testdb",
    user="postgres",
    password="password",
    port="5432"
)

cur = conn.cursor()
data=[
    ("Nicole", 24, "example@gmail.com"),
    ("Jeff", 19, "something@gmail.com"),
    ("Douglas", 37, "douglas@gmail.com")
]

# Create table

cur.execute("""
    CREATE TABLE IF NOT EXISTS test_table(
        id SERIAL PRIMARY KEY,
        name VARCHAR(100)
    );
""")

# Add columns

cur.execute("""ALTER TABLE test_table
            ADD COLUMN IF NOT EXISTS age SMALLINT,
            ADD COLUMN IF NOT EXISTS email VARCHAR(100);
            """)

# Insert data

cur.executemany("INSERT INTO test_table (name, age, email) VALUES (%s, %s, %s)", data)

# Commit

cur.execute("SELECT * FROM test_table;")
rows = cur.fetchall()
print(rows)

conn.commit()
cur.close()
conn.close()

print("Success!")