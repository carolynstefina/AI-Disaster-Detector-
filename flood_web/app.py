import os
os.environ["STREAMLIT_LOGGER_LEVEL"] = "error"
import streamlit as st
import pandas as pd
import pickle
import os
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI Flood Prediction System",
    page_icon="🌊",
    layout="wide"
)

# --------------------------------------------------
# FILE CONFIG
# --------------------------------------------------
DATA_FILE = "flood_data.csv"
MODEL_FILE = "flood_model.pkl"

# --------------------------------------------------
# CHECK FILES
# --------------------------------------------------
if not os.path.exists(DATA_FILE):
    st.error("❌ flood_data.csv not found. Keep it in the same folder.")
    st.stop()

if not os.path.exists(MODEL_FILE):
    st.error("❌ flood_model.pkl not found. Run train_model.py first.")
    st.stop()

# --------------------------------------------------
# LOAD DATA + MODEL
# --------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_model():
    with open(MODEL_FILE, "rb") as f:
        return pickle.load(f)

df = load_data()
model = load_model()

# --------------------------------------------------
# THEME TOGGLE
# --------------------------------------------------
if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "Dark"

theme_choice = st.sidebar.radio(
    "🎨 Choose Theme",
    ["Dark", "Light"],
    index=0 if st.session_state.theme_mode == "Dark" else 1
)
st.session_state.theme_mode = theme_choice

# --------------------------------------------------
# THEME COLORS
# --------------------------------------------------
if theme_choice == "Dark":
    bg_gradient = "linear-gradient(135deg, #0f172a, #111827, #0f766e)"
    text_color = "#ffffff"
    sub_text = "#cbd5e1"
    glass = "rgba(255,255,255,0.08)"
    glass2 = "rgba(255,255,255,0.10)"
    border = "rgba(255,255,255,0.15)"
    card_bg = "rgba(255,255,255,0.08)"
    result_bg = "rgba(255,255,255,0.12)"
    title_color = "#ffffff"
