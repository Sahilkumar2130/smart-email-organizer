import sqlite3

def init_database():
    """Create database"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS emails (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            subject TEXT,
            body TEXT,
            date TEXT,
            category TEXT DEFAULT 'Others',
            is_read BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database ready!")

def save_multiple_emails(emails_list):
    """Save emails to database"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    
    for email_data in emails_list:
        cursor.execute('''
            INSERT INTO emails (sender, subject, body, date, category)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            email_data['sender'],
            email_data['subject'],
            email_data['body'],
            email_data['date'],
            email_data.get('category', 'Others')
        ))
    
    conn.commit()
    conn.close()
    print(f"✅ Saved {len(emails_list)} emails")

def get_all_emails():
    """Get all emails"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM emails ORDER BY id DESC')
    rows = cursor.fetchall()
    conn.close()
    
    emails = []
    for row in rows:
        emails.append({
            'id': row[0],
            'sender': row[1],
            'subject': row[2],
            'body': row[3],
            'date': row[4],
            'category': row[5],
            'is_read': row[6],
            'created_at': row[7]
        })
    return emails

def get_emails_by_category(category):
    """Filter emails by category"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM emails WHERE category = ? ORDER BY id DESC', (category,))
    rows = cursor.fetchall()
    conn.close()
    
    emails = []
    for row in rows:
        emails.append({
            'id': row[0],
            'sender': row[1],
            'subject': row[2],
            'body': row[3],
            'date': row[4],
            'category': row[5],
            'is_read': row[6],
            'created_at': row[7]
        })
    return emails

def get_category_counts():
    """Count emails per category"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('SELECT category, COUNT(*) FROM emails GROUP BY category')
    results = cursor.fetchall()
    conn.close()
    
    counts = {}
    for row in results:
        counts[row[0]] = row[1]
    return counts

def delete_email(email_id):
    """Delete email"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM emails WHERE id = ?', (email_id,))
    conn.commit()
    conn.close()

def mark_as_read(email_id):
    """Mark as read"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE emails SET is_read = 1 WHERE id = ?', (email_id,))
    conn.commit()
    conn.close()

def search_emails(search_term):
    """Search emails"""
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM emails 
        WHERE sender LIKE ? OR subject LIKE ?
        ORDER BY id DESC
    ''', (f'%{search_term}%', f'%{search_term}%'))
    rows = cursor.fetchall()
    conn.close()
    
    emails = []
    for row in rows:
        emails.append({
            'id': row[0],
            'sender': row[1],
            'subject': row[2],
            'body': row[3],
            'date': row[4],
            'category': row[5],
            'is_read': row[6],
            'created_at': row[7]
        })
    return emails

if __name__ == "__main__":
    init_database()