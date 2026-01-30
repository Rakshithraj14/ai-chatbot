import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="AI Knowledge Base Chatbot", layout="centered")
st.title("📚 AI Knowledge Base Chatbot")

st.markdown("Upload a PDF and ask questions based on its content.")

# File Upload
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with st.spinner("Uploading and indexing document..."):
        response = requests.post(
            f"{BACKEND_URL}/upload",
            files={"file": uploaded_file}
        )

    if response.status_code == 200:
        st.success("Document indexed successfully!")
    else:
        st.error("Upload failed")

st.divider()

# Chat
question = st.text_input("Ask a question")

if question:
    with st.spinner("Thinking..."):
        response = requests.post(
            f"{BACKEND_URL}/ask",
            params={"question": question}
        )

    if response.status_code == 200:
        st.markdown("### Answer")
        st.write(response.json()["answer"])
    else:
        st.error("Failed to get answer")
