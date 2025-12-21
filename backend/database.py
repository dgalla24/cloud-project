import sqlite3

def init_db():
    with sqlite3.connect('metrics_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
                        CREATE TABLE IF NOT EXISTS metrics (
                        id INTEGER PRIMARY KEY,
                        timestamp FLOAT NOT NULL,
                        cpu FLOAT NOT NULL,
                        memory FLOAT NOT NULL
                        );
                        ''')
        conn.commit()
        
def insert_metric(timestamp, cpu, memory):
    with sqlite3.connect('metrics_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
                    INSERT INTO metrics (timestamp, cpu, memory) VALUES (?, ?, ?)
                    ''', (timestamp, cpu, memory))
        conn.commit()

def get_all_metrics():
    with sqlite3.connect('metrics_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
                        SELECT timestamp, cpu, memory FROM metrics
                    ''')
        all_rows = cursor.fetchall()
        return all_rows