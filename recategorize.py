from database import get_all_emails, init_database
from categorizer import categorize_email
import sqlite3

def recategorize_all_emails():
    """Re-categorize all existing emails"""
    
    print("🔄 Starting re-categorization...\n")
    
    # Get all emails
    emails = get_all_emails()
    
    if not emails:
        print("❌ No emails found in database!")
        return
    
    print(f"Found {len(emails)} emails\n")
    
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    
    updated_count = 0
    
    for i, email in enumerate(emails, 1):
        # Categorize
        new_category = categorize_email(
            email['subject'],
            email['body'],
            email['sender']
        )
        
        # Update in database
        cursor.execute(
            "UPDATE emails SET category = ? WHERE id = ?",
            (new_category, email['id'])
        )
        
        updated_count += 1
        
        if i % 10 == 0:
            print(f"Processed {i}/{len(emails)} emails...")
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ Re-categorized {updated_count} emails!")
    
    # Show new counts
    conn = sqlite3.connect('emails.db')
    cursor = conn.cursor()
    cursor.execute("SELECT category, COUNT(*) FROM emails GROUP BY category")
    results = cursor.fetchall()
    
    print("\n📊 New Category Distribution:")
    for row in results:
        print(f"  {row[0]}: {row[1]}")
    
    conn.close()

if __name__ == "__main__":
    recategorize_all_emails()