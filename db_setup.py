import sqlite3

def init_db():
    conn = sqlite3.connect('job_data.db')
    cursor = conn.cursor()
    
    # Core Master Table for processing postings
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS corporate_jobs (
            id TEXT PRIMARY KEY,
            company TEXT,
            title TEXT,
            location TEXT,
            date_logged TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Associated skills table for analytics
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS market_skills (
            job_id TEXT,
            skill_name TEXT,
            FOREIGN KEY (job_id) REFERENCES corporate_jobs (id),
            PRIMARY KEY (job_id, skill_name)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Relational SQLite schema initialized successfully.")

if __name__ == '__main__':
    init_db()