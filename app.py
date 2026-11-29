import streamlit as st
import io
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))

from tender_analyzer import analyze_tender

st.set_page_config(
    page_title="TenderPilot AI",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ TenderPilot AI")
st.caption("Government Tender Analysis Assistant")

st.sidebar.title("TenderPilot AI")
menu = st.sidebar.radio(
    "Main Menu",
    ["Dashboard", "Upload & Analyze Tender", "Company Profile", "Reports"]
)

if menu == "Dashboard":
    st.header("Dashboard")
    st.info("Upload a tender PDF to start its analysis.")

elif menu == "Upload & Analyze Tender":
    st.header("Upload Tender PDF")

    uploaded_file = st.file_uploader(
        "Choose a tender PDF",
        type=["pdf"]
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("Analyze Tender", type="primary"):
            try:
                pdf_data = io.BytesIO(uploaded_file.getvalue())
                result = analyze_tender(pdf_data)

                st.subheader("Analysis Results")

                st.write("**Tender Title:**", result["tender_title"])
                st.metric("EMD Amount", "₹ " + result["emd_amount"])
                st.write(
                    "**Submission Date Candidates:**",
                    ", ".join(result["submission_deadline_candidates"])
                    if result["submission_deadline_candidates"]
                    else "Not found – manual review required"
                )
                st.write("**Category:**", result["category"])
                st.write("**Total PDF Pages:**", result["total_pages"])

                st.warning(
                    "Please verify dates, EMD and eligibility "
                    "against the original tender before making a bid decision."
                )

                with st.expander("View extracted PDF text"):
                    st.text(result["text"][:12000])

                st.download_button(
                    "Download Extracted Text",
                    data=result["text"],
                    file_name="tender_extracted_text.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"PDF analysis failed: {e}")

elif menu == "Company Profile":
    st.header("Company Profile")
    st.write("Enter your company details and work capabilities.")

    with st.form("company_profile_form"):
        company_name = st.text_input("Company Name")
        city = st.text_input("City")
        state = st.text_input("State")

        capabilities = st.multiselect(
            "Work Categories",
            ["Civil Construction", "Electrical Infrastructure", "Railway Work"]
        )

        civil_experience = st.number_input(
            "Civil Work Experience (Years)", min_value=0, step=1
        )
        electrical_experience = st.number_input(
            "Electrical Work Experience (Years)", min_value=0, step=1
        )
        railway_experience = st.number_input(
            "Railway Work Experience (Years)", min_value=0, step=1
        )

        submitted = st.form_submit_button("Save Company Profile")

    if submitted:
        st.session_state["company_profile"] = {
            "company_name": company_name,
            "city": city,
            "state": state,
            "capabilities": capabilities,
            "civil_experience": civil_experience,
            "electrical_experience": electrical_experience,
            "railway_experience": railway_experience
        }
        st.success("Company profile saved for this session!")

    if "company_profile" in st.session_state:
        st.subheader("Current Company Profile")
        st.json(st.session_state["company_profile"])

elif menu == "Reports":
    st.header("Tender Reports")
    st.info("Analysis reports will appear here.")
