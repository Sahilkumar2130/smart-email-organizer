from email_fetcher import connect_to_gmail, fetch_emails
from categorizer import categorize_email_list
from database import init_database, save_multiple_emails, get_category_counts

def fetch_and_categorize_emails(num_emails=50):
    """Main function"""
    print("🔄 Starting...\n")
    
    init_database()
    
    print("📧 Connecting to Gmail...")
    mail = connect_to_gmail()
    
    if not mail:
        print("❌ Failed to connect")
        return
    
    print(f"📥 Fetching {num_emails} emails...")
    emails = fetch_emails(mail, num_emails)
    print(f"✅ Fetched {len(emails)} emails\n")
    
    print("🏷️  Categorizing...")
    categorized = categorize_email_list(emails)
    
    categories = {}
    for email in categorized:
        cat = email['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    print("\n📊 Categories:")
    for cat, count in categories.items():
        print(f"  {cat}: {count}")
    
    print("\n💾 Saving...")
    save_multiple_emails(categorized)
    
    print("\n✅ Done!")
    print("\n📈 Database:")
    db_counts = get_category_counts()
    for cat, count in db_counts.items():
        print(f"  {cat}: {count}")
    
    mail.logout()

if __name__ == "__main__":
    fetch_and_categorize_emails(20)