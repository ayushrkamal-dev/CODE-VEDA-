import streamlit as st

def apply_custom_style():
    """Applies the professional 'Neon-Noir' SaaS UI."""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&display=swap');
        html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; color: #E2E8F0; }
        .main { background: radial-gradient(circle at top right, #1e293b, #0f172a); }
        
        /* Glassmorphism Card: Indigo-Dark theme */
        .info-card { 
            background: rgba(30, 41, 59, 0.98); 
            border: 1px solid rgba(56, 189, 248, 0.5); 
            border-radius: 24px; 
            padding: 2.5rem; 
            width: 100%; 
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5); 
        }
        
        /* High-Contrast White Title: No Cutting */
        .junction-title { 
            font-size: 2.4rem; 
            font-weight: 800; 
            color: #FFFFFF !important; 
            margin: 0; 
            line-height: 1.1; 
            word-wrap: break-word; 
            overflow-wrap: break-word; 
            display: block; 
        }
        
        .badge { padding: 8px 20px; border-radius: 9999px; font-size: 0.85rem; font-weight: 800; text-transform: uppercase; }
        .badge-critical { background: #991b1b; color: #fecaca; border: 1px solid #ef4444; }
        .badge-heavy { background: #78350f; color: #fef3c7; border: 1px solid #f59e0b; }
        .badge-stable { background: #065f46; color: #d1fae5; border: 1px solid #10b981; }
        
        .feature-tag { 
            background: rgba(56, 189, 248, 0.2); 
            color: #38BDF8; 
            padding: 6px 14px; 
            border-radius: 10px; 
            font-size: 0.8rem; 
            font-weight: 700; 
            border: 1px solid rgba(56, 189, 248, 0.5); 
            display: inline-block; 
            margin-top: 10px; 
            margin-right: 8px; 
        }
        .metric-label { color: #94A3B8; font-size: 1rem; margin-bottom: 6px; font-weight: 500; }
        .metric-value { color: #FFFFFF; font-size: 1.8rem; font-weight: 800; }
    </style>
    """, unsafe_allow_html=True)

def render_info_panel(name, data, ambulance_on, pedestrian_on):
    badge_class = f"badge-{data['status'].lower()}"
    html_content = f"""<div class="info-card">
<div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1.5rem; gap: 15px;">
<div class="junction-title">{name}</div>
<span class="badge {badge_class}">{data['status']}</span>
</div>
<div style="margin-bottom: 2rem;">
{"<span class='feature-tag'>🚑 Green Corridor Active</span>" if ambulance_on else ""}
{"<span class='feature-tag'>🚶 Pedestrian Priority</span>" if pedestrian_on else ""}
</div>
<div style="background: rgba(56, 189, 248, 0.08); padding: 18px; border-radius: 15px; color: #38BDF8; font-weight: 800; margin-bottom: 2.5rem; border: 1px dashed #38BDF8; text-align: center; font-size: 1.1rem;">
🎯 RECO: {data['action']}
</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 35px;">
<div><div class="metric-label">🚗 IR Count</div><div class="metric-value">{data['count']}</div></div>
<div><div class="metric-label">⏱️ Wait Time</div><div class="metric-value">{data['wait']}s</div></div>
<div><div class="metric-label">🌱 CO2 Saved</div><div class="metric-value">{data['co2']}kg</div></div>
<div><div class="metric-label">📉 Jam Index</div><div class="metric-value">{data['jam']}%</div></div>
</div>
</div>"""
    st.markdown(html_content, unsafe_allow_html=True)