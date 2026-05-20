import streamlit as st
import requests

FLASK_URL = "http://127.0.0.1:5000/predict"

EMOJI = {
    'Depression': '🌧️',
    'Suicidal':   '🆘',
    'Normal':     '✨',
    'Anxiety':    '🌪️',
    'Stress':     '⚡'
}

COLORS = {
    'Depression': 'linear-gradient(135deg, #4b6cb7 0%, #182848 100%)',
    'Suicidal':   'linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%)',
    'Normal':     'linear-gradient(135deg, #11998e 0%, #38ef7d 100%)',
    'Anxiety':    'linear-gradient(135deg, #f7971e 0%, #ffd200 100%)',
    'Stress':     'linear-gradient(135deg, #ff9966 0%, #ff5e62 100%)'
}

st.set_page_config(page_title="Mental Health AI", page_icon="🧠", layout="centered")

# --- Custom Premium CSS ---
st.markdown("""
<style>
    /* Global Background and Typography */
    .stApp {
        background-color: #0d1117;
        color: #c9d1d9;
        font-family: 'Inter', sans-serif;
    }
    
    /* Gradient Title */
    .gradient-title {
        background: linear-gradient(90deg, #00C9FF 0%, #92FE9D 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.1rem;
        color: #8b949e;
        margin-bottom: 2.5rem;
    }

    /* Glassmorphism Text Area */
    .stTextArea textarea {
        background: rgba(22, 27, 34, 0.6) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 12px !important;
        color: #fff !important;
        font-size: 1.1rem !important;
        padding: 1rem !important;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.3) !important;
        backdrop-filter: blur(10px) !important;
        transition: all 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border: 1px solid #00C9FF !important;
        box-shadow: 0 0 15px rgba(0, 201, 255, 0.4) !important;
    }

    /* Custom Gradient Button */
    .stButton > button {
        background: linear-gradient(90deg, #4776E6 0%, #8E54E9 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 2rem !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2) !important;
        transition: all 0.3s ease !important;
        width: 100%;
        margin-top: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 15px 20px rgba(142, 84, 233, 0.4) !important;
    }

    /* Glassmorphism Card for Results */
    .result-card {
        background: rgba(33, 38, 45, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        margin-top: 2rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
        animation: slideUp 0.6s ease-out;
    }
    
    .main-prediction {
        font-size: 2.5rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.5rem;
        padding: 1rem;
        border-radius: 12px;
        color: white;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
    }
    
    .confidence-text {
        text-align: center;
        font-size: 1.2rem;
        color: #a5d6ff;
        margin-bottom: 2rem;
    }

    /* Custom Progress Bars */
    .bar-container {
        width: 100%;
        background-color: #161b22;
        border-radius: 10px;
        margin: 0.5rem 0 1.5rem 0;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.05);
    }
    
    .bar-fill {
        height: 12px;
        border-radius: 10px;
        transition: width 1.5s cubic-bezier(0.22, 1, 0.36, 1);
    }
    
    .class-label {
        display: flex;
        justify-content: space-between;
        font-weight: 500;
        margin-bottom: 0.3rem;
        font-size: 1rem;
        color: #e6edf3;
    }

    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<div class="gradient-title">AI Mental Health Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Gain insights into emotional and mental states through advanced natural language processing.</div>', unsafe_allow_html=True)

# --- Input Section ---
user_input = st.text_area(
    "", 
    height=160,
    placeholder="Share what's on your mind. e.g., 'I've been feeling extremely overwhelmed and unable to sleep lately...'"
)

# --- Action & Results ---
if st.button("Analyze Text", type="primary"):
    if not user_input.strip():
        st.warning("⚠️ Please enter some text to analyze.")
    else:
        with st.spinner("🧠 AI is analyzing your text..."):
            try:
                response = requests.post(FLASK_URL, json={"text": user_input})
                
                if response.status_code == 200:
                    result = response.json()
                    label = result['prediction']
                    confidence = result['confidence']
                    scores = result['all_scores']
                    
                    # Generate HTML for the beautiful result card
                    card_html = f"""
                    <div class="result-card">
                        <div class="main-prediction" style="background: {COLORS.get(label, '#333')};">
                            {EMOJI.get(label, '')} {label.upper()}
                        </div>
                        <div class="confidence-text">
                            Model Confidence: <strong>{confidence}%</strong>
                        </div>
                    """
                    
                    card_html += "<h4 style='color: #8b949e; margin-bottom: 1rem;'>Detailed Probability Breakdown</h4>"
                    
                    # Add custom progress bars for each class
                    for cls, score in sorted(scores.items(), key=lambda x: -x[1]):
                        bar_color = COLORS.get(cls, '#666')
                        card_html += f"""
                        <div>
                            <div class="class-label">
                                <span>{EMOJI.get(cls, '')} {cls}</span>
                                <span>{score}%</span>
                            </div>
                            <div class="bar-container">
                                <div class="bar-fill" style="width: {score}%; background: {bar_color};"></div>
                            </div>
                        </div>
                        """
                    
                    card_html += "</div>"
                    st.markdown(card_html, unsafe_allow_html=True)
                    
                    # Add helpful warning if necessary
                    if label in ('Suicidal', 'Depression'):
                        st.markdown("""
                        <div style="margin-top: 1.5rem; padding: 1rem; border-radius: 8px; background: rgba(255, 65, 108, 0.1); border: 1px solid rgba(255, 65, 108, 0.3); color: #ff8a9f; text-align: center;">
                            <strong>💙 You are not alone.</strong> If you or someone you know is struggling, please reach out to a mental health professional or a crisis helpline immediately.
                        </div>
                        """, unsafe_allow_html=True)
                        
                else:
                    st.error(f"Server returned an error: {response.text}")

            except Exception as e:
                st.error(f"Could not connect to Flask API. Ensure the backend is running.\nError: {e}")
