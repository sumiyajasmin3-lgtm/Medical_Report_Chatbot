🩺 Medical Report Chatbot

An AI-powered medical report chatbot built using Python and Streamlit. This application allows users to upload medical reports in PDF format, extract their content, and ask questions to receive context-based answers using Google Gemini.

📌 Project Overview

Understanding medical reports can be challenging. This project provides a simple interactive interface where users can upload their medical reports and ask questions about the extracted information.

The application uses Sentence Transformers and FAISS to retrieve relevant information from the uploaded report and Google Gemini to generate responses.

✨ Features

- Upload medical reports in PDF format.
- Extract text from PDF files using pdfplumber.
- Display extracted report content.
- Generate text embeddings using Sentence Transformers.
- Retrieve relevant information using FAISS.
- Ask questions about uploaded medical reports.
- Generate context-based answers using Google Gemini.
- Simple and interactive Streamlit interface.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Streamlit| User interface
pdfplumber| PDF text extraction
Sentence Transformers| Text embeddings
FAISS| Similarity search
NumPy| Numerical operations
Google Gemini API| AI-generated responses
python-dotenv| Environment variable management

⚙️ How It Works

1. Upload a medical report in PDF format.
2. Extract text from the PDF using pdfplumber.
3. Convert the extracted lines into embeddings using the all-MiniLM-L6-v2 model.
4. Create a FAISS index to search for relevant information.
5. Enter a question related to the uploaded report.
6. Convert the question into an embedding.
7. Retrieve the five most relevant lines from the report.
8. Send the retrieved context and question to Google Gemini.
9. Display the generated answer in the Streamlit application.

📂 Project Structure

Medical_Report_Chatbot/
│
├── app.py
├── requirements.txt
├── .env
└── README.md

Note: This is an example structure. Adjust it to match your actual project files.

🚀 Installation and Setup

1. Clone the Repository

git clone https://github.com/sumiyajasmin3-lgtm/Medical_Report_Chatbot.git

2. Navigate to the Project Folder

cd Medical_Report_Chatbot

3. Install Dependencies

pip install -r requirements.txt

4. Configure the Gemini API Key

Create a ".env" file in the project folder and add:

GOOGLE_API_KEY=your_gemini_api_key

Replace "your_gemini_api_key" with your own API key.

5. Run the Application

streamlit run app.py

The application will open in your browser.

📦 Requirements

- streamlit
- pdfplumber
- numpy
- faiss-cpu
- sentence-transformers
- google-generativeai
- python-dotenv

⚠️ Disclaimer

This chatbot is designed to retrieve and explain information from uploaded medical reports. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical decisions.

👩‍💻 Author

Sumiya Jasmin

B.Tech – Computer Science and Engineering

GitHub: https://github.com/sumiyajasmin3-lgtm
