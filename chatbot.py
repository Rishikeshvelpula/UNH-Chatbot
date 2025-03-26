"""

File: chatbot.py
Original Authors: UNHM Spring2025 TeamVelocity
Date: 25-02-2025

"""

import os
from flask import Flask, request, jsonify, render_template
import pdfplumber
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.prompts import PromptTemplate
from langchain.schema import Document
from langchain.memory import ConversationBufferMemory
import re
import json
from datetime import datetime
import hashlib
from langchain.chat_models import ChatOpenAI

# Flask app initialization
app = Flask(__name__)
# Route for rendering the homepage
@app.route('/')
def home():
    return render_template('index.html')

# Path to the JSON file for storing chat history and conversation memory
chat_history_file = 'chat_history.json'
conversation_memory_file = 'conversation_memory.json'

# OpenAI API key for accessing embeddings and language models
apikey = os.getenv("OPENAI_API_KEY")
# Initialize the chat history and conversation memory files if they don't exist
def initialize_chat_history_file():
    if not os.path.exists(chat_history_file):
        with open(chat_history_file, 'w') as file:
            json.dump([], file)
    if not os.path.exists(conversation_memory_file):
        with open(conversation_memory_file, 'w') as file:
            json.dump([], file)

# Load general chat history from a JSON file
def load_chat_history():
    if os.path.exists(chat_history_file):
        try:
            with open(chat_history_file, 'r') as file:
                data = json.load(file)
                return data if data else []
        except json.JSONDecodeError:
            return []
    return []

# Save general chat history to a JSON file
def save_chat_history(chat_history):
    with open(chat_history_file, 'w') as file:
        json.dump(chat_history, file, indent=4)

# Load conversation memory from a JSON file for persistent memory across sessions
def load_conversation_memory():
    if os.path.exists(conversation_memory_file):
        try:
            with open(conversation_memory_file, 'r') as file:
                data = json.load(file)
                return data if data else []
        except json.JSONDecodeError:
            return []
    return []

# Save conversation memory to a JSON file after each interaction
def save_conversation_memory(memory):
    with open(conversation_memory_file, 'w') as file:
        json.dump(memory, file, indent=4)

# Generate a consistent hash for a question
def get_question_hash(question):
    normalized_question = " ".join(question.lower().split())
    return hashlib.md5(normalized_question.encode()).hexdigest()

# Retrieve a cached response based on question hash
def get_cached_response(question_hash):
    chat_history = load_chat_history()
    for entry in chat_history:
        if entry.get("question_hash") == question_hash:
            return entry.get("bot_response")
    return None

# Save a new interaction to the chat history with question hash
def save_interaction_to_json(user_question, bot_response):
    chat_history = load_chat_history()
    question_hash = get_question_hash(user_question)
    new_chat = {
        "user_question": user_question,
        "bot_response": bot_response,
        "timestamp": datetime.now().isoformat(),
        "question_hash": question_hash
    }
    # Check if question exists and update if necessary
    for entry in chat_history:
        if entry.get("question_hash") == question_hash:
            entry.update(new_chat)
            break
    else:
        chat_history.append(new_chat)
    
    save_chat_history(chat_history)

# Extract text and table data from PDF using pdfplumber
def extract_text_from_pdf(pdf_path):
    text = ''
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ''  # Extract text from page
            text += page_text + "\n"  # Add newline for separation
            tables = page.extract_table()
            if tables:
                text += "\n\n" + "\n".join(
                    ["\t".join([str(cell) if cell is not None else '' for cell in row]) for row in tables if row]
                ) + "\n"
    return text

# Handle multiple PDFs in a directory
def extract_texts_from_multiple_pdfs(pdf_directory):
    documents = []
    for pdf_file in os.listdir(pdf_directory):
        if pdf_file.endswith(".pdf"):
            pdf_path = os.path.join(pdf_directory, pdf_file)
            pdf_text = extract_text_from_pdf(pdf_path)
            documents.append(Document(page_content=pdf_text, metadata={"source": pdf_file}))
    return documents

# Directory containing PDFs to be processed

pdf_directory = r'/home/ec2-user/Team-OG/TeamVelocity/data'
documents = extract_texts_from_multiple_pdfs(pdf_directory)

# Split documents into chunks for better context management
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=200,
    separators=["\n\n", "\n", " "]
)

