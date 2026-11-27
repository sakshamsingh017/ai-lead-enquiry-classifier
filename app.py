
import streamlit as st
import pandas as pd
import os
import sys
import random

sys.path.insert(0, os.path.dirname(__file__))

from src.database import (
    init_database,
    get_all_leads,
    get_stats,
    save_enquiry,
    save_lead,
    create_assignment,
    update_enquiry_status,
)
from src.router import process_lead
from seed_data import samples as demo_samples

st.set_page_config(
    page_title="AI Lead Classifier & Router",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1e3a5f;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        color: #64748b;
        font-size: 0.95rem;
        margin-bottom: 1.2rem;
    }
    .priority-high {
        color: #dc2626;
        font-weight: 700;
    }
    .priority-medium {
        color: #d97706;
        font-weight: 600;
    }
    .priority-low {
        color: #65a30d;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def setup_db():
    try:
        init_database()
        return True
    except Exception as e:
        st.error(f"Database setup error: {e}")
        return False


setup_db()


with st.sidebar:
    st.title("🎯 Lead Classifier")
    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "➕ New Enquiry", "📋 All Leads", "ℹ️ About"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.caption("Project 026 | Career Lab Consulting")
    st.caption("AI Lead Enquiry Classifier & Router")

    st.markdown("---")
    st.subheader("🧪 Demo Data")

    if st.button("Load 20 Demo Leads", use_container_width=True):
        if st.session_state.get("demo_loaded", False):
            st.warning("Demo leads already loaded in this session.")
        else:
            try:
                with st.spinner("Adding demo leads..."):
                    for s in demo_samples:
                        enquiry_id = save_enquiry(
                            s["text"], source="demo_seed_script"
                        )

                        update_enquiry_status(enquiry_id, "processing")

                        lead_data = {
                            "enquiry_id": enquiry_id,
                            "programme_interest": s["programme"],
                            "location": s["location"],
                            "urgency": s["urgency"],
                            "contact_intent": s["intent"],
                            "enquiry_type": s["intent"],
                            "priority": s["priority"],
                            "llm_category": s["intent"],
                            "llm_rationale": s["rationale"],
                            "suggested_owner": s["owner"],
                            "llm_model": "demo-data",
                            "confidence_score": round(
                                random.uniform(0.75, 0.95), 2
                            ),
                        }

                        lead_id = save_lead(lead_data)

                        update_enquiry_status(
                            enquiry_id, "classified"
                        )

                        create_assignment(
                            lead_id,
                            s["owner"],
                            s["rationale"]
                        )

                        update_enquiry_status(
                            enquiry_id, "assigned"
                        )

                st.session_state["demo_loaded"] = True
                st.success("Demo leads loaded successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Demo data loading failed: {e}")


# =========================
# DASHBOARD
# =========================

if page == "🏠 Dashboard":

    st.markdown(
        '<p class="main-header">AI Lead Enquiry Classifier</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="sub-header">Automatically classify & route student enquiries to the right team</p>',
        unsafe_allow_html=True
    )

    stats = get_stats()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Enquiries", stats.get("total_enquiries", 0))
    col2.metric("Total Leads", stats.get("total_leads", 0))
    col3.metric("High Priority", stats.get("high_priority", 0))
    col4.metric("Assigned", stats.get("assigned", 0))

    st.markdown("---")
    st.subheader("Recent Leads")

    leads = get_all_leads(limit=20)

    if leads:
        df = pd.DataFrame(leads)

        display_cols = [
            "lead_id",
            "programme_interest",
            "location",
            "urgency",
            "priority",
            "suggested_owner",
            "status",
            "created_at"
        ]

        available = [
            c for c in display_cols if c in df.columns
        ]

        st.dataframe(
            df[available],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No leads yet. Go to New Enquiry or load demo leads."
        )


# =========================
# NEW ENQUIRY
# =========================

elif page == "➕ New Enquiry":

    st.markdown(
        '<p class="main-header">Submit New Enquiry</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        "Paste or type a student enquiry below. "
        "The system will classify and route it automatically."
    )

    with st.form("enquiry_form", clear_on_submit=False):

        enquiry_text = st.text_area(
            "Enquiry Text *",
            height=140,
            placeholder="Example: Hi, I want to join Data Science course in Nagpur. Is there any batch starting this month?"
        )

        source = st.selectbox(
            "Source",
            ["web_form", "whatsapp", "email", "call", "walk_in"]
        )

        submitted = st.form_submit_button(
            "🚀 Classify & Route Lead",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not enquiry_text.strip():
            st.error("Please enter an enquiry text.")

        else:

            with st.spinner("Processing... (NLP + LLM Classification)"):

                result = process_lead(enquiry_text, source)

            if result["success"]:

                st.success(
                    "✅ Lead classified and assigned successfully!"
                )

                final = result["final"]

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.markdown("#### 📌 Classification")
                    st.write(f"**Category:** {final.get('category')}")
                    st.write(f"**Programme:** {final.get('programme')}")
                    st.write(f"**Intent:** {final.get('intent')}")

                with c2:
                    st.markdown("#### ⚡ Priority & Location")

                    priority = final.get("priority", "Medium")

                    st.markdown(f"**Priority:** {priority}")
                    st.write(f"**Location:** {final.get('location')}")
                    st.write(f"**Urgency:** {final.get('urgency')}")

                with c3:
                    st.markdown("#### 👤 Assignment")

                    st.write(
                        f"**Assigned To:** {final.get('assigned_to')}"
                    )

                    st.write(
                        f"**Confidence:** {final.get('confidence', 0):.0%}"
                    )

                    st.write(
                        f"**Model:** {final.get('model_used')}"
                    )

                st.markdown("---")

                st.markdown(
                    f"**Rationale:** {final.get('rationale')}"
                )

                with st.expander("🔍 Full Technical Details"):

                    st.json({
                        "enquiry_id": result["enquiry_id"],
                        "lead_id": result["lead_id"],
                        "assignment_id": result["assignment_id"],
                        "nlp_extraction": result["nlp"],
                        "llm_response": result["llm"]
                    })

            else:

                st.error(
                    f"❌ Error: {result.get('error', 'Unknown error')}"
                )


# =========================
# ALL LEADS
# =========================

elif page == "📋 All Leads":

    st.markdown(
        '<p class="main-header">All Leads</p>',
        unsafe_allow_html=True
    )

    leads = get_all_leads(limit=100)

    if not leads:

        st.info("No leads found yet.")

    else:

        df = pd.DataFrame(leads)

        col1, col2, col3 = st.columns(3)

        with col1:

            priorities = ["All"] + sorted(
                df["priority"].dropna().unique().tolist()
            )

            sel_priority = st.selectbox(
                "Filter Priority", priorities
            )

        with col2:

            programmes = ["All"] + sorted(
                df["programme_interest"].dropna().unique().tolist()
            )

            sel_prog = st.selectbox(
                "Filter Programme", programmes
            )

        with col3:

            statuses = ["All"] + sorted(
                df["status"].dropna().unique().tolist()
            )

            sel_status = st.selectbox(
                "Filter Status", statuses
            )

        filtered = df.copy()

        if sel_priority != "All":
            filtered = filtered[
                filtered["priority"] == sel_priority
            ]

        if sel_prog != "All":
            filtered = filtered[
                filtered["programme_interest"] == sel_prog
            ]

        if sel_status != "All":
            filtered = filtered[
                filtered["status"] == sel_status
            ]

        st.write(f"Showing **{len(filtered)}** leads")

        show_cols = [
            "lead_id",
            "programme_interest",
            "location",
            "urgency",
            "enquiry_type",
            "priority",
            "suggested_owner",
            "status",
            "created_at"
        ]

        available = [
            c for c in show_cols if c in filtered.columns
        ]

        st.dataframe(
            filtered[available],
            use_container_width=True,
            hide_index=True
        )

        csv = filtered.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download CSV",
            csv,
            "leads_export.csv",
            "text/csv"
        )


# =========================
# ABOUT
# =========================

elif page == "ℹ️ About":

    st.markdown(
        '<p class="main-header">About This Project</p>',
        unsafe_allow_html=True
    )

    st.markdown("""
    ### Project 026: AI Lead Enquiry Classifier & Router

    **Business Problem:**  
    Classify incoming student enquiries and route them to the correct sales / programme team.

    **Technology Stack:**

    - **Python** – Modular application with validation & exception handling
    - **NLP** – Entity extraction (programme, location, urgency, intent)
    - **LLM** – OpenAI GPT-4o-mini + rule-based fallback
    - **SQLite** – Persistent storage with proper relationships
    - **Streamlit** – Admin Dashboard

    **Default Location:** Nagpur
    """)

    st.markdown("---")

    st.subheader("Sample Enquiries to Test")

    samples = [
        "I want to join Data Science course in Nagpur. Batch kab start ho raha hai?",
        "Digital Marketing fees kitni hai? Aur koi demo class hai kya?",
        "Urgent: Full Stack Development admission chahiye this week in Nagpur.",
        "I am from Nagpur and interested in AI Machine Learning programme.",
        "Career guidance chahiye Business Analytics ke liye."
    ]

    for s in samples:
        st.code(s, language=None)
