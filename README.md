# 🎬 YT Summariser

An AI-powered YouTube video summariser that transforms any video into a clean, structured summary or full transcript — in seconds.

🔗 Live Demo: https://yt-summariser-bybhargav.streamlit.app/

---

## Features

- AI Summarisation** — three styles: Detailed, Brief, and Bullet Points
- Full Transcript** — extract and download the complete transcript as a text file
- PDF Export** — download any summary as a formatted PDF
- Session History** — revisit all summaries from your current session
- Free Tier Limiting** — 5 summary generations per session
- Futuristic UI** — dark gothic theme with cream light mode

---

## Tech Stack

| Layer | Technology |
| Frontend | Streamlit |
| AI Model | LLaMA 3.3 70B via Groq API |
| Transcript Extraction | youtube-transcript-api |
| PDF Generation | FPDF2 |
| Language | Python 3.12 |

---

## Limitations

- Only works on videos with subtitles or auto-generated captions enabled
- Transcripts are trimmed to 15,000 characters for summarisation
- Session history resets on page reload — persistent history planned for v1.1 with user authentication

---

## Roadmap

- v1.1 — User authentication with persistent history
- v1.2 — Multilingual support (Hindi, Spanish, French)
- v1.3 — Podcast and Vimeo support
- v1.4 — Chrome extension
- v2.0 — API access for Pro and Enterprise users

---

## Author

Built by Bhargav Dhole — BTech CSE Year 2
