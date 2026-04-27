import streamlit as st

st.set_page_config(page_title="About", page_icon="ℹ️", layout="wide")

from theme import THEME_CSS
st.markdown(THEME_CSS, unsafe_allow_html=True)

st.title("ℹ️ About")
st.caption("Everything you need to know about YT Summariser.")
st.markdown("---")

st.markdown("""
### What is YT Summariser?
YT Summariser is an AI-powered tool that transforms any YouTube video into a clean, structured summary or full transcript — in seconds.

Whether you're a student trying to extract key points from a lecture, a researcher skimming through talks, or someone who just wants the gist of a video without watching it, YT Summariser has you covered.

---

### How it works
1. Paste any YouTube URL into the input field
2. Choose your preferred summary style — Detailed, Brief, or Bullet Points
3. Hit **Generate**
4. Get the full transcript or an AI-powered summary instantly
5. Download as PDF or plain text

---

### Tech Stack
| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| AI Model | LLaMA 3.3 70B via Groq API |
| Transcript Extraction | youtube-transcript-api |
| PDF Generation | FPDF2 |
| Language | Python 3.12 |

---

### Limitations
- Only works on videos with subtitles or auto-generated captions enabled
- Free tier is limited to 5 summaries per session
- Transcripts longer than 15,000 characters are trimmed for summarisation

---

### Built by
This project was built as part of a portfolio of AI/ML projects during BTech CSE (Year 2).
""")