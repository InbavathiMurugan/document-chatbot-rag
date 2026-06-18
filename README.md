# 📄 Enterprise Document Chatbot using RAG (Retrieval-Augmented Generation)

An Enterprise Document Chatbot that allows users to upload PDF documents and ask questions in natural language. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generates accurate responses using Google's Gemini LLM.


## 🚀 Features

* 📄 Upload PDF documents
* 🔍 Extract and process document content
* ✂️ Intelligent text chunking
* 🧠 Generate embeddings using Sentence Transformers
* 📚 Store embeddings in FAISS Vector Database
* 🔎 Semantic search and document retrieval
* 🤖 Generate answers using Gemini API
* 🎨 Simple and interactive Streamlit interface
* 🏢 Enterprise-ready project structure


## 🏗️ Project Architecture

Upload PDF
      ↓
Load PDF
      ↓
Split into Chunks
      ↓
Generate Embeddings
      ↓
Store in FAISS
      ↓
Ask Question
      ↓
Retrieve Relevant Chunks
      ↓
Generate Response using Gemini
      ↓
Display Answer


## 📂 Project Structure

document-chatbot-rag/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
├── .gitignore
│
├── data/
│   └── sample_docs/
│       ├── HR_Policy.pdf
│       ├── Leave_Policy.pdf
│       └── Employee_Handbook.pdf
│
├── vector_store/
│   └── faiss_index/
│
├── src/
│   ├── config.py
│   ├── document_loader.py
│   ├── text_chunker.py
│   ├── embeddings.py
│   ├── vector_database.py
│   ├── retriever.py
│   ├── prompt_template.py
│   ├── rag_pipeline.py
│   └── utils.py
│
├── uploads/
│   └── uploaded_pdfs/
│
└── assets/
    └── architecture.png

## 🛠️ Technologies Used

* Python
* Streamlit
* LangChain
* Google Gemini API
* FAISS Vector Database
* Sentence Transformers
* PyPDF
* Python Dotenv
* Retrieval-Augmented Generation (RAG)


## ⚙️ Installation

### 1. Clone Repository

git clone https://github.com/your-username/enterprise-document-chatbot-rag.git
cd enterprise-document-chatbot-rag


### 2. Create Virtual Environment

#### Windows

python -m venv venv
venv\Scripts\activate

#### PowerShell

.\venv\Scripts\Activate.ps1


### 3. Install Dependencies

pip install -r requirements.txt


## 📦 Requirements

streamlit
langchain
langchain-community
langchain-google-genai
faiss-cpu
sentence-transformers
pypdf
PyPDF2
python-dotenv
tiktoken


## 🔑 Environment Variables

Create a `.env` file in the project root.

GOOGLE_API_KEY=your_gemini_api_key

Generate your API key from Google AI Studio and paste it into the `.env` file.


## ▶️ Run the Application

streamlit run app.py

The application will run at:

http://localhost:8501


## 📋 How It Works

### Step 1

Upload a PDF document.

### Step 2

The PDF is loaded and text is extracted.

### Step 3

The extracted text is divided into smaller chunks.

### Step 4

Embeddings are generated using:
sentence-transformers/all-MiniLM-L6-v2

### Step 5

Embeddings are stored in FAISS.

### Step 6

The user's question is converted into embeddings and matched against the vector database.

### Step 7

Relevant chunks are retrieved and sent to Gemini.

### Step 8

Gemini generates a contextual answer based only on the uploaded document.

## 💻 Example

### Uploaded Document

HR_Policy.pdf

### Question

How many annual leaves are allowed?

### Response

Employees are entitled to 20 annual leave days according to the HR Policy document.


## 🧠 Core Concepts Demonstrated

* Large Language Models (LLMs)
* Retrieval-Augmented Generation (RAG)
* Embeddings and Semantic Search
* Vector Databases
* Prompt Engineering
* Document Question Answering
* Enterprise AI Architecture


## 📈 Future Enhancements (Version 2)

* ✅ Multiple PDF Upload
* ✅ Chat Memory
* ✅ Conversational RAG
* ✅ Source Citations (Page Number + File Name)
* ✅ Hybrid Search (Keyword + Vector Search)
* ✅ FastAPI Backend
* ✅ Docker Deployment
* ✅ Authentication and User Sessions
* ✅ Conversation History Storage
* ✅ Production Logging and Monitoring


## 🎯 Skills Demonstrated

* Python
* Generative AI
* LangChain
* Gemini API Integration
* Retrieval-Augmented Generation (RAG)
* Vector Databases (FAISS)
* Embeddings and Semantic Search
* Prompt Engineering
* Document Processing
* Streamlit Development
* Enterprise Project Architecture


## 👨‍💻 Author

**Inbavathi Murugan**

B.Tech – Artificial Intelligence and Data Science

Passionate about Generative AI, Large Language Models, and building real-world AI applications.
