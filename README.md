# Spring2025-Team-Velocity
This chatbot is designed to assist students at the University of New Hampshire (UNH) with the new catalog of M.S. Cybersecurity Engineering and M.S. Information Technology. It dynamically retrieves information from PDF documents using Retrieval-Augmented Generation (RAG) techniques and provides conversational, context-aware responses. The chatbot integrates **Flask**, **LangChain**, **Chroma**, and **OpenAI's GPT-4 Turbo**.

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


