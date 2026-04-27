import streamlit as st
from theme import THEME_CSS

st.set_page_config(page_title="Pricing", page_icon="💎", layout="wide")
st.markdown(THEME_CSS, unsafe_allow_html=True)

st.title("💎 Pricing Plans")
st.caption("Choose the plan that works for you.")
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🆓 Free")
    st.markdown("**$0 / month**")
    st.markdown("""
- 3 summaries per day
- Brief, Detailed & Bullet styles
- PDF download
- Summary history (session only)
- Standard speed
""")
    st.button("Get Started", key="free", use_container_width=True)

with col2:
    st.markdown("### ⚡ Pro")
    st.markdown("**$9 / month**")
    st.markdown("""
- Unlimited summaries
- All summary styles
- PDF download
- Persistent summary history
- Priority speed
- Email support
""")
    st.button("Upgrade to Pro", key="pro", type="primary", use_container_width=True)

with col3:
    st.markdown("### 🏢 Enterprise")
    st.markdown("**Custom pricing**")
    st.markdown("""
- Everything in Pro
- Team accounts
- API access
- Custom integrations
- Dedicated support
- SLA guarantee
""")
    st.button("Contact Us", key="enterprise", use_container_width=True)

st.markdown("---")
st.caption("All plans include access to the latest AI models. No hidden fees.")