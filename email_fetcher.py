import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()

def connect_to_gmail():
    """Connect to Gmail using IMAP"""
    try:
        EMAIL = os.getenv('EMAIL_ADDRESS')
        PASSWORD = os.getenv('EMAIL_PASSWORD')
        
        if not EMAIL or not PASSWORD:
            print("❌ Error: Check your .env file!")
            return None
        
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        mail.login(EMAIL, PASSWORD)
        
        print("✅ Connected to Gmail!")
        return mail
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def fetch_emails(mail, num_emails=10):
    """Fetch latest emails"""
    mail.select('inbox')
    status, messages = mail.search(None, 'ALL')
    email_ids = messages[0].split()
    latest_ids = email_ids[-num_emails:]
    
    emails = []
    
    for email_id in latest_ids:
        try:
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    subject, encoding = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding if encoding else "utf-8")
                    
                    sender = msg.get("From")
                    date = msg.get("Date")
                    
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                try:
                                    body = part.get_payload(decode=True).decode()
                                    break
                                except:
                                    body = "Could not decode"
                    else:
                        try:
                            body = msg.get_payload(decode=True).decode()
                        except:
                            body = "Could not decode"
                    
                    emails.append({
                        'sender': sender or "Unknown",
                        'subject': subject or "No Subject",
                        'date': date or "Unknown",
                        'body': body[:500]
                    })
        except Exception as e:
            continue
    
    return emails

if __name__ == "__main__":
    print("Testing Gmail connection...\n")
    mail = connect_to_gmail()
    
    if mail:
        print("Fetching 5 emails...\n")
        emails = fetch_emails(mail, 5)
        
        for i, e in enumerate(emails, 1):
            print(f"📧 Email {i}:")
            print(f"From: {e['sender']}")
            print(f"Subject: {e['subject']}")
            print("-" * 50)
        
        mail.logout()