import streamlit as st
import time

# إعدادات الصفحة
st.set_page_config(page_title="EngiTasker", page_icon="🏗️")

st.title("🏗️ EngiTasker: مساعد مهندس الحاسبات")
st.write("نظم مشاريعك الدراسية وركز في مذاكرتك")

# قسم إضافة مشروع جديد
st.subheader("➕ إضافة مشروع جديد")
col1, col2 = st.columns(2)

with col1:
    project_name = st.text_input("اسم المشروع (مثلاً: Spam Detector)")
    subject = st.selectbox("المادة", ["Pattern Recognition", "Software Engineering", "Cybersecurity", "Data Science"])

with col2:
    priority = st.select_slider("أهمية المشروع", options=["عادي", "مهم", "عاجل جداً"])
    deadline = st.date_input("موعد التسليم")

if st.button("حفظ المشروع"):
    st.success(f"تم حفظ مشروع {project_name} في مادة {subject} بنجاح!")
    st.balloons() # حركة احتفالية لما يدوس على الزرار

st.divider()

# قسم عداد التركيز (Pomodoro)
st.subheader("⏱️ عداد التركيز (Focus Timer)")
minutes = st.number_input("حدد وقت التركيز (بالدقائق):", value=25)

if st.button("ابدأ التركيز الآن"):
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(101):
        time.sleep(minutes * 0.6) # بيحاكي الوقت
        progress_bar.progress(i)
        status_text.text(f"مستوى التركيز: {i}%")
    
    st.warning("وقت المستقطع! خد راحة يا بشمهندس.")