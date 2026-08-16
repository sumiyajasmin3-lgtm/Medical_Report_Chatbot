import streamlit as st
import pdfplumber
import io
import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
from dotenv import load_dotenv

# -----------------------------
# LOAD ENVIRONMENT VARIABLES & CONFIG GEMINI
# -----------------------------
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
else:
    st.error("❌ GOOGLE_API_KEY not found in .env file. Please check your setup.")

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Medical Report Chatbot",
    page_icon="🩺",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------

st.title("🩺 Medical Report Chatbot")
st.write("Upload a medical report and ask questions about it.")

# -----------------------------
# LOAD SENTENCE TRANSFORMER
# -----------------------------

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


model = load_model()

# -----------------------------
# PDF UPLOADER
# -----------------------------

uploaded_file = st.file_uploader(
    "📄 Upload your medical report (PDF)",
    type=["pdf"]
)

# -----------------------------
# PROCESS PDF
# -----------------------------

if uploaded_file is not None:

    st.success("✅ PDF uploaded successfully!")

    try:

        # Read PDF
        pdf_bytes = io.BytesIO(
            uploaded_file.getvalue()
        )

        extracted_text = ""

        with pdfplumber.open(pdf_bytes) as pdf:

            for page in pdf.pages:

                text = page.extract_text()

                if text:
                    extracted_text += text + "\n"

        # -----------------------------
        # CHECK EXTRACTED TEXT
        # -----------------------------

        if extracted_text.strip():

            # -----------------------------
            # DISPLAY REPORT
            # -----------------------------

            st.subheader("📋 Extracted Medical Report")

            st.text_area(
                "Report Content",
                extracted_text,
                height=400
            )

            # -----------------------------
            # CREATE TEXT CHUNKS
            # -----------------------------

            lines = [
                line.strip()
                for line in extracted_text.splitlines()
                if line.strip()
            ]

            if len(lines) > 0:

                # -----------------------------
                # CREATE EMBEDDINGS
                # -----------------------------

                embeddings = model.encode(
                    lines,
                    convert_to_numpy=True
                )

                embeddings = np.asarray(
                    embeddings,
                    dtype="float32"
                )

                # -----------------------------
                # CREATE FAISS INDEX
                # -----------------------------

                dimension = embeddings.shape[1]  # Fixed dimension lookup

                index = faiss.IndexFlatL2(
                    dimension
                )

                index.add(embeddings)

                # -----------------------------
                # QUESTION SECTION
                # -----------------------------

                st.subheader("💬 Ask a Question")

                question = st.text_input(
                    "Enter your question about the medical report:"
                )

                if question:

                    # -----------------------------
                    # CONVERT QUESTION TO EMBEDDING
                    # -----------------------------

                    question_embedding = model.encode(
                        [question],
                        convert_to_numpy=True
                    )

                    question_embedding = np.asarray(
                        question_embedding,
                        dtype="float32"
                    )

                    # -----------------------------
                    # SEARCH FAISS
                    # -----------------------------

                    k = min(5, len(lines))

                    distances, indices = index.search(
                        question_embedding,
                        k
                    )

                    # -----------------------------
                    # COLLECT RELEVANT CONTEXT
                    # -----------------------------

                    context_chunks = []
                    for i in indices[0]:  # Fixed index array unpacking
                        if i < len(lines):
                            context_chunks.append(lines[i])

                    context_text = "\n".join(context_chunks)

                    # -----------------------------
                    # GENERATE ANSWER WITH GEMINI
                    # -----------------------------

                    st.subheader("🤖 Generated Answer")

                    if api_key and context_text.strip():
                        try:
                            llm_model = genai.GenerativeModel("gemini-3.7-flash")
                            
                            prompt = f"""
                            You are a helpful medical assistant. Use the following extracted context from a medical report to answer the user's question accurately.
                            If the answer cannot be found in the context, politely state that the report does not contain that information.
                            
                            Context:
                            {context_text}
                            
                            Question: {question}
                            Answer:
                            """
                            
                            with st.spinner("Generating answer..."):
                                response = llm_model.generate_content(prompt)
                                st.write(response.text)
                                
                        except Exception as gemini_err:
                            st.error(f"❌ Error generating answer from Gemini: {gemini_err}")
                    else:
                        st.warning("⚠️ Cannot generate answer because API key is missing or no context was extracted.")

                else:

                    st.info(
                        "💡 Enter a question above to search your medical report."
                    )

        else:

            st.warning(
                "⚠️ No readable text was found in this PDF."
            )

    except Exception as e:

        st.error(
            f"❌ Error reading PDF: {e}"
        )

# -----------------------------
# DISCLAIMER
# -----------------------------

st.divider()

st.caption(
    "⚠️ This chatbot only retrieves information from the uploaded report. "
    "It is not a substitute for professional medical advice."
)