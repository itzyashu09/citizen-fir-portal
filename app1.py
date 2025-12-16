# =========================================================
# Citizen FIR Portal (Demo)
# Python + Streamlit
# Experiential Learning Project
# =========================================================

import streamlit as st
from datetime import datetime
import uuid

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Citizen FIR Portal",
    page_icon="⚖️",
    layout="wide"
)

# ----------------- SESSION STATE -----------------
if "firs" not in st.session_state:
    st.session_state.firs = {}

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

# ----------------- CUSTOM CSS -----------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background-color: #0f172a;
}
h1, h2, h3, h4, h5, h6, p, label {
    color: #e5e7eb !important;
}
.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}
.card {
    background-color: #020617;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.4);
}
hr {
    border: 1px solid #1e293b;
}
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "File FIR", "Track FIR", "Admin Login"]
)

# =========================================================
# HOME PAGE
# =========================================================
if page == "Home":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("⚖️ Citizen FIR Portal (Demo)")
    st.write("""
    This is a **demo web application** developed as part of the  
    **Experiential Learning (EL) Project – Fundamentals of Indian Constitution**.

    The portal allows citizens to:
    - File FIR complaints digitally  
    - Track FIR status transparently  
    - Enable admin/police authorities to manage FIRs  

    **Constitutional Relevance:**
    - Article 14 – Right to Equality  
    - Article 21 – Right to Life and Personal Liberty  
    - Article 39A – Access to Justice  

    ⚠️ *This project is for academic purposes only and is not connected to any real police system.*
    """)
    st.markdown("---")
    st.subheader("👨‍💻 Group Members")
    st.write("- Yashwanth K\n- Rohan J\n- Yash Raj\n- Shiv")
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# FILE FIR PAGE
# =========================================================
elif page == "File FIR":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📝 File a New FIR")

    with st.form("fir_form"):
        name = st.text_input("Full Name")
        contact = st.text_input("Contact Number / Email")
        address = st.text_area("Address")
        crime_type = st.selectbox(
            "Type of Incident",
            ["Theft", "Assault", "Accident", "Cyber Crime", "Harassment", "Other"]
        )
        description = st.text_area("Incident Description")
        submit = st.form_submit_button("Submit FIR")

    if submit:
        if name and contact and description:
            fir_id = "FIR-" + uuid.uuid4().hex[:8].upper()
            st.session_state.firs[fir_id] = {
                "name": name,
                "contact": contact,
                "address": address,
                "crime_type": crime_type,
                "description": description,
                "status": "Submitted",
                "notes": "FIR successfully registered.",
                "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }
            st.success(f"✅ FIR Submitted Successfully!")
            st.info(f"📄 Your FIR ID: **{fir_id}**")
        else:
            st.error("❌ Please fill all required fields.")

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# TRACK FIR PAGE
# =========================================================
elif page == "Track FIR":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🔍 Track FIR Status")

    fir_id = st.text_input("Enter FIR ID")
    if st.button("Check Status"):
        if fir_id in st.session_state.firs:
            fir = st.session_state.firs[fir_id]
            st.success("✅ FIR Found")
            st.write(f"**Name:** {fir['name']}")
            st.write(f"**Crime Type:** {fir['crime_type']}")
            st.write(f"**Status:** {fir['status']}")
            st.write(f"**Admin Notes:** {fir['notes']}")
            st.write(f"**Last Updated:** {fir['time']}")
        else:
            st.error("❌ Invalid FIR ID")

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# ADMIN LOGIN PAGE
# =========================================================
elif page == "Admin Login":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🔐 Admin / Police Login")

    if not st.session_state.admin_logged_in:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == "admin" and password == "admin123":
                st.session_state.admin_logged_in = True
                st.success("✅ Login Successful")
            else:
                st.error("❌ Invalid credentials")
    else:
        st.success("Logged in as Admin")

        st.subheader("📂 FIR Management Dashboard")

        if not st.session_state.firs:
            st.info("No FIRs available.")
        else:
            for fid, fir in st.session_state.firs.items():
                with st.expander(fid):
                    st.write(f"**Citizen Name:** {fir['name']}")
                    st.write(f"**Crime Type:** {fir['crime_type']}")
                    status = st.selectbox(
                        "Update Status",
                        ["Submitted", "Under Investigation", "Resolved", "Closed"],
                        index=["Submitted", "Under Investigation",
                               "Resolved", "Closed"].index(fir["status"]),
                        key=fid
                    )
                    notes = st.text_area(
                        "Admin Notes", fir["notes"], key=f"{fid}_notes")
                    if st.button("Update FIR", key=f"{fid}_btn"):
                        fir["status"] = status
                        fir["notes"] = notes
                        fir["time"] = datetime.now().strftime(
                            "%d-%m-%Y %H:%M:%S")
                        st.success("✅ FIR Updated Successfully")

        if st.button("Logout"):
            st.session_state.admin_logged_in = False

    st.markdown("</div>", unsafe_allow_html=True)
