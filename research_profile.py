# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 22:48:43 2026

@author: MulaudLP
"""
import streamlit as st
import os

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="Lufuno Mulaudzi – Research Profile",
    page_icon="👨🏾‍💻",
    layout="wide"
)

# ======================
# SIDEBAR
# ======================
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio(
    "Go to:",
    ["🏠 Home", "🔬 Research Areas", "📁 Projects", "📚 Publications", "📨 Contact"]
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "**Lufuno Mulaudzi**  \n"
    "Digitilisation Engineer & Researcher  \n"
    "Eskom"
)

# ======================
# HOME
# ======================
if page == "🏠 Home":
    col1, col2 = st.columns([2, 1])

    with col1:
        st.title("👨🏾‍💻 Lufuno Mulaudzi")
        st.subheader("Digitilisation Engineer & Researcher – Eskom")

        # Short Introduction (Option 2)
        st.markdown("### 👋 Short Introduction")
        st.markdown("""
        I am an engineer and researcher specialising in digitilisation, data analytics, and optimisation
        for power system and industrial applications. With hands-on experience in power plants and
        process engineering, I develop digital tools that translate complex data into actionable insights.
        """)

        st.markdown("### 🔎 Core Focus Areas")
        st.markdown("""
        - ⚡ Power Systems & Grid Analytics  
        - 🤖 AI & Data-Driven Engineering  
        - 🔄 Process & Operational Optimisation  
        - 📊 Digital Dashboards & Automation  
        """)

    with col2:
        st.markdown("### 🏢 Organisation")
        st.info("Eskom Holdings SOC Ltd")

        st.markdown("### 🧠 Role")
        st.success("Digitilisation Engineer")

# ======================
# RESEARCH AREAS
# ======================
elif page == "🔬 Research Areas":
    st.title("🔬 Research Areas")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 Digitilisation")
        st.write("""
        - Utility digital transformation  
        - Asset & process digitisation  
        - Automation frameworks  
        """)

        st.markdown("### ⚡ Power Systems")
        st.write("""
        - Grid stability & reliability  
        - Load forecasting  
        - Outage & performance analytics  
        """)

    with col2:
        st.markdown("### 🤖 AI in Engineering")
        st.write("""
        - Predictive maintenance  
        - Fault detection models  
        - ML-based optimisation  
        """)

        st.markdown("### 🔄 Process Optimisation")
        st.write("""
        - Operational efficiency  
        - Engineering workflows  
        - Decision-support tools  
        """)

# ======================
# PROJECTS
# ======================
elif page == "📁 Projects":
    st.title("📁 Selected Projects")

    with st.container():
        st.markdown("### ⚡ Smart Grid Analytics")
        st.write(
            "Real-time analytics for grid behaviour using operational data streams.")

    with st.container():
        st.markdown("### 📊 Asset Health Dashboard")
        st.write(
            "Interactive dashboards for monitoring transformer and plant asset health.")

    with st.container():
        st.markdown("### 🏭 Power Plant Data Digitisation")
        st.write(
            "Digitising legacy plant data into structured, analysis-ready datasets.")

    with st.container():
        st.markdown("### 🤖 AI Fault Detection Model")
        st.write(
            "Machine-learning system for early anomaly detection in critical equipment.")

# ======================
# PUBLICATIONS
# ======================
elif page == "📚 Publications":
    st.title("📚 Publications & Reports")

    st.markdown("""
    Upload research papers, technical reports, and publications.  
    **Accepted format:** PDF
    """)

    # Publications folder
    PUB_FOLDER = "publications"
    os.makedirs(PUB_FOLDER, exist_ok=True)

    # Upload
    uploaded_file = st.file_uploader(
        "📤 Upload a publication (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:
        file_path = os.path.join(PUB_FOLDER, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success(f"✅ '{uploaded_file.name}' uploaded successfully")

    st.markdown("---")
    st.subheader("📄 Available Publications")

    files = os.listdir(PUB_FOLDER)

    if files:
        for file in files:
            file_path = os.path.join(PUB_FOLDER, file)
            with open(file_path, "rb") as f:
                st.download_button(
                    label=f"⬇️ {file}",
                    data=f,
                    file_name=file,
                    mime="application/pdf"
                )
    else:
        st.info("No publications uploaded yet.")

# ======================
# CONTACT
# ======================
elif page == "📨 Contact":
    st.title("📨 Contact")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📧 Email")
        st.write("**lufuno.mulaudzi@eskom.co.za**")

    with col2:
        st.markdown("### 🏢 Organisation")
        st.write("**Eskom – Engineering & Digitilisation**")
