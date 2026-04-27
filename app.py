import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from groq import Groq
from dotenv import load_dotenv
from fpdf import FPDF
import os
import re
from datetime import date

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="YT Summariser", page_icon="🎬", layout="wide")

from theme import THEME_CSS
st.markdown(THEME_CSS, unsafe_allow_html=True)

# --- Daily Count ---
today = str(date.today())
if "last_date" not in st.session_state:
    st.session_state.last_date = today
    st.session_state.daily_count = 0
if st.session_state.last_date != today:
    st.session_state.last_date = today
    st.session_state.daily_count = 0
daily_count = st.session_state.daily_count

# --- Session History ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Helpers ---
def get_video_id(url):
    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11})"
    match = re.search(pattern, url)
    return match.group(1) if match else None

def get_transcript(video_id):
    try:
        ytt = YouTubeTranscriptApi()
        transcript = ytt.fetch(video_id)
        return " ".join([t.text for t in transcript])
    except Exception:
        return None

def summarise(transcript, style):
    style_prompts = {
        "Detailed": "Provide a thorough, detailed summary covering everything discussed. Use clear headings and subheadings.",
        "Brief": "Provide a concise summary in under 200 words covering only the main points.",
        "Bullet Points": "Summarise the entire video as clean bullet points grouped under relevant headings."
    }
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""You are a precise note-taker. Fix any spelling or grammar errors from auto-generated captions.
{style_prompts[style]}

Transcript:
{transcript[:15000]}"""
            }
        ],
        max_tokens=2048
    )
    return response.choices[0].message.content

def download_pdf(summary, title):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 10, title)
    pdf.ln(4)
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 8, summary)
    return bytes(pdf.output())

# --- Header ---
st.title("🎬 YT Summariser")
st.caption("Paste any YouTube URL and get an AI-powered summary or full transcript instantly.")
st.markdown("---")

# --- Input ---
col1, col2 = st.columns([3, 1])
with col1:
    url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=...")
with col2:
    style = st.selectbox("Summary Style", ["Detailed", "Brief", "Bullet Points"])

video_id = get_video_id(url) if url else None

if video_id:
    st.image(f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg", width=360)

st.markdown("")
process = st.button("Generate", type="primary", use_container_width=True)

# --- Tabs ---
tab1, tab2 = st.tabs(["📄 Transcript", "✨ Summary"])

if process:
    if not url or not video_id:
        st.error("Please enter a valid YouTube URL.")
    else:
        with st.spinner("Fetching transcript..."):
            transcript = get_transcript(video_id)

        if not transcript:
            st.error("This video has no subtitles. Try a different video.")
        else:
            with tab1:
                st.markdown("### Full Transcript")
                st.text_area("", transcript, height=400)
                st.download_button(
                    "⬇️ Download Transcript",
                    data=transcript,
                    file_name="transcript.txt",
                    mime="text/plain"
                )

            with tab2:
                with st.spinner("Summarising..."):
                    summary = summarise(transcript, style)

                st.session_state.daily_count += 1
                daily_count = st.session_state.daily_count
                st.session_state.history.append({
                    "url": url,
                    "thumbnail": f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg",
                    "style": style,
                    "summary": summary
                })

                st.markdown("### Summary")
                st.markdown(summary)

                pdf = download_pdf(summary, url)
                st.download_button(
                    "⬇️ Download as PDF",
                    data=pdf,
                    file_name="summary.pdf",
                    mime="application/pdf"
                )

st.markdown("---")
st.caption(f"Free tier · {5 - daily_count} generations remaining today")

# --- History ---
if st.session_state.history:
    st.markdown("### 📋 History")
    for i, item in enumerate(reversed(st.session_state.history)):
        with st.expander(f"Summary {len(st.session_state.history) - i} — {item['style']}"):
            st.image(item["thumbnail"], width=200)
            st.markdown(item["summary"])