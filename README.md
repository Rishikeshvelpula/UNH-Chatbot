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
# Setting Up OpenAI API Key & Billing

This guide will help you create and manage an OpenAI API key and ensure your account has sufficient credits to use services like the GPT-4 API.

---

## 1. Create an OpenAI API Key

To begin using OpenAI's GPT-4 API, follow these steps:

### Sign Up / Log In
- Visit [OpenAI](https://platform.openai.com/)
- Create a new account or log in to your existing account.

### Generate API Key
- Navigate to **API Keys** in your OpenAI dashboard.
- Click **"Create API Key"**.
- **Copy the generated API key** and **store it securely** (you won’t be able to see it again).

---

## 2. Add Credits to Your OpenAI Account

To ensure uninterrupted access to OpenAI services, make sure you add billing information and purchase credits.

### Log In
- Visit [OpenAI Dashboard](https://platform.openai.com/) and log in.

### Navigate to Billing
- Go to the **Billing** section in the dashboard sidebar.

### Add a Payment Method
- Add your **credit/debit card** or other supported payment method.

### Purchase Credits
- Choose a **payment plan** or **purchase credits** as per your needs.

### Monitor Usage
- Go to the **Usage** tab to track:
  - Total usage
  - Remaining credits
  - Usage by API/key/project

---

## ✅ Done!

Your API key is now active and ready for use. Be sure to:
- Keep your key **confidential** and **secure**.
- Monitor your **usage and credits** regularly to avoid service interruption.

---
 **Tip:** Store your API key in environment variables (e.g., `.env` file) when developing applications to keep it safe.
# Installation 
1. **Clone the repository**:
   ```bash
   git clone https://github.com/UNHM-TEAM-PROJECT/Spring2025-Team-Velocity.git TeamVelocity
   ```
   ```bash
   cd TeamVelocity
   ```
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```
   or
   ```bash
   python3 -m venv venv
   ```
3. **Launching the virtual environment**   
   - **On Mac/linux**:
     ```bash
     source venv/bin/activate
     ```
   - **On Windows**:
     ```bash
     source venv\Scripts\activate
4. **Install dependencies**:  
   Update pip before installing dependencies:
   ```bash
   pip install --upgrade pip
   ```
   Install dependencies:
   ```bash
   pip install -r requirements.txt
6. **Set your OpenAI API key as an environment variable**:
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
5. Ask CIM-related questions and Information and Orientation realted pdf Questions e.g., "What are the requirements for M.S. Information technology?"

## Automated Testing

Automated testing scripts are located in the `automated_testing/` folder. These scripts are used to evaluate the chatbot's performance by comparing generated answers with reference answers. They use similarity scoring to calculate accuracy efficiently.

For detailed instructions on setting up and running automated tests, refer to the dedicated `README.md` file located in the `automated_testing/` folder.

### Important Notes:
- The `testing/` folder contains earlier testing scripts that are **not relevant** to the current project. These were created during the initial phases of the sprint and should be ignored.
- The `test_chatbot.py` file is also **not relevant** and can be ignored for current testing purposes.
- For accurate evaluation, focus only on the scripts and instructions provided in the `automated_testing/` folder.


# Deploying Chatbot to AWS

This guide provides step-by-step instructions for deploying applications on Amazon Web Services (AWS). It covers the entire process from account creation to application deployment using EC2 instances.



## Prerequisites
- Basic knowledge of AWS services.
- Installed tools:
  - AWS CLI
  - Python 3.8+
  - Virtual environment tools (e.g., `venv` or `virtualenv`)
  - MobaXTerm or an SSH client for server access.



## Steps to Deploy

### 1. **Create an AWS Account**
1. Go to the [AWS website](https://aws.amazon.com/).
2. Click **"Create an AWS Account"**.
3. Follow the steps to sign up, including:
   - Adding payment information.
   - Verifying your email and phone number.
4. Log in to AWS using your credentials.

### 2. **Launch an EC2 Instance**
1. Go to the AWS Management Console and open the EC2 Dashboard.
2. Click Launch Instance.
3. Configure the instance:
      - Choose an Amazon Machine Image (AMI): Select Amazon Linux 2.
4. Select an instance type: Use t3.2xlarge or similar for performance.

5. Create a new key pair (.pem file) during the instance setup.
6. Download and save the .pem file securely on your local machine. This file will be used for SSH access.
7. Add storage: Allocate at least 100GB.

8. Configure security group to allow the following:
      - Open ports 22 (SSH) and 80 (HTTP).

9. Launch the instance.

### 3. **Start the EC2 Instance**
1. From EC2 Dashboard, select your instance
2. Click "Start Instance"
3. Wait for the instance state to become "Running"
4. Note the Public IPv4 address

### 4. **SSH Connection Setup**
1. Download MobaXterm on windows:
   - Visit the official MobaXterm website: https://mobaxterm.mobatek.net/.
   - Download the "Home Edition" (Installer version or Portable version).
   - Open the downloaded .exe file.
   - Follow the on-screen instructions to install the application.
   - Once installed, open MobaXterm from the Start Menu or Desktop Shortcut.

2. Click "Session" → "New Session"
3. Select "SSH"
4. Configure SSH session:
      - Enter Public IPv4 address in "Remote host"
      - Check "Specify username" and enter "ec2-user"
      - In "Advanced SSH settings", use "Use private key" and select your .pem file
5. Then you will be logged into AWS Linux terminal.

### 5. **Application Deployment**
1. In AWS Linux terminal, switch to root user:
   ```bash
   sudo su
   ```
2. Update system packages:
   ```bash
   sudo yum update -y
   ```
3. Install necessary tools:
   ```bash
   sudo yum install git -y
   sudo yum install python3-pip -y
   ```
4. Clone your repository from Github:
   ```bash
   git clone https://github.com/UNHM-TEAM-PROJECT/Fall2024-Team-Gulliver.git
   cd Fall2024-Team-Gulliver
   ```

5. Install project dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Update the chatbot.py file with the following:
   - Navigate to the data folder.
      ```bash
      cd data
      pwd
      ```
   - Then you will get the data directory path where PDFs are located. Copy this path and save it.
7. Now go back to Chatbot.py file and open that file using:
   ```bash
      nano chatbot.py or
      vi chatbot.py
      ```
8. Now chatbot.py file is opened, then go to insert mode typing "i".

9. Find the pdf_directory variable and change the PDF path to copied path in the step 6.
   - pdf_directory  = "Path you have copied from Step 6"

10. Click on Esc button to exit from insert mode and type :wq to save and exit the file.

11. Set the OpenAI API key in the AWS terminal:
      ```bash
      export OPENAI_API_KEY="your_openai_api_key"
      ```
12. Run the Application:
      ```bash
      python3 chatbot.py
      ```

13. Ensure the application is running, and open any browser:
   - Navigate to `http://<public-ip>:5000` in your browser.

   - Start interacting with the chatbot.


