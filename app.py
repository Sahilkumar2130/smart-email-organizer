import streamlit as st
import pandas as pd
import plotly.express as px
from database import *
from fetch_and_store import fetch_and_categorize_emails

init_database()

st.set_page_config(page_title="Email Organizer", page_icon="📧", layout="wide")

st.title("📧 Smart Email Organizer")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    
    if st.button("🔄 Fetch Emails", type="primary", use_container_width=True):
        with st.spinner("Fetching..."):
            try:
                fetch_and_categorize_emails(50)
                st.success("✅ Done!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ {str(e)}")
    
    st.markdown("---")
    st.subheader("🏷️ Filter")
    category = st.radio("Category", ["All", "Work", "Personal", "Promotions", "Social", "Others"])
    
    st.markdown("---")
    st.subheader("🔍 Search")
    search = st.text_input("Search", placeholder="Type keyword...")

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📧 Emails", "📈 Analytics"])

# Dashboard
with tab1:
    st.header("Dashboard")
    counts = get_category_counts()
    
    if not counts:
        st.info("👋 No emails! Click 'Fetch Emails'")
    else:
        col1, col2, col3, col4, col5 = st.columns(5)
        total = sum(counts.values())
        
        col1.metric("📬 Total", total)
        col2.metric("💼 Work", counts.get('Work', 0))
        col3.metric("👤 Personal", counts.get('Personal', 0))
        col4.metric("🛍️ Promotions", counts.get('Promotions', 0))
        col5.metric("📱 Social", counts.get('Social', 0))
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Distribution")
            fig = px.pie(values=list(counts.values()), names=list(counts.keys()), hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Breakdown")
            df = pd.DataFrame({'Category': list(counts.keys()), 'Count': list(counts.values())})
            fig = px.bar(df, x='Category', y='Count', color='Category')
            st.plotly_chart(fig, use_container_width=True)

# Emails
with tab2:
    st.header("Emails")
    
    if search:
        emails = search_emails(search)
        st.info(f"🔍 Results for: '{search}'")
    elif category == "All":
        emails = get_all_emails()
    else:
        emails = get_emails_by_category(category)
    
    if not emails:
        st.warning("No emails!")
    else:
        st.write(f"**{len(emails)} emails**")
        
        for e in emails:
            with st.expander(f"📧 {e['subject'][:60]}..."):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.write(f"**From:** {e['sender']}")
                    st.write(f"**Subject:** {e['subject']}")
                    st.write(f"**Category:** `{e['category']}`")
                    st.text_area("Preview", e['body'][:300], height=100, key=f"b{e['id']}", label_visibility="collapsed")
                
                with col2:
                    if not e['is_read']:
                        if st.button("✅ Read", key=f"r{e['id']}"):
                            mark_as_read(e['id'])
                            st.rerun()
                    
                    if st.button("🗑️ Delete", key=f"d{e['id']}"):
                        delete_email(e['id'])
                        st.rerun()

# Analytics
with tab3:
    st.header("Analytics")
    emails = get_all_emails()
    
    if not emails:
        st.info("No data yet!")
    else:
        df = pd.DataFrame(emails)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Top Senders")
            top = df['sender'].value_counts().head(10)
            fig = px.bar(x=top.values, y=top.index, orientation='h')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Stats")
            for cat, count in df['category'].value_counts().items():
                pct = (count / len(df)) * 100
                st.metric(cat, f"{count} emails", f"{pct:.1f}%")

st.markdown("---")
st.markdown("<p style='text-align: center;'>Made with Python & Streamlit</p>", unsafe_allow_html=True)