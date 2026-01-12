🧠 Mem0 Assignment – Persistent Memory AI Agent

This project demonstrates how Mem0 can be used to build persistent, memory-aware AI agents that retain user context across conversations. By leveraging long-term memory, the agent delivers personalized, context-rich responses based on past interactions, preferences, and behavioral patterns.

🎯 Project Goals

Understand Mem0’s memory architecture and lifecycle

Implement persistent memory for AI agents

Store and retrieve user preferences and conversation history

Integrate Mem0 with LangChain and LLMs

Enable personalized, memory-driven agent interactions

🛠️ Tech Stack

Python 3.10+

Mem0

LangChain

LLM / GenAI APIs

dotenv

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/shubhamdhiman-crossml/Langchain_Assignment/tree/FET/mem0
cd Mem0_Assignment

2️⃣ Create & Activate Virtual Environment
python -m venv lcenv
# Windows
source lcenv/bin/activate
# Windows
lcenv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create a .env file in the root directory:

MEM0_API_KEY=your_mem0_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

▶️ Running the Application
python main.py


The agent will:

Initialize persistent memory

Store user interactions

Retrieve relevant memories dynamically during conversations

🧠 Memory Architecture
📌 Memory Creation

Stores user-specific data such as:

Preferred date formats

Location

Communication style

Problem-solving approach

🔍 Memory Retrieval

Uses semantic search to find relevant past memories

Injects contextual data into agent responses

Maintains continuity across sessions

🔄 Memory Updates

Updates existing memories when preferences change

Avoids duplication and stale information

🤖 Agent Features

Retains user context across multiple conversations

Delivers personalized responses using long-term memory

Combines short-term conversation context with stored memory

Can operate independently or within LangChain pipelines

🔐 Security & Best Practices

API keys are never hard-coded

.env file is excluded via .gitignore

Memory is scoped using user_id

Sensitive user data is not stored

📌 Key Learnings

Practical understanding of Mem0’s memory lifecycle

Building scalable, memory-enabled AI agents

Designing efficient memory retrieval strategies

Enhancing user experience through personalization

Creating clean and modular memory-driven architectures