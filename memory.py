import sqlite3

def init_memory():
    conn = sqlite3.connect("tejas_memory.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        info TEXT
    )""")
    conn.commit()
    conn.close()

def remember(topic, info):
    conn = sqlite3.connect("tejas_memory.db")
    c = conn.cursor()
    c.execute("INSERT INTO memory (topic, info) VALUES (?, ?)", (topic, info))
    conn.commit()
    conn.close()

def recall(topic):
    conn = sqlite3.connect("tejas_memory.db")
    c = conn.cursor()
    c.execute("SELECT info FROM memory WHERE topic LIKE ?", ('%' + topic + '%',))
    rows = c.fetchall()
    conn.close()
    return [r[0] for r in rows]
