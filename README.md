# 🩺 Medical Report Chatbot

A Streamlit-based Medical Report Chatbot that allows users to upload a medical report in PDF format and ask questions about the information contained in the report.

The application extracts text from the uploaded PDF, creates embeddings using Sentence Transformers, searches for relevant information using FAISS, and generates answers using the Google Gemini API.

## 🚀 Features

- 📄 Upload medical reports in PDF format
- 🔍 Extract text from PDF medical reports
- 🧠 Generate text embeddings using Sentence Transformers
- ⚡ Use FAISS for similarity search
- 🤖 Generate answers using Google Gemini API
- 💬 Ask questions about the uploaded medical report
- 🛡️ Provides a medical disclaimer

## 🛠️ Technologies Used

- Python
- Streamlit
- pdfplumber
- NumPy
- FAISS
- Sentence Transformers
- Google Gemini API
- python-dotenv

## 📂 Project Structure

```text
Medical_Report_Chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
