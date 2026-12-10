import sqlite3
conn = sqlite3.connect("universityy.db")

conn.commit()
cur = conn.cursor()
cur.execute("""CREATE TABLE if not exists student(
    id INTEGER PRIMARY KEY,
    name TEXT,
    course TEXT,
    mark integer
)""")
conn.commit()
cur.execute("""INSERT INTO student(name , course , mark)
VALUES(?,?,?)""",
("Ali","CST1510","79"))

cur.execute("""INSERT INTO student(name,course,mark)
VALUES(?,?,?)""",("bader","CST1510","87"))


# student = [("Sara","CST1510",67),("David" ,"CST1440",56)] 
# cur.executemany("""
# INSERT INTO student(name ,course , mark))
# VALUES(?,?,?)""",student)


cur.execute("SELECT * FROM student")
records = cur.fetchall()
for record in records:
    print(record)