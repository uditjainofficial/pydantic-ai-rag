import streamlit as st
import requests
from pathlib import Path

# 🔹 Path to assets folder (images for each rabbit)
ASSETS_PATH = Path(__file__).absolute().parents[1] / "assets"

# 🔹 Configure Streamlit page
st.set_page_config(page_title="RAGbit", page_icon="🐰", layout="centered")


def layout():
    # 🔹 Title and description (centered using HTML)
    st.markdown("<h1 style='text-align:center;'>🐰 RAGbit</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Ask anything about dwarf rabbits</p>", unsafe_allow_html=True)

    st.divider()

    # 🔹 Input box for user question
    text_input = st.text_input(
        "💬 Your question",
        placeholder="e.g. What is a Holland Lop?"
    )

    # 🔹 When user clicks button and input is not empty
    if st.button("🚀 Ask") and text_input.strip() != "":

        # 🔹 Show loading spinner while waiting for backend response
        with st.spinner("Thinking..."):
            try:
                # 🔹 Send POST request to FastAPI backend
                response = requests.post(
                    "http://127.0.0.1:8000/rag/query",
                    json={"prompt": text_input},
                    timeout=30  # Prevents infinite waiting
                )

            # 🔹 Handle timeout error (backend too slow)
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out (backend slow)")
                return

        # 🔹 Handle non-200 responses
        if response.status_code != 200:
            st.error("❌ API Error")
            return

        # 🔹 Parse JSON response from backend
        data = response.json()

        st.divider()

        # 🔹 Display generated answer
        st.markdown("### 🧠 Answer")
        st.success(data["answer"])

        # 🔹 Display source file path
        st.markdown("### 📄 Source")
        st.code(data["filepath"], language="bash")

        # 🔹 Try to display image corresponding to the rabbit
        image_path = ASSETS_PATH / f"{data['filename']}.png"
        if image_path.exists():
            st.image(image_path, caption=data["filename"])


# 🔹 Run the app
if __name__ == "__main__":
    layout()