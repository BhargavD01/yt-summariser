import streamlit as st

st.set_page_config(page_title="Feedback", page_icon="💬", layout="wide")

from theme import THEME_CSS
st.markdown(THEME_CSS, unsafe_allow_html=True)

st.title("💬 Feedback")
st.caption("Help us improve YT Summariser. Your feedback means a lot.")
st.markdown("---")

st.markdown("### How would you rate your experience?")
rating = st.select_slider(
    "",
    options=["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
    value="⭐⭐⭐"
)

st.markdown("### What did you use it for?")
use_case = st.multiselect(
    "",
    ["Studying / Research", "Work", "Personal Interest", "Content Creation", "Other"]
)

st.markdown("### What worked well?")
worked_well = st.text_area("", placeholder="The summary was accurate and saved me a lot of time...", height=120)

st.markdown("### What could be improved?")
improvement = st.text_area("", placeholder="I wish it supported longer videos...", height=120)

st.markdown("### Any other comments?")
other = st.text_area("", placeholder="Optional...", height=100)

st.markdown("")
if st.button("Submit Feedback", type="primary", use_container_width=True):
    if not worked_well and not improvement and not other:
        st.error("Please fill in at least one feedback field.")
    else:
        st.success("✅ Thank you for your feedback! It genuinely helps us improve.")