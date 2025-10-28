
import sqlite3
import json

def init_db():
    conn = sqlite3.connect('backend/database.db')
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS datasets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            filepath TEXT NOT NULL,
            row_count INTEGER,
            column_names TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dataset_id INTEGER,
            query TEXT,
            result TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (dataset_id) REFERENCES datasets (id)
        )
    """)
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('backend/database.db')
    conn.row_factory = sqlite3.Row
    return conn

def save_dataset(filename, filepath, row_count, column_names):
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO datasets (filename, filepath, row_count, column_names) VALUES (?, ?, ?, ?)',
        (filename, filepath, row_count, json.dumps(column_names))
    )
    conn.commit()
    conn.close()

def get_datasets():
    conn = get_db_connection()
    datasets = conn.execute('SELECT * FROM datasets').fetchall()
    conn.close()
    return [dict(row) for row in datasets]

def save_analysis(dataset_id, query, result):
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO analyses (dataset_id, query, result) VALUES (?, ?, ?)',
        (dataset_id, query, json.dumps(result))
    )
    conn.commit()
    conn.close()

def get_analyses(dataset_id):
    conn = get_db_connection()
    analyses = conn.execute('SELECT * FROM analyses WHERE dataset_id = ?', (dataset_id,)).fetchall()
    conn.close()
    return [dict(row) for row in analyses]
