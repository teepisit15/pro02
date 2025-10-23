import streamlit as st
import pandas as pd

st.title("🏆 ตารางคะแนนและสถิติทีม (Team Stats 2023-2024)")

@st.cache_data
def load_team_data():
    try:
        df = pd.read_csv("pl_table_2023_24.csv")
        return df
    except FileNotFoundError:
        st.error("ไม่พบไฟล์ 'pl_table_2023_24.csv' กรุณาวางไฟล์ไว้ที่เดียวกับ Home.py")
        return pd.DataFrame()

df_teams = load_team_data()

if not df_teams.empty:
    
    # --- ส่วน DEBUG: นี่คือส่วนที่เพิ่มเข้ามา ---
    st.header("DEBUG: ตรวจสอบข้อมูลดิบ 5 แถวแรก")
    st.warning("กรุณาดูชื่อคอลัมน์ในตารางข้างล่างนี้ แล้วแจ้งกลับไปที่ Chat")
    st.dataframe(df_teams.head())
    
    st.header("DEBUG: รายชื่อคอลัมน์ทั้งหมดในไฟล์")
    st.write("รายชื่อคอลัมน์ทั้งหมดคือ:")
    st.write(df_teams.columns.tolist())
    # --- จบส่วน DEBUG ---

    st.header("ตารางคะแนนพรีเมียร์ลีก 2023-2024")
    
    # ลองแสดงตารางคะแนน (อาจจะ Error ถ้าคอลัมน์ 'Rank' ไม่มี)
    try:
        st.dataframe(df_teams.set_index('Rank'), use_container_width=True)
    except KeyError:
        st.warning("ไม่พบคอลัมน์ 'Rank', แสดงตารางแบบปกติแทน")
        st.dataframe(df_teams, use_container_width=True)
    
    
    # --- ผมจะปิด (Comment out) ส่วนที่ทำให้เกิด Error ไปก่อน ---
    
    st.header("เปรียบเทียบสถิติทีม (รอแก้ไขชื่อคอลัมน์)")

    st.subheader("⚽️ 10 อันดับทีมที่ยิงประตูสูงสุด (Goals For)")
    st.info("ส่วนนี้จะแสดงผลหลังจากเราแก้ไขชื่อคอลัมน์ 'GF' และ 'Team Name' ให้ถูกต้อง")
    # try:
    #     df_teams['GF'] = pd.to_numeric(df_teams['GF'], errors='coerce')
    #     top_10_gf = df_teams.nlargest(10, 'GF').set_index('Team Name')
    #     st.bar_chart(top_10_gf['GF'])
    # except KeyError:
    #     st.error("ไม่พบคอลัมน์ 'GF' หรือ 'Team Name'")

    st.subheader("🛡️ 10 อันดับทีมที่เสียประตูน้อยที่สุด (Goals Against)")
    st.info("ส่วนนี้จะแสดงผลหลังจากเราแก้ไขชื่อคอลัมน์ 'GA' และ 'Team Name' ให้ถูกต้อง")
    # try:
    #     df_teams['GA'] = pd.to_numeric(df_teams['GA'], errors='coerce')
    #     best_10_ga = df_teams.nsmallest(10, 'GA').set_index('Team Name')
    #     st.bar_chart(best_10_ga['GA'])
    # except KeyError:
    #     st.error("ไม่พบคอลัมน์ 'GA' หรือ 'Team Name'")
else:
    st.info("กรุณาเพิ่มไฟล์ 'pl_table_2023_24.csv' เพื่อเริ่มการวิเคราะห์")