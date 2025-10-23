import streamlit as st
import pandas as pd

st.title("📊 สถิติผู้นำนักเตะ (Player Leaders 2023-2024)")

@st.cache_data
def load_player_data(file_name):
    try:
        df = pd.read_csv(file_name) 
        return df
    except FileNotFoundError:
        st.error(f"ไม่พบไฟล์ '{file_name}'")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"เกิดปัญหาในการอ่านไฟล์ '{file_name}': {e}")
        return pd.DataFrame()

# --- โหลดข้อมูล ---
df_scorers = load_player_data("player_top_scorers.csv")
df_assists = load_player_data("player_top_assists.csv")

# --- START DEBUG SECTION ---
st.header("DEBUG: ตรวจสอบไฟล์ 'player_top_scorers.csv'")
if not df_scorers.empty:
    st.warning("กรุณาดูชื่อคอลัมน์ในตารางและรายชื่อข้างล่างนี้ แล้วแจ้งกลับมาที่ Chat")
    
    st.subheader("5 แถวแรกของ 'player_top_scorers.csv'")
    st.dataframe(df_scorers.head())
    
    st.subheader("รายชื่อคอลัมน์ทั้งหมดใน 'player_top_scorers.csv'")
    st.write("รายชื่อคอลัมน์คือ:")
    st.write(df_scorers.columns.tolist())
else:
    st.error("ไม่พบไฟล์ 'player_top_scorers.csv' ที่จะตรวจสอบ")
# --- END DEBUG SECTION ---

# --- ผมจะปิด (Comment out) ส่วนที่ทำให้เกิด Error ไปก่อน ---
st.header("ส่วนที่เหลือ (รอแก้ไขชื่อคอลัมน์)")
st.info("ส่วนนี้จะแสดงผลหลังจากเราแก้ไขชื่อคอลัมน์ 'Team Name' ให้ถูกต้อง")

# if not df_scorers.empty:
#     # team_list = sorted(df_scorers['Team Name'].unique()) # <--- This line caused the error
#     selected_team = st.selectbox(
#         "เลือกทีมเพื่อกรองข้อมูล (หรือดูทั้งหมด):",
#         ["All Teams"] # + team_list
#     )
# else:
#     selected_team = "All Teams"

# st.subheader("⚽️ อันดับดาวซัลโว (Top Scorers)")
# ... (ส่วนที่เหลือถูกปิดไว้ชั่วคราว) ...