
import streamlit as st

st.set_page_config(
    page_title="TenderPilot AI",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ TenderPilot AI")
st.subheader("Smart Government Tender Automation Platform")

st.sidebar.title("TenderPilot AI")
menu = st.sidebar.radio(
    "Main Menu",
    [
        "Dashboard",
        "Upload Tender",
        "Company Profile",
        "Tender Analysis",
        "Document Checklist",
        "BOQ & Bid Preparation",
        "Reports"
    ]
)

if menu == "Dashboard":
    st.title("Dashboard")
    st.write("Welcome to TenderPilot AI")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tenders", "0")
    col2.metric("Eligible Tenders", "0")
    col3.metric("Bids Prepared", "0")
    st.info("Upload a tender PDF to begin.")

elif menu == "Upload Tender":
    st.title("Upload New Tender")
    uploaded_file = st.file_uploader(
        "Select Tender PDF",
        type=["pdf"]
    )
    if uploaded_file:
        st.success("Tender PDF uploaded successfully!")
        st.write("File Name:", uploaded_file.name)

elif menu == "Company Profile":
    st.title("Company Profile")
    st.text_input("Company Name")
    st.text_input("GST Number")
    st.text_input("PAN Number")
    st.text_input("Company Registration Number")
    st.text_area("Civil Work Experience")
    st.text_area("Electrical Work Experience")
    st.text_area("Railway Work Experience")
    st.button("Save Company Profile")

elif menu == "Tender Analysis":
    st.title("AI Tender Analysis")
    st.info("Tender analysis module will be connected here.")

elif menu == "Document Checklist":
    st.title("Required Document Checklist")
    st.info("Automatic document checklist will be connected here.")

elif menu == "BOQ & Bid Preparation":
    st.title("BOQ & Bid Preparation")
    st.info("BOQ automation will be connected here.")

elif menu == "Reports":
    st.title("Tender Reports")
    st.info("Tender reports will appear here.")
