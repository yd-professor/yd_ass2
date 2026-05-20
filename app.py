import streamlit as st
import requests
import json
from datetime import datetime

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="WrenchWise Marketing AI",
    page_icon="🔧",
    layout="centered"
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #0f0f0f;
    color: #f0f0f0;
}

h1 {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 3rem;
    letter-spacing: 3px;
    color: #f5a623;
}

.stTextInput > div > div > input {
    background-color: #1c1c1c;
    color: #f0f0f0;
    border: 1px solid #f5a623;
    border-radius: 8px;
}

.stTextArea > div > div > textarea {
    background-color: #1c1c1c;
    color: #f0f0f0;
    border: 1px solid #f5a623;
    border-radius: 8px;
}

.stButton > button {
    background-color: #f5a623;
    color: #0f0f0f;
    font-weight: 700;
    font-size: 1rem;
    border: none;
    border-radius: 8px;
    padding: 0.6rem 2rem;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #e09010;
    transform: scale(1.03);
}

.output-box {
    background-color: #1c1c1c;
    border-left: 4px solid #f5a623;
    padding: 1.2rem 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
}

.output-box h4 {
    color: #f5a623;
    margin-bottom: 0.4rem;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.output-box p {
    color: #f0f0f0;
    font-size: 1rem;
    margin: 0;
}

.badge {
    display: inline-block;
    background: #f5a623;
    color: #0f0f0f;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 20px;
    letter-spacing: 1px;
    margin-bottom: 1rem;
}

footer {
    color: #555;
    text-align: center;
    font-size: 0.75rem;
    margin-top: 3rem;
}
</style>
""", unsafe_allow_html=True)

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="badge">🔧 INTERNATIONAL BUSINESS MARKETING</div>', unsafe_allow_html=True)
st.markdown("# WRENCHWISE")
st.markdown("**AI-Powered Marketing Content Generator**")
st.markdown("---")

# ─── Sidebar — Token Input ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔑 HuggingFace Token")
    hf_token = st.text_input("Paste your HF token here", type="password", placeholder="hf_xxxxxxxxxxxx")
    st.caption("Get your token from [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)")
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.caption("WrenchWise Marketing AI generates product titles, slogans, expert descriptions, and market analysis using HuggingFace LLMs.")

# ─── HuggingFace API Call ───────────────────────────────────────────────────────
def query_hf(prompt, token):
    API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 512,
            "temperature": 0.8,
            "return_full_text": False
        }
    }
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        result = response.json()
        if isinstance(result, list) and "generated_text" in result[0]:
            return result[0]["generated_text"].strip()
        elif "error" in result:
            return f"❌ API Error: {result['error']}"
        else:
            return "⚠️ Unexpected response from API."
    except Exception as e:
        return f"❌ Connection Error: {str(e)}"

# ─── Main Form ─────────────────────────────────────────────────────────────────
st.markdown("### 🛠 Product Details")

product_name = st.text_input("Product Name", placeholder="e.g., SmartWatch Pro X")
product_category = st.text_input("Product Category", placeholder="e.g., Wearable Technology")
target_market = st.text_input("Target Market", placeholder="e.g., Young professionals aged 22–35")
product_features = st.text_area("Key Features (one per line)", placeholder="e.g.,\nLong battery life\nWaterproof design\nHealth monitoring", height=120)

st.markdown("---")
generate_btn = st.button("⚡ Generate Marketing Content")

# ─── Generation Logic ──────────────────────────────────────────────────────────
if generate_btn:
    if not hf_token:
        st.error("⚠️ Please enter your HuggingFace token in the sidebar!")
    elif not product_name or not product_category:
        st.warning("⚠️ Product Name and Category are required!")
    else:
        features_text = product_features.strip() if product_features.strip() else "No specific features provided."

        # Build prompt
        prompt = f"""[INST] You are an expert international business marketing consultant.

Generate a complete marketing package for the following product:

Product Name: {product_name}
Category: {product_category}
Target Market: {target_market if target_market else 'General consumers'}
Key Features:
{features_text}

Provide ALL of the following in this exact format:

TITLE: (A catchy product title — max 10 words)
SLOGAN: (A memorable marketing slogan — max 15 words)
DESCRIPTION 1: (Expert marketing description — 2-3 sentences, formal tone)
DESCRIPTION 2: (Social media style description — 2-3 sentences, engaging tone)
DESCRIPTION 3: (Technical/B2B description — 2-3 sentences, professional tone)
MARKET ANALYSIS: (3-4 sentences about target market potential, competition, and positioning strategy)
UNIQUE SELLING POINT: (1 clear sentence about what makes this product stand out)

[/INST]"""

        with st.spinner("🤖 Generating marketing content... please wait..."):
            raw_output = query_hf(prompt, hf_token)

        if "❌" in raw_output or "⚠️" in raw_output:
            st.error(raw_output)
        else:
            st.markdown("---")
            st.markdown("## 📦 Generated Marketing Package")

            # Parse sections
            sections = {
                "TITLE": ("🏷️ Product Title", "title"),
                "SLOGAN": ("📢 Marketing Slogan", "slogan"),
                "DESCRIPTION 1": ("📝 Expert Description", "desc1"),
                "DESCRIPTION 2": ("📱 Social Media Description", "desc2"),
                "DESCRIPTION 3": ("🏢 B2B / Technical Description", "desc3"),
                "MARKET ANALYSIS": ("📊 Market Analysis", "analysis"),
                "UNIQUE SELLING POINT": ("⭐ Unique Selling Point", "usp"),
            }

            parsed = {}
            for key in sections:
                try:
                    start = raw_output.upper().find(key + ":")
                    if start == -1:
                        parsed[key] = "Not generated."
                        continue
                    start += len(key) + 1
                    # Find next key
                    next_pos = len(raw_output)
                    for other_key in sections:
                        if other_key != key:
                            pos = raw_output.upper().find(other_key + ":", start)
                            if pos != -1 and pos < next_pos:
                                next_pos = pos
                    parsed[key] = raw_output[start:next_pos].strip()
                except Exception:
                    parsed[key] = "Not generated."

            # Display
            for key, (label, _) in sections.items():
                st.markdown(f"""
                <div class="output-box">
                    <h4>{label}</h4>
                    <p>{parsed.get(key, 'Not generated.')}</p>
                </div>
                """, unsafe_allow_html=True)

            # ─── Download Report ───────────────────────────────────────────────
            st.markdown("---")
            report_lines = [
                "=" * 60,
                "WRENCHWISE — AI MARKETING REPORT",
                f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                "=" * 60,
                f"Product Name   : {product_name}",
                f"Category       : {product_category}",
                f"Target Market  : {target_market}",
                f"Features       : {features_text}",
                "=" * 60,
            ]
            for key, (label, _) in sections.items():
                report_lines.append(f"\n{label.upper()}")
                report_lines.append("-" * 40)
                report_lines.append(parsed.get(key, "Not generated."))

            report_lines.append("\n" + "=" * 60)
            report_lines.append("WrenchWise — Innovate. Engineer. Excel.")
            report_text = "\n".join(report_lines)

            st.download_button(
                label="📥 Download Report (.txt)",
                data=report_text,
                file_name=f"WrenchWise_{product_name.replace(' ', '_')}_Report.txt",
                mime="text/plain"
            )

# ─── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<footer>
    WrenchWise — Innovate. Engineer. Excel. | International Business Marketing Assignment
</footer>
""", unsafe_allow_html=True)
