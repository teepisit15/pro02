import streamlit as st

st.set_page_config(
    page_title="Premier League Stats 23/24",
    page_icon="⚽"
)

st.title("⚽ Premier League 23/24 Stats Dashboard")
st.subheader("แดชบอร์ดสรุปสถิติพรีเมียร์ลีก ฤดูกาล 2023-2024")

# --- โลโก้ Premier League ---
st.image("https://upload.wikimedia.org/wikipedia/en/thumb/f/f2/Premier_League_Logo.svg/1200px-Premier_League_Logo.svg.png")

st.write("ยินดีต้อนรับสู่แดชบอร์ดสรุปข้อมูลพรีเมียร์ลีก ฤดูกาล 2023-2024")
st.write("ข้อมูลนี้รวบรวมมาจาก Dataset 'Premier League 23/24' บน Kaggle")
st.markdown("""
    **หน้าต่างๆ ในแอปนี้:**
    - **Player Stats:** กราฟสรุปสถิติผู้นำนักเตะ (ดาวซัลโว, แอสซิสต์ ฯลฯ)
    - **Team Stats:** ตารางคะแนน และสถิติภาพรวมของทีม
""")

st.warning("โปรเจกต์นี้จำเป็นต้องมีไฟล์ `pl_table_2023_24.csv` และโฟลเดอร์ `Premleg_23_24` อยู่ในที่เดียวกับ `Home.py`")