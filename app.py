
import streamlit as st
import os
from groq import Groq

# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="TruthGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# ----------------------------------
# 2. CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.title {
    font-size: 42px;
    font-weight: 800;
    color: #17365D;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: white;
    border: 1px solid #e2e8f0;
}

.stButton > button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    width: 100%;
    height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #24558b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# 3. APP HEADER
# ----------------------------------

st.markdown(
    '<div class="title">🛡️ TruthGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Fake News Detection and Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# ----------------------------------
# 4. SIDEBAR
# ----------------------------------

with st.sidebar:

    st.title("🛡️ TruthGuard")

    st.write("Your AI news analysis assistant.")

    st.divider()

    language = st.selectbox(
        "Select Output Language",
        ["English", "Urdu"]
    )

    st.divider()

    st.info(
        "Paste a news headline, article, "
        "or social media claim to analyze it."
    )

    st.caption("Powered by Groq GPT-OSS 120B")

# ----------------------------------
# 5. USER INPUT
# ----------------------------------

st.subheader("📰 Analyze News")

news_text = st.text_area(
    "Paste your news here:",
    placeholder="Enter a news headline or complete article...",
    height=220
)

# ----------------------------------
# 6. AI ANALYSIS FUNCTION
# ----------------------------------

def analyze_news(news):

    # Get API key securely
    api_key = st.secrets.get(
        "GROQ_API_KEY",
        os.getenv("GROQ_API_KEY")
    )

    if not api_key:
        raise ValueError(
            "Groq API key is missing. "
            "Please configure GROQ_API_KEY."
        )

    # Connect to Groq
    client = Groq(api_key=api_key)

    # AI instructions
    system_prompt = """
You are TruthGuard AI, a careful news analysis assistant.

Your task is to analyze news articles, headlines,
and social media claims.

IMPORTANT RULES:
1. Never invent facts or sources.
2. Never declare news fake only because it sounds suspicious.
3. Distinguish between verified facts, allegations,
   opinions, and unverified claims.
4. If evidence is insufficient, say so clearly.
5. Explain uncertainty honestly.
6. Do not assume that emotional language means
   the news is false.

Classify the submitted content using ONLY these labels:

- Likely Reliable
- Potentially Misleading
- Unverified

Analyze:
- Main claim
- Credibility assessment
- Reasoning
- Sensational or emotional language
- Missing information
- What evidence should be checked

The user may submit Urdu or English content.

Respond in the language requested by the user.

Use this exact output structure:

### 1. News Classification
### 2. Main Claim
### 3. Credibility Assessment
### 4. Detailed Explanation
### 5. Sensational Language Analysis
### 6. Missing Information
### 7. Verification Recommendations

Do not pretend you have searched the internet.
"""

    # Send request to GPT-OSS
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


# ----------------------------------
# 7. ANALYZE BUTTON
# ----------------------------------

if st.button("🔍 Analyze News"):

    if not news_text.strip():

        st.warning("Please enter some news first.")

    elif len(news_text.strip()) < 20:

        st.warning(
            "Please enter a longer headline or news claim."
        )

    else:

        with st.spinner(
            "🤖 GPT-OSS is analyzing your news..."
        ):

            try:

                result = analyze_news(news_text)

                st.divider()

                st.subheader("📊 Analysis Results")

                st.markdown(
                    '<div class="result-box">',
                    unsafe_allow_html=True
                )

                st.markdown(result)

                st.markdown("</div>", unsafe_allow_html=True)

                st.success(
                    "News analysis completed!"
                )

                st.caption(
                    "AI-generated assessment only. "
                    "Verify important claims using independent "
                    "and trustworthy sources."
                )

            except Exception as e:

                st.error(
                    "Something went wrong. Please check "
                    "your API key and connection."
                )

                st.code(str(e))

# ----------------------------------
# 8. FOOTER
# ----------------------------------

st.divider()

st.caption(
    "TruthGuard AI | Built with Python, "
    "Streamlit and Groq GPT-OSS 120B"
)

st.caption(
    "This application provides preliminary AI analysis, "
    "not definitive verification of news."
)
