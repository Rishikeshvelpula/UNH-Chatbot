# Spring2025-Team-Velocity 

# UNHM Advising Chatbot for Orientation and Course Catalog (M.S IT and Cybersecurity)

## OverView
This chatbot is specifically designed to assist students at the University of New Hampshire (UNH) by dynamically retrieving information related to the new M.S. Cybersecurity Engineering and M.S. Information Technology catalog and Orientation details for international Students. It leverages Retrieval-Augmented Generation (RAG) techniques and integrates Flask, LangChain, and OpenAI's GPT-4 Turbo to provide context-aware, conversational responses based on content extracted from PDF documents.

## Technology Stack 
- **Python 3.8+**
- **HTML**
- **LangChain**
- **Chroma**
- **OpenAI GPT-4 Turbo**
- **pdfplumber**

## System Architecture
- **Web Interface**: Allows user interaction with the chatbot through a browser.

- **Flask Server (chatbot.py)**: Backend server managing requests, responses, and user interactions.

- **Static Assets & HTML Templates**: Provide the visual presentation and static content of the chatbot interface.

- **Query Processing (LangChain)**: Handles query validation, caching, and retrieval logic.

- **Chroma Database (db/chroma.sqlite3)**: Stores text embeddings from PDFs for semantic similarity retrieval.

- **PDF Parsing (pdfplumber)**: Extracts textual content from PDF documents in the data/ folder.

- **OpenAI GPT-4 Turbo**: Generates conversational and contextually accurate responses based on retrieved data.

- **Caching & Memory (chat_history.json, conversation_memory.json)**: Stores recent interactions and responses to enhance conversational continuity and performance.

## Project Directory
<pre>
PROJECT_CHATBOT
├── .vscode/
|   ├── settings.json
├── Spring2025-Team-Velocity/
│   ├── __pycache__/
│   ├── automated_testing/
│   │   ├── evaluation_results.json
│   │   ├── README.md
│   │   ├── test_rag.py
│   │   └── updated_test_cases.json
│   ├── data/
│   │   ├── CIM-updated.pdf
│   │   ├── Information-updated.pdf
│   │   ├── information.pdf
│   │   └── ORIENTATION.pdf
│   ├── db/
│   │   ├── d2d33a5a-c270-4d41-ba08-597d.../
│   │   └── chroma.sqlite3
│   ├── static/
│   │   ├── architecture.png
│   │   ├── logo1.jpeg
│   │   └── logo3.png
│   ├── templates/
│   │   └── index.html
│   ├── testing/
│   │   ├── automated_testing.py
│   │   ├── test_data.json
│   │   └── test_results.json
│   ├── venv/
│   │   ├── Include/
│   │   ├── Lib/
│   │   ├── Scripts/
│   │   ├── share/
│   │   └── pyvenv.cfg
│   ├── chat_history.json
│   ├── chatbot.py
│   ├── conversation_memory.json
│   ├── README.md
│   ├── requirements.txt
│   └── test_chatbot.py
</pre>



## Simple Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/UNHM-TEAM-PROJECT/Spring2025-Team-Velocity.git TeamVelocity
   ```
   ```bash
   cd TeamVelocity
   ```
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
   or
   ```bash
   python3 -m venv venv
   ```
3. Launching the virtual environment   
   - **On Mac/linux**:
     ```bash
     source venv/bin/activate
     ```
   - **On Windows**:
     ```bash
     source venv\Scripts\activate
4. Install dependencies:  
   Update pip before installing dependencies:
   ```bash
   pip install --upgrade pip
   ```
   Install dependencies:
   ```bash
   pip install -r requirements.txt
6. Set your OpenAI API key as an environment variable:
   - **Linux/MacOS**:
     ```bash
     export OPENAI_API_KEY="your-openai-api-key"
     echo $OPENAI_API_KEY  # To verify the key is exported correctly
     ```
   - **Windows**:
     ```cmd
     set OPENAI_API_KEY="your-openai-api-key"
     echo %OPENAI_API_KEY%  # To verify the key is exported correctly
     ```
# Usage
1. Place the PDF documents in the `data/` directory.
2. **Change the path to your local directory**:
   - Open the `chatbot.py` file.
   - Update the `pdf_directory ` variable to point to your local directory containing the PDFs. For example:
     ```python
     pdf_directory = "your_local_path_to_pdfs_directory"
     ```
3. Run the chatbot:
   ```bash
   python chatbot.py
4. Open your browser and navigate to:
   ```bash
   http://127.0.0.1:80/
5. Ask CIM-related questions, e.g., "What are the requirements for M.S. Cybersecurity Engineering?"