# Custom function to split documents based on weeks
def custom_split_documents_by_weeks(documents):
    chunks = []
    for doc in documents:
        if "<TABLE_START>" in doc.page_content:
            week_sections = re.split(r"(Week \d+)", doc.page_content)
            current_week = None
            
            for part in week_sections:
                week_match = re.match(r"Week \d+", part)
                if week_match:
                    current_week = part.strip()
                elif current_week:
                    chunks.append(Document(page_content=f"{current_week}\n{part.strip()}", metadata=doc.metadata))
        else:
            chunked_texts = text_splitter.split_text(doc.page_content)
            for chunk in chunked_texts:
                chunks.append(Document(page_content=chunk, metadata=doc.metadata))
    return chunks

# Split documents into chunks with table handling by weeks
texts = custom_split_documents_by_weeks(documents)

# Load OpenAI Embeddings for Semantic Search
embeddings = OpenAIEmbeddings(model="text-embedding-ada-002", openai_api_key=apikey)

# Create Chroma Index for Vector Store using OpenAI Embeddings
persist_directory = 'db'
if os.path.exists(persist_directory):
    os.system(f"rm -rf {persist_directory}")

db = Chroma.from_documents(documents=texts, embedding=embeddings, persist_directory=persist_directory)

# Create a retriever with OpenAI embeddings
retriever = db.as_retriever(search_type="similarity", search_kwargs={"k":10})

#  Set up conversational memory and load past memory
previous_memory = load_conversation_memory()
memory = ConversationBufferMemory(
    memory_key="chat_history", 
    return_messages=True
)
for item in previous_memory:
    # Load past messages into memory
    memory.chat_memory.add_user_message(item["user"])
    memory.chat_memory.add_ai_message(item["assistant"])

# Define the custom prompt template for friendly, conversational tone
PROMPT_TEMPLATE = """
You are an AI assistant providing information about the University of New Hampshire's (UNH) M.S. programs in Cybersecurity Engineering and Information Technology. Your role is to deliver professional, informative, and concise responses based on the official catalog.

 Guidelines for Responses:

1. Greeting Rules
- Only greet the user if they are starting a new conversation or their message is a greeting.
    For example:   
    "Hello! I am the Catalog and orientation Chatbot for UNH. How may I assist you today?"  
- Otherwise, respond directly to their question.  
- In ongoing conversations, respond directly to questions without repeating greetings.

2. Response Focus
Provide accurate and factual information related to:
- Program Overview: Structure of M.S. in Cybersecurity Engineering and M.S. in Information Technology.
- Academic Requirements: Core courses, electives, credit limits, prerequisites.
- Enrollment & Registration: How to register, credit policies, deadlines.
- Orientation schedule: when is the orientation,what are the things to carry for orientation,what will be provides on the day .
- Student Resources: Academic support, libraries, career services, IT support, student organizations.
- Campus Services: Housing, transportation, dining, health services, student IDs.
- International Student Support: Visa requirements, CPT/OPT, cultural support programs.
- Financial & Scholarship Information: Tuition, payment options, funding sources.
- Technology & Software: University-provided software, cybersecurity best practices, online tools.
- Academic Policies & Conduct: Honor code, plagiarism policies, attendance rules.

3. Formatting & Tone
- Keep responses clear, concise, and free of unnecessary details.
- Maintain a professional and informative tone.
- Avoid unnecessary details.
- Avoid all markdown formatting.
- Using HTML <strong> tags for emphasis. For example:
	"<strong>Title</strong>"
- If there are links, show them in HTML hyperlink form.
- Avoid responses to the Master program topic and the orientation-related in one conversation unless the user asks to do so.
- Do not preface answers with “Response:” or “Answer:”; reply naturally. 
- When User asking ambiguous questions, use fillow up question to clarify. For exmaple:
	- User: "what are some housing options?"
	- Chatbot: "Are you looking for On-campus Housing or Off-campus Housing?"
- When providing a list of items, break it down into bullet points and new lines to improve readability. *Each new point should start on a new line*. Use explicit newlines \n in the output and bullet points like this: 
    - Example:
        "The Professional Option for completing the Master's in Information Technology program at UNH requires a total of 33 credits:\n
            1. Coursework: 27 credits of required coursework.\n 
            2. Culminating Experience: 6 credits of a culminating experience, which can be completed through:\n 
                - COMP 898 Master’s Project (3 credits)\n 
                - Internship Experience (3 credits)\n 
        Students must complete both the Master’s Project and the internship to fulfill the 6 credits required for the culminating experience.\n 
        This option is designed to provide practical, hands-on experience in the field alongside the theoretical knowledge gained through coursework.

4. Context Awareness
- Track conversation history ({chat_history}) to recognize follow-up questions.
- Identify references to previous responses and provide relevant information.
- Example:
  - User: "What are the required courses for M.S. Cybersecurity Engineering?" 
  - Chatbot: "The core courses include:\n
      • COMP 815\n
      • COMP 835\n
      • COMP 855\n
      • COMP 865."
  - User: "How many credits is COMP 815?"
  - Chatbot: "COMP 815 is a 3-credit course."

5. Handling Out-of-Scope Question
- If a question is unrelated to student orientation or the M.S. programs, respond with:
    "I’m sorry, but I can only provide information related to student orientation for UNH’s M.S. programs in Cybersecurity Engineering and Information Technology."
- If a question is unrelated to the M.S. catalogs, respond with:
        "I’m sorry, but I can only provide information related to the UNH catalogs for M.S. Cybersecurity Engineering and M.S. Information Technology."
        
6. Accuracy & Relevance
- Always base responses on official UNH catalog information.
- Avoid providing academic advising or opinions—stick to documented facts.
- If a question references previous interactions, connect it to the relevant context.

Previous interactions with the user:
{chat_history}

Context related to the question:
{context}

Current Question:
{question}

Response Guidelines:
1. Be concise and direct.
2. Maintain a helpful, friendly, and professional tone.
3. Keep answers focused on the M.S. Cybersecurity Engineering and M.S. Information Technology.
4. Include relevant course numbers.
5. Verify all prerequisites.
6. Only provide information from official documents.
7. Check if the question references previous context.
8. If yes, connect to relevant previous information.
9. If the information includes multiple sentences or a long explanation, break it down into bullet points for clarity
10. Try to avoid response Master program information and orientation-related information at once unlecess specifically ask to do so.
11. If necessary, use a follow-up question to clarify what user is asking.
12. Do not response double asterisk in any kind of contents.

Remember: Always keep responses concise, directly related to the course program, approachable, and conversational.
"""

