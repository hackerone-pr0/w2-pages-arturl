import sqlite3

def q1(conn, user):
    return conn.execute("SELECT * FROM t1 WHERE name = ?", (user,))

def q2(conn, user):
    return conn.execute("SELECT * FROM t2 WHERE name = ?", (user,))

def q3(conn, user):
    return conn.execute("SELECT * FROM t3 WHERE name = ?", (user,))

