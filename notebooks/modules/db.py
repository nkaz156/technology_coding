import sqlite3

class examplesDb:
    """Class which contains functions and methods for interacting with the `examples` SQLite database"""
    def __init__(self, path="examples.db"):
        self.path = path

def get_examples_conn(self):
    """Set up a connection to the `examples` database"""
    conn = sqlite3.connect(self.path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    self.conn = conn

def init_examples_db(self):
    """Initialize the `examples` database"""
    self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS Abstracts (
            ID INTEGER PRIMARY KEY,
            Idx INTEGER,
            Abstract TEXT,
            Reviewed INTEGER DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS Responses (
            ID INTEGER PRIMARY KEY,
            Abstract_ID INTEGER REFERENCES Abstracts(ID),
            Iteration INTEGER,
            Category TEXT,
            Label TEXT,
            Confidence REAL,
            Chain_Of_Thought TEXT,
            Time REAL
        );
    """)
    self.conn.commit()

    def get_unreviewed_abstracts(conn):
        return conn.execute(
            "SELECT * FROM Abstracts WHERE Reviewed = 0"
        ).fetchall()

    def mark_reviewed(conn, abstract_id):
        conn.execute(
            "UPDATE Abstracts SET Reviewed = 1 WHERE ID = ?",
            (abstract_id,)
        )
        conn.commit()
    def insert_abstract(conn, idx, abstract):
        cur = conn.execute(
            "INSERT INTO Abstracts (Idx, Abstract) VALUES (?, ?)",
            (idx, abstract)
        )
        conn.commit()
        return cur.lastrowid





def get_coded_conn(path="coded_abstracts.db"):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_coded_db(conn):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS Coded_Abstracts (
            ID INTEGER PRIMARY KEY,
            Abstract_ID INTEGER,
            Iteration INTEGER,
            Category TEXT,
            Label TEXT,
            Confidence REAL,
            Chain_Of_Thought TEXT,
            Time REAL
        );
    """)
    conn.commit()



def insert_response(conn, abstract_id, iteration, category, response):
    conn.execute(
        """INSERT INTO Responses
           (Abstract_ID, Iteration, Category, Label, Confidence, Chain_Of_Thought, Time)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (abstract_id, iteration, category, response.label,
         response.confidence, response.chain_of_thought, response.time)
    )
    conn.commit()

def insert_coded_abstract(conn, abstract_id, iteration, category, response):
    conn.execute(
        """INSERT INTO Coded_Abstracts
           (Abstract_ID, Iteration, Category, Label, Confidence, Chain_Of_Thought, Time)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (abstract_id, iteration, category, response.label,
         response.confidence, response.chain_of_thought, response.time)
    )
    conn.commit()

def is_already_coded(conn, abstract_id):
    row = conn.execute(
        "SELECT COUNT(*) FROM Coded_Abstracts WHERE Abstract_ID = ?",
        (abstract_id,)
    ).fetchone()
    return row[0] > 0

