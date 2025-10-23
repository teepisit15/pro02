import streamlit as st

st.title("👨‍💻 เกี่ยวกับผู้จัดทำ (About Me)")

# --- ใส่รูปหรือ GIF ที่เกี่ยวกับ Premier League ---
st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZjU3MTg2MmQ3NWQyYmFiMjQ3Mjg2YmE3N2I2N2ZiNjc5MWE2NmVjYyZlcD12MV9pbnRlcm5hbF9naWZzX2dpZklkJmN0PWc/Js1M2bzxxePT0zD0vY/giphy.gif") 

st.header("ชื่อ-สกุล: พิสิษฐ์ รัตนะ")
st.subheader("รหัสนักศึกษา: 6610886123")

st.write("---")

st.header("เกี่ยวกับโปรเจกต์นี้")
st.write("""
โปรเจกต์นี้เป็นส่วนหนึ่งของวิชา **การเขียนโปรแกรมภาษาคอมพิวเตอร์ขั้นสูง**...

เหตุผลที่เลือกทำหัวข้อ **"Premier League 23/24 Stats"** เพราะเป็นลีกฟุตบอลที่ได้รับความนิยมสูงสุดในโลก และมีข้อมูลสถิติที่น่าสนใจให้วิเคราะห์มากมาย ทั้งในแง่ของทีมและผู้เล่น
""")

st.subheader("สิ่งที่ได้เรียนรู้จากโปรเจกต์นี้:")
st.markdown("""
* **การสร้าง Multipages App:** เรียนรู้วิธีการจัดโครงสร้างโปรเจกต์ Streamlit โดยใช้โฟลเดอร์ `pages`
* **การจัดการข้อมูล:** ใช้ `pandas` ในการอ่านไฟล์ `.csv` หลายไฟล์ และจัดการข้อมูลจากหลายแหล่ง (เช่น การอ่านไฟล์จากโฟลเดอร์ย่อย)
* **การกรองข้อมูล (Filtering):** สร้าง Interaction ให้ผู้ใช้เลือกทีมที่สนใจได้ด้วย `st.selectbox`
* **การแสดงผลข้อมูล (Data Viz):**
    * `st.dataframe` สำหรับการแสดงตารางคะแนน
    * `st.bar_chart` เพื่อเปรียบเทียบสถิติ (ดาวซัลโว, แอสซิสต์, สถิติทีม)
* **การ Deploy:** เรียนรู้กระบวนการอัปโหลดโค้ด (รวมถึงไฟล์ข้อมูล) ขึ้น GitHub และ Deploy ผ่าน Streamlit Cloud
""")

st.write("---")
# --- อย่าลืมใส่ลิงก์ GitHub ของคุณ ---
st.link_button("ไปที่ GitHub Repository ของโปรเจกต์นี้", "[ใส่ลิงก์ GitHub ของคุณที่นี่]")