
def categorize_email(subject, body, sender):
    """Categorize email - FIXED VERSION"""
    
    # Handle None values
    if subject is None:
        subject = ""
    if body is None:
        body = ""
    if sender is None:
        sender = ""
    
    # Convert to string and lowercase
    subject = str(subject).lower()
    body = str(body).lower()
    sender = str(sender).lower()
    
    # Combine text for analysis
    text = subject + " " + body
    
    print(f"\n=== Analyzing Email ===")
    print(f"Sender: {sender[:50]}")
    print(f"Subject: {subject[:50]}")
    print(f"Text preview: {text[:100]}")
    
    # Define keywords
    work_keywords = ['meeting', 'deadline', 'project', 'report', 'presentation',
                     'schedule', 'client', 'team', 'conference', 'review',
                     'urgent', 'apply', 'proposal', 'budget', 'invoice', 'internshala'
                     'colleague', 'office', 'task', 'assignment', 'internships', 'development']
    
    promotion_keywords = ['sale', 'discount', 'offer', 'deal', 'buy', 'shop',
                          'limited time', 'free shipping', 'clearance', 'promo',
                          'save', 'off', 'coupon', 'exclusive', 'special offer',
                          'order now', 'price', 'shipping', 'cart', 'checkout']
    
    social_keywords = ['facebook', 'instagram', 'twitter', 'linkedin', 'snapchat',
                       'liked', 'comment', 'follower', 'tagged', 'mentioned',
                       'friend request', 'notification', 'post', 'shared',
                       'activity', 'connection', 'security', 'message', 'photo', 'lightroom']
    
    # Known domains
    social_domains = ['facebook.com', 'instagram.com', 'twitter.com',
                      'linkedin.com', 'snapchat.com', 'tiktok.com',
                      'x.com', 'meta.com']
    
    shopping_domains = ['amazon', 'flipkart', 'myntra', 'ajio', 'ebay',
                        'shopify', 'aliexpress', 'meesho', 'nykaa',
                        'swiggy', 'zomato', 'blinkit']
    
    personal_domains = ['gmail.com', 'yahoo.com', 'outlook.com', 
                        'hotmail.com', 'icloud.com', 'protonmail.com']
    
    # Count keyword matches
    work_count = sum(1 for keyword in work_keywords if keyword in text)
    promo_count = sum(1 for keyword in promotion_keywords if keyword in text)
    social_count = sum(1 for keyword in social_keywords if keyword in text)
    
    # Check sender domain
    is_social = any(domain in sender for domain in social_domains)
    is_shopping = any(domain in sender for domain in shopping_domains)
    is_personal = any(domain in sender for domain in personal_domains)
    
    print(f"Work keywords found: {work_count}")
    print(f"Promo keywords found: {promo_count}")
    print(f"Social keywords found: {social_count}")
    print(f"Is social domain: {is_social}")
    print(f"Is shopping domain: {is_shopping}")
    print(f"Is personal domain: {is_personal}")
    
    # Apply categorization rules with priority
    
    # Priority 1: Social media (domain check)
    if is_social or social_count >= 2:
        category = 'Social'
    
    # Priority 2: Promotions/Shopping (domain or keywords)
    elif is_shopping or promo_count >= 2:
        category = 'Promotions'
    
    # Priority 3: Work (keywords)
    elif work_count >= 2:
        category = 'Work'
    
    # Priority 4: Personal (domain check)
    elif is_personal and work_count == 0 and promo_count < 2:
        category = 'Personal'
    
    # Default: Others
    else:
        category = 'Others'
    
    print(f"ASSIGNED CATEGORY: {category}")
    print("=" * 50)
    
    return category


def categorize_email_list(emails):
    """Categorize list of emails"""
    print(f"\n🏷️ Categorizing {len(emails)} emails...\n")
    
    for i, email in enumerate(emails, 1):
        print(f"Email {i}/{len(emails)}")
        category = categorize_email(
            email.get('subject', ''),
            email.get('body', ''),
            email.get('sender', '')
        )
        email['category'] = category
    
    return emails


# TEST
if __name__ == "__main__":
    # Test with sample emails
    test_emails = [
        {
            'subject': 'Team Meeting Tomorrow',
            'body': 'We have an urgent project deadline to discuss',
            'sender': 'boss@company.com'
        },
        {
            'subject': '50% OFF Today Only!',
            'body': 'Limited time offer. Shop now and save big!',
            'sender': 'deals@amazon.com'
        },
        {
            'subject': 'John liked your post',
            'body': 'Your friend John liked your recent photo on Facebook',
            'sender': 'notification@facebook.com'
        },
        {
            'subject': 'Hey! How are you?',
            'body': 'Long time no see. Let\'s catch up soon!',
            'sender': 'friend@gmail.com'
        }
    ]
    
    print("Testing categorization...\n")
    categorized = categorize_email_list(test_emails)
    
    print("\n" + "=" * 60)
    print("SUMMARY:")
    print("=" * 60)
    for email in categorized:
        print(f"{email['category']:12} | {email['subject'][:40]}")