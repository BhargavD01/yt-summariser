THEME_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&family=Inter:wght@300;400;500&display=swap');

    /* --- Dark Mode (default) --- */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #0a0a0f;
        color: #c9c9d9;
    }

    .main { background-color: #0a0a0f; }

    .block-container {
        padding: 2rem 3rem;
        max-width: 900px;
        margin: auto;
    }

    h1 {
        font-family: 'Cinzel', serif !important;
        font-size: 2rem !important;
        font-weight: 600 !important;
        color: #a78bfa !important;
        letter-spacing: 0.05em !important;
        text-shadow: 0 0 20px rgba(167, 139, 250, 0.3);
    }

    h2, h3 {
        font-family: 'Cinzel', serif !important;
        font-weight: 400 !important;
        color: #c4b5fd !important;
        letter-spacing: 0.03em !important;
    }

    p, li, .stMarkdown {
        color: #c9c9d9 !important;
        line-height: 1.8 !important;
    }

    hr { border-color: #2a1f3d !important; }

    .stCaption { color: #6b6b8a !important; }

    /* --- Inputs --- */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #12101a !important;
        border: 1px solid #3b2f6e !important;
        border-radius: 8px !important;
        color: #e2e2f0 !important;
        padding: 0.6rem 1rem !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 8px rgba(167, 139, 250, 0.2) !important;
    }

    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background-color: #12101a !important;
        border: 1px solid #3b2f6e !important;
        border-radius: 8px !important;
        color: #e2e2f0 !important;
    }

    /* --- Buttons --- */
    .stButton > button {
        background: linear-gradient(135deg, #4c1d95, #6d28d9) !important;
        color: #f0e6ff !important;
        border: 1px solid #7c3aed !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.03em !important;
        transition: all 0.2s !important;
        box-shadow: 0 0 12px rgba(109, 40, 217, 0.3) !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #5b21b6, #7c3aed) !important;
        box-shadow: 0 0 20px rgba(124, 58, 237, 0.5) !important;
    }

    .stDownloadButton > button {
        background-color: transparent !important;
        color: #a78bfa !important;
        border: 1px solid #7c3aed !important;
        border-radius: 8px !important;
        box-shadow: 0 0 8px rgba(124, 58, 237, 0.2) !important;
    }

    /* --- Tabs --- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px !important;
        background-color: #12101a !important;
        padding: 0.4rem !important;
        border-radius: 10px !important;
        border: 1px solid #2a1f3d !important;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px !important;
        color: #8b8ba8 !important;
        font-weight: 500 !important;
        padding: 0.4rem 1.2rem !important;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #4c1d95, #6d28d9) !important;
        color: #f0e6ff !important;
        box-shadow: 0 0 10px rgba(109, 40, 217, 0.4) !important;
    }

    /* --- Expander --- */
    .stExpander {
        background-color: #12101a !important;
        border: 1px solid #2a1f3d !important;
        border-radius: 10px !important;
    }

    /* --- Sidebar --- */
    [data-testid="stSidebar"] {
        background-color: #0d0b14 !important;
        border-right: 1px solid #2a1f3d !important;
    }

    [data-testid="stSidebar"] a {
        color: #c4b5fd !important;
    }

    /* --- Alerts --- */
    .stAlert { border-radius: 8px !important; }

    /* --- Form submit button --- */
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #4c1d95, #6d28d9) !important;
        color: #f0e6ff !important;
        border: 1px solid #7c3aed !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(109, 40, 217, 0.3) !important;
    }

    /* --- Light Mode Override --- */
    @media (prefers-color-scheme: light) {
        html, body, [class*="css"] {
            background-color: #f5f0e8 !important;
            color: #2a1f3d !important;
        }
        .main { background-color: #f5f0e8 !important; }
        h1 { color: #4c1d95 !important; text-shadow: none !important; }
        h2, h3 { color: #6d28d9 !important; }
        p, li, .stMarkdown { color: #2a1f3d !important; }
        hr { border-color: #d4c5f0 !important; }
        .stCaption { color: #7c6d9e !important; }

        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea {
            background-color: #ede8dc !important;
            border: 1px solid #b5a0d8 !important;
            color: #2a1f3d !important;
        }
        .stSelectbox > div > div {
            background-color: #ede8dc !important;
            border: 1px solid #b5a0d8 !important;
            color: #2a1f3d !important;
        }
        [data-testid="stSidebar"] {
            background-color: #ede8dc !important;
            border-right: 1px solid #d4c5f0 !important;
        }
        .stTabs [data-baseweb="tab-list"] {
            background-color: #ede8dc !important;
            border: 1px solid #d4c5f0 !important;
        }
        .stExpander {
            background-color: #ede8dc !important;
            border: 1px solid #d4c5f0 !important;
        }
    }
</style>
"""