else:
    bg_gradient = "linear-gradient(135deg, #dbeafe, #f8fafc, #ccfbf1)"
    text_color = "#0f172a"
    sub_text = "#334155"
    glass = "rgba(255,255,255,0.75)"
    glass2 = "rgba(255,255,255,0.85)"
    border = "rgba(15,23,42,0.08)"
    card_bg = "rgba(255,255,255,0.85)"
    result_bg = "rgba(255,255,255,0.92)"
    title_color = "#0f172a"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown(f"""
<style>
/* Background */
.stApp {{
    background: {bg_gradient};
    background-attachment: fixed;
    color: {text_color};
}}

/* Streamlit main area */
.block-container {{
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

/* Hide default Streamlit */
#MainMenu {{visibility: hidden;}}
footer {{visibility: hidden;}}
header {{visibility: hidden;}}

/* Rain animation */
.rain {{
    position: fixed;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}}

.drop {{
    position: absolute;
    bottom: 100%;
    width: 2px;
    height: 80px;
    background: rgba(255,255,255,0.18);
    animation: fall linear infinite;
}}

@keyframes fall {{
    to {{
        transform: translateY(120vh);
    }}
}}

/* Hero */
.hero {{
    position: relative;
    z-index: 2;
    background: {glass};
    backdrop-filter: blur(18px);
    border: 1px solid {border};
    border-radius: 30px;
    padding: 45px 30px;
    text-align: center;
    box-shadow: 0 10px 35px rgba(0,0,0,0.18);
    margin-bottom: 25px;
}}

.hero h1 {{
    font-size: 48px;
    font-weight: 800;
    color: {title_color};
    margin-bottom: 12px;
}}

.hero p {{
    font-size: 18px;
    color: {sub_text};
    line-height: 1.8;
    max-width: 900px;
    margin: auto;
}}

/* Glass cards */
.glass-card {{
    background: {glass2};
    backdrop-filter: blur(18px);
    border: 1px solid {border};
    border-radius: 25px;
    padding: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.14);
    margin-bottom: 22px;
}}

/* Parameter cards */
.param-card {{
    background: {card_bg};
    border: 1px solid {border};
    border-radius: 22px;
    padding: 22px 15px;
    text-align: center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.10);
    transition: 0.3s ease;
    margin-bottom: 16px;
}}

.param-card:hover {{
    transform: translateY(-5px);
}}

.param-card h4 {{
    margin: 0;
    font-size: 16px;
    color: {sub_text};
    font-weight: 600;
}}

.param-card h2 {{
    margin-top: 10px;
    font-size: 28px;
    color: {title_color};
    font-weight: 800;
}}

/* Result card */
.result-card {{
    background: {result_bg};
    border: 1px solid {border};
    border-radius: 25px;
    padding: 30px;
    text-align: center;
    box-shadow: 0 10px 28px rgba(0,0,0,0.14);
    margin-bottom: 20px;
}}

.result-card h2 {{
    font-size: 34px;
    color: {title_color};
    margin-bottom: 10px;
}}

.result-card p {{
    color: {sub_text};
    font-size: 18px;
}}

/* Buttons */
.stButton>button {{
    width: 100%;
    border: none;
    border-radius: 16px;
    padding: 14px 18px;
    font-size: 18px;
    font-weight: 700;
    color: white;
    background: linear-gradient(90deg, #2563eb, #06b6d4);
    box-shadow: 0 10px 24px rgba(37,99,235,0.35);
    transition: 0.3s ease;
}}

.stButton>button:hover {{
    transform: scale(1.02);
    background: linear-gradient(90deg, #1d4ed8, #0891b2);
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
}}

/* Footer */
.footer {{
    text-align: center;
    color: {sub_text};
    margin-top: 35px;
    font-size: 15px;
    padding-bottom: 10px;
}}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# RAIN ANIMATION HTML
# --------------------------------------------------
rain_html = '<div class="rain">'
for i in range(40):
    left = i * 2.5
    duration = 0.8 + (i % 5) * 0.2
    delay = (i % 7) * 0.3
    rain_html += f'<div class="drop" style="left:{left}%; animation-duration:{duration}s; animation-delay:{delay}s;"></div>'
rain_html += '</div>'

st.markdown(rain_html, unsafe_allow_html=True)

# --------------------------------------------------
# RISK FUNCTION
# --------------------------------------------------
def classify_risk(probability):
    pct = probability * 100
    if pct >= 70:
        return "HIGH", "🔴"
    elif pct >= 40:
        return "MODERATE", "🟡"
    else:
        return "LOW", "🟢"

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🌊 Flood AI")
st.sidebar.markdown("### Smart Disaster Prediction")
st.sidebar.info(
    "This system predicts flood probability using environmental data and a trained Random Forest ML model."
)

st.sidebar.markdown("### 📌 Project Features")
st.sidebar.markdown("""
- Flood risk prediction
- City-based analysis
- Environmental parameter cards
- Probability chart
- Light / Dark mode
- Hackathon-ready UI
""")

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🌊 AI-Based Flood Prediction & Alert System</h1>
    <p>
        A smart disaster risk prediction platform that uses Machine Learning to analyze
        rainfall, humidity, river level, wind speed, soil moisture, and flood history
        to estimate flood probability and provide actionable alerts.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------
st.markdown("""
<div class="glass-card">
    <h3>📌 Project Overview</h3>
    <p>
        This project is designed to support <b>early flood warning and disaster preparedness</b>.
        It uses a <b>Random Forest Regression model</b> trained on environmental data from Indian cities
        to estimate flood probability and classify the area into <b>LOW, MODERATE, or HIGH</b> flood risk.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOCATION SELECT
# --------------------------------------------------
st.markdown("## 📍 Select Location")
locations = sorted(df["Location"].tolist())
selected_location = st.selectbox("Choose a city from the dataset", locations)

row = df[df["Location"] == selected_location].iloc[0]

# --------------------------------------------------
# CITY OVERVIEW
# --------------------------------------------------
st.markdown("## 🏙 City Snapshot")
city_col1, city_col2, city_col3 = st.columns(3)

with city_col1:
    st.markdown(f"""
    <div class="param-card">
        <h4>📍 Selected City</h4>
        <h2>{selected_location}</h2>
    </div>
    """, unsafe_allow_html=True)

with city_col2:
    hist = "Yes" if row["FloodHistory"] == 1 else "No"
    st.markdown(f"""
    <div class="param-card">
        <h4>📚 Flood History</h4>
        <h2>{hist}</h2>
    </div>
    """, unsafe_allow_html=True)

with city_col3:
    st.markdown(f"""
    <div class="param-card">
        <h4>🌧 Rainfall Category</h4>
        <h2>{"High" if row["Rainfall"] > 150 else "Medium" if row["Rainfall"] > 80 else "Low"}</h2>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# ENVIRONMENTAL PARAMETERS
# --------------------------------------------------
st.markdown("## 📊 Environmental Parameters")

c1, c2, c3, c4 = st.columns(4)
c5, c6, c7 = st.columns(3)

with c1:
    st.markdown(f'<div class="param-card"><h4>🌧 Rainfall</h4><h2>{row["Rainfall"]} mm</h2></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="param-card"><h4>💧 Humidity</h4><h2>{row["Humidity"]}%</h2></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="param-card"><h4>🌡 Temperature</h4><h2>{row["Temperature"]} °C</h2></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="param-card"><h4>🌊 River Level</h4><h2>{row["RiverLevel"]} m</h2></div>', unsafe_allow_html=True)

with c5:
    st.markdown(f'<div class="param-card"><h4>💨 Wind Speed</h4><h2>{row["WindSpeed"]} km/h</h2></div>', unsafe_allow_html=True)
with c6:
    st.markdown(f'<div class="param-card"><h4>🌱 Soil Moisture</h4><h2>{row["SoilMoisture"]}%</h2></div>', unsafe_allow_html=True)
with c7:
    flood_hist = "Yes" if row["FloodHistory"] == 1 else "No"
    st.markdown(f'<div class="param-card"><h4>📚 Flood History</h4><h2>{flood_hist}</h2></div>', unsafe_allow_html=True)

# --------------------------------------------------
# PREDICTION BUTTON
# --------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)

if st.button("🚨 Predict Flood Risk"):
    features = pd.DataFrame([{
        "Rainfall": row["Rainfall"],
        "Humidity": row["Humidity"],
        "Temperature": row["Temperature"],
        "RiverLevel": row["RiverLevel"],
        "WindSpeed": row["WindSpeed"],
        "SoilMoisture": row["SoilMoisture"],
        "FloodHistory": row["FloodHistory"]
    }])

    probability = model.predict(features)[0]
    probability = max(0.0, min(1.0, probability))
    risk_level, icon = classify_risk(probability)

    # --------------------------------------------------
    # RESULT
    # --------------------------------------------------
    st.markdown("## 📢 Prediction Result")

    st.markdown(f"""
    <div class="result-card">
        <h2>{icon} {risk_level} FLOOD RISK</h2>
        <p><b>{selected_location}</b> has a predicted flood probability of <b>{probability * 100:.1f}%</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        st.metric("Flood Probability", f"{probability * 100:.1f}%")
    with m2:
        st.metric("Risk Level", f"{icon} {risk_level}")

    st.progress(int(probability * 100))

    # --------------------------------------------------
    # CHART
    # --------------------------------------------------
    st.markdown("## 📈 Probability Visualization")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability * 100,
        title={'text': "Flood Probability (%)"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "royalblue"},
            'steps': [
                {'range': [0, 40], 'color': "#86efac"},
                {'range': [40, 70], 'color': "#fde68a"},
                {'range': [70, 100], 'color': "#fca5a5"}
            ]
        }
    ))

    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

    # --------------------------------------------------
    # ALERT MESSAGE
    # --------------------------------------------------
    if risk_level == "HIGH":
        st.error(f"""
### ⚠️ FLOOD ALERT — IMMEDIATE ACTION REQUIRED
**{selected_location}** has a **{probability * 100:.1f}%** flood probability.

#### Recommended Actions:
- Evacuate low-lying areas immediately
- Avoid river banks and flooded roads
- Contact disaster management authorities
- Keep water, food, torch, and medicines ready
- Stay connected to official weather alerts
""")

    elif risk_level == "MODERATE":
        st.warning(f"""
### ⚠️ FLOOD WATCH — STAY ALERT
**{selected_location}** has a **{probability * 100:.1f}%** flood probability.

#### Recommended Actions:
- Monitor weather updates regularly
- Prepare an emergency kit
- Avoid unnecessary travel during heavy rain
- Stay alert for sudden water rise
- Keep mobile devices charged
""")

    else:
        st.success(f"""
### ✅ NO IMMEDIATE FLOOD THREAT
**{selected_location}** has only a **{probability * 100:.1f}%** flood probability.

#### Recommended Actions:
- Conditions are currently safe
- Continue monitoring weather updates
- Maintain drainage cleanliness
- Stay informed during heavy rainfall
""")

# --------------------------------------------------
# MODEL INFO
# --------------------------------------------------
st.markdown("## 🧠 Model Information")
st.markdown("""
<div class="glass-card">
    <h4>⚙ Machine Learning Model Used</h4>
    <p>
        This system uses a <b>Random Forest Regressor</b>, an ensemble learning model
        that combines multiple decision trees to improve prediction accuracy and reduce overfitting.
    </p>
    <ul>
        <li>✔ Handles environmental numerical data effectively</li>
        <li>✔ Produces stable predictions</li>
        <li>✔ Works well for flood probability estimation</li>
        <li>✔ Suitable for beginner-friendly AI projects</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<div class="footer">
    🌍 SDG 13: Climate Action | Built with Python, Machine Learning, Streamlit & Plotly
</div>
""", unsafe_allow_html=True)