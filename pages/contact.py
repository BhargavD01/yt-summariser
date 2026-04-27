import streamlit as st

st.set_page_config(page_title="Contact", page_icon="📬", layout="wide")

from theme import THEME_CSS
st.markdown(THEME_CSS, unsafe_allow_html=True)

st.title("📬 Contact")
st.caption("Have a question or want to get in touch? Fill out the form below.")
st.markdown("---")

with st.form("contact_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    subject = st.selectbox("Subject", [
        "General Inquiry",
        "Bug Report",
        "Feature Request",
        "Pro / Enterprise Plan",
        "Other"
    ])
    message = st.text_area("Message", height=180)
    submitted = st.form_submit_button("Send Message", use_container_width=True)

if submitted:
    if not name or not email or not message:
        st.error("Please fill in all fields.")
    elif "@" not in email:
        st.error("Please enter a valid email address.")
    else:
        st.success("✅ Message received. We'll get back to you within 24 hours.")