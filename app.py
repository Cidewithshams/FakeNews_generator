
import streamlit as st
import os
from groq import Groq

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TruthGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(135deg, #172554, #1e3a8a);
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #334f91;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

.section-title {
    color: #e2e8f0;
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
}

.feature-card {
    background: #151f33;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #27364f;
    min-height: 125px;
}

.feature-card h3 {
    color: #60a5fa;
    font-size: 17px;
}

.feature-card p {
    color: #cbd5e1;
    font-size: 14px;
}

.result-card {
    background: #151f33;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #334155;
    margin-top: 20px;
}

.stTextArea textarea {
    background-color: #151f33 !important;
    color: white !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
}

.stButton > button {
    background: linear-gradient(90deg, #2563eb, #3b82f6);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
    border: none;
}

div[data-testid="stSidebar"] {
    background: #111c30;
}

div[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

hr {
    border-color: #27364f;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🛡️ TruthGuard AI")

    st.caption("Intelligent News Analysis Platform")

    st.divider()

    st.markdown("### ⚙️ Settings")

    language = st.selectbox(
        "Analysis Language",
        ["English", "Urdu"]
    )

    st.divider()

    st.markdown("### ✨ Features")

    st.markdown("""
    - 📰 News Analysis
    - 🤖 AI Classification
    - 🔍 Claim Assessment
    - 💡 Detailed Explanation
    - 🌐 English & Urdu
    """)

    st.divider()

    st.markdown("### 🧠 AI Model")

    st.success("GPT-OSS 120B")

    st.caption("Powered by Groq API")

    st.divider()

    st.caption("TruthGuard AI © 2026")


# ==========================================
# 4. HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">

    <h1>🛡️ TruthGuard AI</h1>

    <p>
    Detect misleading information with
    Artificial Intelligence.
    </p>

    <p>
    Analyze headlines, articles and social media claims.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. FEATURE CARDS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🔍 Smart Analysis</h3>
        <p>Analyze news using advanced AI language understanding.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🤖 AI Detection</h3>
        <p>Identify potentially misleading and unverified claims.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>📊 Detailed Results</h3>
        <p>Understand the reasoning behind the AI assessment.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 6. NEWS INPUT
# ==========================================

st.markdown(
    '<div class="section-title">📰 Analyze Your News</div>',
    unsafe_allow_html=True
)

st.write(
    "Paste a news headline, article or social media claim below."
)

news_text = st.text_area(
    "News Content",
    placeholder="Example: The Government has announced free laptops for all university students...",
    height=200,
    label_visibility="collapsed"
)

st.caption("💡 Tip: Enter a complete news claim for a more useful analysis.")


# ==========================================
# 7. GROQ AI FUNCTION
# ==========================================

def analyze_news(news):

    try:
        api_key = st.secrets.get("GROQ_API_KEY", None)
    except Exception:
        api_key = None

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    system_prompt = """
You are TruthGuard AI, a careful news analysis assistant.

Analyze news articles, headlines and social media claims.

IMPORTANT RULES:

1. Never invent facts or sources.
2. Never declare news fake only because it sounds suspicious.
3. Distinguish verified facts, allegations, opinions
   and unverified claims.
4. If evidence is insufficient, say so clearly.
5. Explain uncertainty honestly.
6. Emotional language alone does not prove news is false.
7. Do not pretend you have searched the internet.

Use ONLY these classifications:

- Likely Reliable
- Potentially Misleading
- Unverified

Analyze:

- Main claim
- Credibility assessment
- Detailed explanation
- Sensational language
- Missing information
- Verification recommendations

Respond in the language requested by the user.

Use this exact structure:

### 1. News Classification
### 2. Main Claim
### 3. Credibility Assessment
### 4. Detailed Explanation
### 5. Sensational Language Analysis
### 6. Missing Information
### 7. Verification Recommendations
"""

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": (
                    "Analyze this news in "
                    + language
                    + ":\n\n"
                    + news
                )
            }
        ],

        temperature=0.2,

        max_completion_tokens=1500
    )

    return response.choices[0].message.content


# ==========================================
# 8. ANALYZE BUTTON
# ==========================================

st.write("")

if st.button("🔍 ANALYZE NEWS NOW"):

    if not news_text.strip():

        st.warning("Please enter news content first.")

    elif len(news_text.strip()) < 20:

        st.warning("Please enter a longer news claim.")

    else:

        with st.spinner("🤖 TruthGuard AI is analyzing your news..."):

            try:

                result = analyze_news(news_text)

                st.markdown("---")

                st.markdown(
                    '<div class="section-title">📊 AI Analysis Results</div>',
                    unsafe_allow_html=True
                )

                with st.container(border=True):

                    st.markdown(result)

                st.success("Analysis completed successfully!")

                st.download_button(
                    label="📥 Download Analysis Report",
                    data=result,
                    file_name="TruthGuard_Analysis.txt",
                    mime="text/plain"
                )

                st.info(
                    "This is an AI-generated preliminary assessment. "
                    "It does not independently verify claims using live sources."
                )

            except Exception as e:

                st.error("Unable to analyze the news.")

                st.code(str(e))


# ==========================================
# 9. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#94a3b8; padding:15px;">

        <h4 style="color:#60a5fa;">🛡️ TruthGuard AI</h4>

        <p>Built with Python | Streamlit | Groq GPT-OSS 120B</p>

        <p>Think Smart. Verify Before You Believe.</p>

    </div>
    """,
    unsafe_allow_html=True
)
