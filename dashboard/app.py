# dashboard/app.py
import sys
import os
 
# Fix module imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
 
import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from modules.database import RetailDatabase
import anthropic

# Page config
st.set_page_config(
    page_title="🏪 Retail Analytics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .metric-value {
        font-size: 32px;
        font-weight: bold;
    }
    .metric-label {
        font-size: 14px;
        opacity: 0.9;
    }
    </style>
""", unsafe_allow_html=True)

# ============ SIDEBAR - AI CHATBOT ============
st.sidebar.title("🤖 AI Customer Assistant")
st.sidebar.markdown("---")

# Initialize Anthropic client
anthropic_client = anthropic.Anthropic()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.sidebar:
        if message["role"] == "user":
            st.chat_message("user").write(message["content"])
        else:
            st.chat_message("assistant").write(message["content"])

# Chat input
user_input = st.sidebar.chat_input("Savol beringiz...", key="chat_input")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    with st.sidebar:
        st.chat_message("user").write(user_input)
    
    # Get Claude response
    try:
        response = anthropic_client.messages.create(
            model="claude-opus-4-6",
            max_tokens=500,
            system="Siz retail analytics platform-ning AI assistant-i. Mijozlar haqida, statistika haqida va biznes analitikasi haqida savollar javob bering. Javoblar qisqa, aniq va foydali bo'lsin. Uzbekcha suhbat qiling.",
            messages=st.session_state.messages
        )
        
        assistant_message = response.content[0].text
        st.session_state.messages.append({"role": "assistant", "content": assistant_message})
        
        with st.sidebar:
            st.chat_message("assistant").write(assistant_message)
    except Exception as e:
        st.sidebar.error(f"❌ Chat error: {e}")

# ============ MAIN CONTENT ============
st.title("🏪 Retail Analytics Platform")
st.markdown("Real-time customer detection va business analytics")

# Initialize database
db = RetailDatabase()

# ============ HEADER METRICS ============
col1, col2, col3, col4 = st.columns(4)

stats = db.get_stats(hours=24)

with col1:
    st.metric(
        "📊 Total Detections",
        f"{stats['total_detections']:,}",
        delta="24 hours"
    )

with col2:
    st.metric(
        "👥 Avg Customers",
        f"{stats['avg_customers']:.1f}",
        delta="Per frame"
    )

with col3:
    st.metric(
        "📈 Peak Customers",
        stats['max_customers'],
        delta="Max recorded"
    )

with col4:
    st.metric(
        "🎯 Avg Confidence",
        f"{stats['avg_confidence']:.1%}",
        delta="Detection accuracy"
    )

st.markdown("---")

# ============ TIME RANGE SELECTOR ============
col1, col2, col3 = st.columns(3)

with col1:
    time_range = st.selectbox(
        "📅 Time Range",
        ["Last 1 Hour", "Last 6 Hours", "Last 24 Hours", "Last 7 Days"]
    )

time_mapping = {
    "Last 1 Hour": 1,
    "Last 6 Hours": 6,
    "Last 24 Hours": 24,
    "Last 7 Days": 168
}

hours = time_mapping[time_range]
stats_filtered = db.get_stats(hours=hours)

# ============ CHARTS ============
st.subheader("📊 Analytics & Charts")

col1, col2 = st.columns(2)

# Get data for charts
detections = db.get_latest_detections(limit=200)

if detections:
    df = pd.DataFrame(detections, columns=[
        'ID', 'Timestamp', 'Customer Count', 'Confidence', 'Frame Data', 'Location'
    ])
    
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    df = df.sort_values('Timestamp')
    
    # Chart 1: Customer Count Over Time
    with col1:
        st.subheader("👥 Customer Count Over Time")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df['Timestamp'],
            y=df['Customer Count'],
            mode='lines+markers',
            name='Customer Count',
            line=dict(color='#667eea', width=2),
            marker=dict(size=4)
        ))
        fig.update_layout(
            height=400,
            hovermode='x unified',
            plot_bgcolor='rgba(240,240,240,0.5)',
            xaxis_title="Time",
            yaxis_title="Number of Customers"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Chart 2: Confidence Distribution
    with col2:
        st.subheader("🎯 Detection Confidence Distribution")
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=df['Confidence'],
            nbinsx=20,
            name='Confidence',
            marker=dict(color='#764ba2')
        ))
        fig.update_layout(
            height=400,
            plot_bgcolor='rgba(240,240,240,0.5)',
            xaxis_title="Confidence Score",
            yaxis_title="Frequency"
        )
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ============ DETAILED DATA TABLE ============
st.subheader("📋 Recent Detection Data")

if detections:
    display_df = pd.DataFrame(detections[:50], columns=[
        'ID', 'Timestamp', 'Customer Count', 'Confidence', 'Frame Data', 'Location'
    ])
    
    display_df['Timestamp'] = pd.to_datetime(display_df['Timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
    display_df['Confidence'] = display_df['Confidence'].apply(lambda x: f"{x:.1%}")
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)
else:
    st.info("📭 No data yet. Start main.py to collect data.")

st.markdown("---")

# ============ STATISTICS SUMMARY ============
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📊 Statistics")
    st.write(f"""
    **Time Range:** {time_range}
    
    **Total Detections:** {stats_filtered['total_detections']:,}
    
    **Average Customers:** {stats_filtered['avg_customers']:.2f}
    
    **Max Customers:** {stats_filtered['max_customers']}
    """)

with col2:
    st.subheader("🎯 Accuracy Metrics")
    st.write(f"""
    **Avg Confidence:** {stats_filtered['avg_confidence']:.1%}
    
    **Detection Rate:** {len(detections)} frames analyzed
    
    **Avg Confidence Score:** {stats_filtered['avg_confidence']:.3f}
    """)

with col3:
    st.subheader("⏱️ Performance")
    st.write(f"""
    **Model:** YOLOv8 Nano
    
    **Processing Speed:** Real-time
    
    **Platform:** YouTube Live
    """)

st.markdown("---")

# ============ EXPORT OPTIONS ============
st.subheader("📥 Data Export")

col1, col2 = st.columns(2)

with col1:
    if st.button("📊 Export to CSV"):
        filepath = db.export_csv()
        st.success(f"✅ Data exported to {filepath}")

with col2:
    if st.button("🔄 Refresh Data"):
        st.rerun()

st.markdown("---")

# ============ FOOTER ============
st.markdown("""
---
**🏪 Retail Analytics Platform v1.0**

Powered by:
- 🤖 YOLOv8 (Object Detection)
- 📊 Streamlit (Dashboard)
- 💾 SQLite (Database)
- 🎥 YouTube Live Streaming
""")