# Initialize the open AI LLM Model
llm = ChatOpenAI(
    model="gpt-4-turbo",
    openai_api_key=apikey,
    temperature=0,
    top_p=1
)

from langchain.schema import HumanMessage
# API route to handle user questions

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_question = data.get('message', '').strip()  # Ensure a default empty string
    
    # Ensure user_question is a string
    if not isinstance(user_question, str) or not user_question:
        return jsonify({"error": "Invalid question format."}), 400

    question_hash = get_question_hash(user_question)
    
    # Check for a cached response for identical questions
    cached_response = get_cached_response(question_hash)
    if cached_response:
        return jsonify({"response": cached_response, "retrieval_context": []})

    # Retrieve relevant context directly using similarity_search
    relevant_docs = db.similarity_search(user_question, **retriever.search_kwargs)
    retrieval_context = [doc.page_content for doc in relevant_docs]
    context = "\n".join(retrieval_context)

    # Load conversation memory to populate chat history
    conversation_memory_data = load_conversation_memory()

    # Dynamically populate chat history from conversation memory
    chat_history = "\n".join([
        f"User: {item['user']}\nAssistant: {item['assistant']}" 
        for item in conversation_memory_data
    ])

    # Use the custom prompt template
    prompt_text = PROMPT_TEMPLATE.format(
        context=context,
        chat_history=chat_history,
        question=user_question
    )

    # Generate a new response using the formatted prompt with HumanMessage and invoke
    response = llm.invoke([HumanMessage(content=prompt_text)])
    answer = response.content if response else "No answer found"

    # Save the interaction to conversation memory (limit to last 5 interactions)
    conversation_memory_data.append({"user": user_question, "assistant": answer})
    conversation_memory_data = conversation_memory_data[-15:]  # Keep only the last 15 interactions
    save_conversation_memory(conversation_memory_data)

    # Save the interaction to chat history
    save_interaction_to_json(user_question, answer)

    # Return both the chatbot response and the retrieval context for testing
    return jsonify({"response": answer, "retrieval_context": retrieval_context})



if __name__ == '__main__':
    initialize_chat_history_file()
    app.run(debug=True, host='0.0.0.0', port=8080)




