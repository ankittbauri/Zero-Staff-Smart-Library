import streamlit as st
import sqlite3
import pandas as pd
import os

# পেজ কনফিগারেশন
st.set_page_config(page_title="Zero-Staff Smart Library Dashboard", page_icon="🏛️", layout="wide")

st.title("🏛️ Zero-Staff Smart Library — Admin & Analytics Dashboard")
st.markdown("লাইব্রেরির বইয়ের তালিকা, নতুন বই সংযোজন এবং শিক্ষার্থীদের লেনদেনের লাইভ হিসাব।")

# ডেটাবেস কানেকশন ফাংশন
def get_connection():
    return sqlite3.connect("database/library.db")

# ট্যাব তৈরি করা
tab1, tab2, tab3, tab4 = st.tabs([
    "📚 বইয়ের তালিকা (Books Inventory)",
    "➕ নতুন বই যোগ করুন (Add Book)",
    "📋 লেনদেনের ইতিহাস (Transaction History)",
    "👨‍🎓 রেজিস্টার্ড শিক্ষার্থী (Students)"
])

# --- ট্যাব ১: বইয়ের তালিকা ---
with tab1:
    st.subheader("লাইব্রেরিতে থাকা বর্তমান বইসমূহ")
    conn = get_connection()
    df_books = pd.read_sql_query("SELECT * FROM books", conn)
    conn.close()

    # পরিসংখ্যান কার্ড
    col1, col2, col3 = st.columns(3)
    col1.metric("মোট বইয়ের ধরন", len(df_books))
    col2.metric("মোট খালি কপি", int(df_books["available_copies"].sum()) if not df_books.empty else 0)
    col3.metric("ক্যাটাগরি সংখ্যা", df_books["category"].nunique() if not df_books.empty else 0)

    st.dataframe(df_books, width="stretch", hide_index=True)

# --- ট্যাব ২: নতুন বই যোগ করা ---
with tab2:
    st.subheader("ডেটাবেসে নতুন বই যুক্ত করুন")
    with st.form("add_book_form", clear_on_submit=True):
        title = st.text_input("বইয়ের নাম (Book Title)", placeholder="যেমন: Digital Electronics")
        author = st.text_input("লেখকের নাম (Author)", placeholder="যেমন: Morris Mano")
        category = st.selectbox("বিষয় (Category)", [
            "Computer Science", "Programming", "AI & ML", 
            "Electrical Engineering", "Electronics", "Mathematics", "Other"
        ])
        shelf = st.text_input("সেলফ নম্বর (Shelf Location)", placeholder="যেমন: Shelf C-3")
        copies = st.number_input("কপির সংখ্যা (Available Copies)", min_value=1, max_value=100, value=3)

        submitted = st.form_submit_button("✅ বই যুক্ত করুন")
        if submitted:
            if title and author and shelf:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO books (title, author, category, shelf_location, available_copies)
                    VALUES (?, ?, ?, ?, ?)
                ''', (title.strip(), author.strip(), category, shelf.strip(), copies))
                conn.commit()
                conn.close()
                st.success(f"সফলভাবে '{title}' বইটি লাইব্রেরিতে যুক্ত করা হয়েছে!")
            else:
                st.error("অনুগ্রহ করে বইয়ের নাম, লেখক এবং সেলফ নম্বর পূরণ করুন।")

# --- ট্যাব ৩: লেনদেনের ইতিহাস ---
with tab3:
    st.subheader("বই ইস্যু এবং ফেরত নেওয়ার সম্পূর্ণ রেকর্ড")
    conn = get_connection()
    df_tx = pd.read_sql_query("SELECT * FROM transactions ORDER BY timestamp DESC", conn)
    conn.close()

    if df_tx.empty:
        st.info("এখনও কোনো বই ইস্যু বা ফেরত নেওয়া হয়নি।")
    else:
        st.dataframe(df_tx, width="stretch", hide_index=True)

# --- ট্যাব ৪: রেজিস্টার্ড শিক্ষার্থী ---
with tab4:
    st.subheader("সিস্টেমে রেজিস্টার্ড শিক্ষার্থীদের তালিকা")
    if os.path.exists("student_faces"):
        files = [f for f in os.listdir("student_faces") if f.endswith((".jpg", ".png", ".jpeg"))]
        if files:
            cols = st.columns(4)
            for idx, file in enumerate(files):
                name_part = os.path.splitext(file)[0]
                parts = name_part.rsplit("_", 1)
                s_name = parts[0].replace("_", " ")
                s_id = parts[1] if len(parts) > 1 else "N/A"
                
                with cols[idx % 4]:
                    st.image(f"student_faces/{file}", caption=f"{s_name} (ID: {s_id})", width="stretch")
        else:
            st.warning("কোনো শিক্ষার্থীর ছবি পাওয়া যায়নি।")
