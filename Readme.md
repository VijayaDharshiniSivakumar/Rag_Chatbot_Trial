📄 RAG AI Chatbot

This project demonstrates how to build a Retrieval Augmented Generation (RAG) based AI chatbot using only open-source tools.
The chatbot answers questions strictly from a given text file, ensuring controlled and responsible AI responses.

This project is suitable for:

College workshops

Hands-on AI sessions

Beginners learning LLMs and RAG

Educational demos

🚀 Features

🔍 Retrieval Augmented Generation (RAG)

📚 Knowledge-based chatbot (no internet answers)

🤖 Open-source LLM (no API keys)

💬 Simple Streamlit frontend

💯 Completely free & offline friendly

🧠 Teaches responsible AI behavior

🛠 Tech Stack

Python

LangChain

FAISS (Vector Database)

Sentence Transformers (Embeddings)

Hugging Face Transformers

Streamlit (Frontend UI)

📁 Project Structure
rag_chatbot/
│
├── app.py               # Streamlit frontend
├── rag_backend.py       # RAG logic & LLM
├── data/
│   └── About_Ai.txt     # Knowledge source
└── README.md
⚙️ Setup Instructions (VS Code)
1️⃣ Create virtual environment
python -m venv venv

Activate:

Windows

venv\Scripts\activate

Mac / Linux

source venv/bin/activate
2️⃣ Install dependencies (one by one)
pip install streamlit
pip install langchain
pip install langchain-community
pip install faiss-cpu
pip install sentence-transformers
pip install transformers
pip install huggingface-hub
pip install torch
3️⃣ Add knowledge file

Create a file:

data/About_Ai.txt

Add AI-related content (definitions, use cases, etc.).

4️⃣ Run the application
streamlit run app.py

Open in browser:

http://localhost:8501
🔄 How It Works

Text data is loaded from About_Ai.txt

Text is split into chunks

Chunks are converted into embeddings

FAISS retrieves relevant chunks

LLM generates answers using only retrieved context

Streamlit displays the response

🧪 Example Questions

What is Artificial Intelligence?

What is Machine Learning?

What are the types of AI?

Where is AI used in real life?

❌ Out-of-scope Questions (Expected output: I don’t know)

Who is the Prime Minister of India?

What is today’s weather?

🎓 Learning Outcomes

Understand how RAG works

Learn vector databases

Build a chatbot from scratch

Learn ethical & controlled AI design

Gain hands-on LLM experience