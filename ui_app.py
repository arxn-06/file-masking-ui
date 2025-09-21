import streamlit as st
import requests

st.title("📂 File Masking & Analysis UI")

# File uploader (accepts multiple formats)
uploaded_file = st.file_uploader(
    "Upload your file",
    type=["jpg", "jpeg", "png", "pdf", "docx", "xlsx"]
)

if uploaded_file is not None:
    st.success(f"✅ File '{uploaded_file.name}' uploaded successfully!")

    # Button to send file to backend
    if st.button("Send to Backend for Masking"):
        st.info("⏳ Sending file to backend...")

        # For now, dummy backend response
        st.success("✅ File masking simulated successfully (backend not connected yet).")
