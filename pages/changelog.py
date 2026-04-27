import streamlit as st

st.set_page_config(page_title="Changelog", page_icon="📝", layout="wide")

from theme import THEME_CSS
st.markdown(THEME_CSS, unsafe_allow_html=True)

st.title("📝 Changelog")
st.caption("What's new, what's fixed, what's coming.")
st.markdown("---")

st.markdown("### v1.0.0 — April 2026")
st.markdown("Initial release.")
st.markdown("""
- AI-powered YouTube video summariser
- Three summary styles: Detailed, Brief, Bullet Points
- Full transcript extraction and download
- PDF summary download
- Session-based summary history
- Pricing page with Free / Pro / Enterprise tiers
- About, FAQ, Changelog, Contact, Feedback, Terms pages
""")

st.markdown("---")
st.markdown("### 🔮 Roadmap")
st.markdown("""
- **v1.1** — User authentication with persistent history
- **v1.2** — Multilingual support (Hindi, Spanish, French)
- **v1.3** — Podcast and Vimeo support
- **v1.4** — Chrome extension for one-click summarisation
- **v2.0** — API access for Pro and Enterprise users
""")