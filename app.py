import streamlit as st
import pandas as pd
import numpy as np
import time

# Page Configuration
st.set_page_config(
    page_title="CyberNexus | Command Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Aesthetics
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'JetBrains+Mono', monospace;
        color: #00ff41;
    }
    
    .main {
        background-color: #0d0d0d;
    }
    
    .stMetric {
        background: rgba(0, 255, 65, 0.05);
        padding: 20px;
        border-radius: 10px;
        border: 1px solid rgba(0, 255, 65, 0.2);
        box-shadow: 0 0 15px rgba(0, 255, 65, 0.1);
    }
    
    h1, h2, h3 {
        color: #00ff41 !important;
        text-shadow: 0 0 10px rgba(0, 255, 65, 0.5);
    }
    
    .stButton>button {
        background-color: transparent;
        color: #00ff41;
        border: 1px solid #00ff41;
        border-radius: 5px;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background-color: #00ff41;
        color: #0d0d0d;
        box-shadow: 0 0 20px #00ff41;
    }

    /* Glitch effect placeholder */
    .glitch {
        position: relative;
        font-size: 2rem;
        font-weight: bold;
        text-transform: uppercase;
        color: #00ff41;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/wired/128/00ff41/shield.png", width=100)
    st.title("System Status")
    st.info("Connected to Neural Net: Alpha-7")
    st.success("Security Clearance: OMEGA")
    
    st.divider()
    
    if st.button("Initiate System Scan"):
        with st.status("Scanning Neural Networks...", expanded=True) as status:
            st.write("Checking encrypted nodes...")
            time.sleep(1)
            st.write("Bypassing firewall protocols...")
            time.sleep(1)
            st.write("Analyzing packet flow...")
            time.sleep(1)
            status.update(label="Scan Complete: 0 Threats Found", state="complete", expanded=False)

# Main Dashboard
st.markdown("<h1 class='glitch'>CYBER-NEXUS COMMAND CENTER</h1>", unsafe_allow_html=True)
st.write("---")

# Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Node Uptime", "99.98%", "0.01%")
col2.metric("Neural Sync", "842 ms", "-12ms")
col3.metric("Entropy Level", "42.1 bit", "0.5")
col4.metric("Threat Matrix", "Inactive", "Normal", delta_color="normal")

# Layout Splits
left_col, right_col = st.columns([2, 1])

with left_col:
    st.subheader("🌐 Global Network Traffic")
    # Generate some dummy data
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['Inbound', 'Outbound', 'Neural']
    )
    st.area_chart(chart_data, color=["#00ff41", "#008f11", "#003b07"])

    st.subheader("📜 Recent Log Entries")
    logs = [
        {"timestamp": "09:42:11", "event": "Kernel module 'SHADOW' loaded", "status": "OK"},
        {"timestamp": "09:40:05", "event": "Unauthorized handshake detected: 192.168.1.104", "status": "BLOCKED"},
        {"timestamp": "09:38:52", "event": "Syncing with secondary orbital relay", "status": "OK"},
        {"timestamp": "09:35:12", "event": "Protocol update: AES-1024 enabled", "status": "OK"},
    ]
    st.table(logs)

with right_col:
    st.subheader("⚡ Control Panel")
    mode = st.radio("System Mode", ["Stealth", "Passive", "Aggressive"])
    st.slider("Power Distribution", 0, 100, 75)
    st.checkbox("Enable Neural Link")
    
    if st.button("OVERRIDE"):
        st.warning("Manual Override sequence initiated...")
        progress = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)
        st.error("Access Denied: Level 10 Clearance Required")

st.markdown("---")
st.caption("Secure Link Est. 2026.5.12 | User: Antigravity-Assistant")