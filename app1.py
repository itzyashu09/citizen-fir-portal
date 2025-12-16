# =========================================================
# Citizen FIR Portal (Demo) with JSON Persistence
# Python + Streamlit
# =========================================================

import streamlit as st
from datetime import datetime
import uuid
import json
import os

DATA_FILE = "firs.json"

# ----------------- LOAD / SAVE FUNCTIONS -----------------
def load_firs():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_firs(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Citizen FIR Portal",
    page_icon="⚖️",
    layout="wide"
)

# ----------------- LOAD DATA -----------------
firs = load_firs()

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

# ----------------- SIDEBAR -----------------
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to", ["Home", "File FIR", "Track FIR", "Admin Login"])

# =========================================================
# HOME
# =========================================================
if page == "Home":
    st.title("⚖️ Citizen FIR Portal (Demo)")
    st.write("""
    A demo FIR filing and tracking system developed as part of an
    **Experiential Learning (EL) Project**.

    ⚠️ This is for educational use only and not connected to real police systems.
    """)
    st.subheader("👨‍💻 Group Members")
    st.write("- Yashwanth K\n- Rohan J\n- Yash Raj\n- Shiv")

# =========================================================
# FILE FIR
# =========================================================
elif page == "File FIR":
    st.header("📝 File a New FIR")

    with st.form("fir_form"):
        name = st.text_input("Full Name")
        contact = st.text_input("Contact Number / Email")
        address = st.text_area("Address")
        crime_type = st.selectbox(
            "Incident Type",
            ["Theft", "Assault", "Accident", "Cyber Crime", "Harassment", "Other"]
        )
        description = st.text_area("Incident Description")
        submit = st.form_submit_button("Submit FIR")

    if submit:
        if name and contact and description:
            fir_id = "FIR-" + uuid.uuid4().hex[:8].upper()
            firs[fir_id] = {
                "name": name,
                "contact": contact,
                "address": address,
                "crime_type": crime_type,
                "description": description,
                "status": "Submitted",
                "notes": "FIR registered successfully.",
                "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }
            save_firs(firs)
            st.success("✅ FIR Submitted Successfully")
            st.info(f"📄 Your FIR ID: **{fir_id}**")
        else:
            st.error("❌ Please fill all required fields")

# =========================================================
# TRACK FIR
# =========================================================
elif page == "Track FIR":
    st.header("🔍 Track FIR Status")

    fir_id = st.text_input("Enter FIR ID")
    if st.button("Check Status"):
        firs = load_firs()
        if fir_id in firs:
            fir = firs[fir_id]
            st.success("✅ FIR Found")
            st.write(f"**Name:** {fir['name']}")
            st.write(f"**Crime Type:** {fir['crime_type']}")
            st.write(f"**Status:** {fir['status']}")
            st.write(f"**Admin Notes:** {fir['notes']}")
            st.write(f"**Last Updated:** {fir['time']}")
        else:
            st.error("❌ Invalid FIR ID")

# =========================================================
# ADMIN LOGIN & DASHBOARD
# =========================================================
elif page == "Admin Login":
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
        firs = load_firs()

        if not firs:
            st.info("No FIRs available.")
        else:
            for fid, fir in firs.items():
                with st.expander(fid):
                    status = st.selectbox(
                        "Update Status",
                        ["Submitted", "Under Investigation", "Resolved", "Closed"],
                        index=["Submitted", "Under Investigation", "Resolved", "Closed"].index(fir["status"]),
                        key=fid
                    )
                    notes = st.text_area("Admin Notes", fir["notes"], key=f"{fid}_notes")

                    if st.button("Update FIR", key=f"{fid}_btn"):
                        firs[fid]["status"] = status
                        firs[fid]["notes"] = notes
                        firs[fid]["time"] = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                        save_firs(firs)
                        st.success("✅ FIR Updated Successfully")

        if st.button("Logout"):
            st.session_state.admin_logged_in = False
