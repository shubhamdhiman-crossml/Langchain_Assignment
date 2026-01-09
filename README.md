# Langchain_Assignment

🚀 LangChain Assignment – Custom Tools & Agent Orchestration

This project explores the design and implementation of custom tools and intelligent agents using LangChain.
It demonstrates how agents can reason, select, and execute tools dynamically, covering single-tool, multi-tool, and API-driven agent workflows.

The project includes utility tools for safe math evaluation, text analysis, date processing, and weather information retrieval, emphasizing modular design and secure execution.

🎯 Objectives

Gain hands-on experience with LangChain custom tools

Implement single-tool and multi-tool agents

Safely handle and evaluate user input (math and text)

Apply clean, modular, and scalable architecture

Understand agent reasoning and tool orchestration

🛠️ Technologies Used

Python 3.14+

LangChain

Generative AI / LLM APIs

python-dotenv

AST (Abstract Syntax Tree) for secure math evaluation



This command initializes the configured agent and executes tasks by intelligently routing requests to the appropriate LangChain tools.

🧠 Agents Overview
🔹 Single Tool Agent

Operates with one tool at a time

Best suited for focused and deterministic tasks

Demonstrates fundamental agent–tool interaction

🔹 Multi Tool Agent

Dynamically selects from multiple tools

Showcases agent reasoning, decision-making, and routing

Handles more complex and mixed user queries

🔹 API Agent

Integrates with external APIs

Securely manages credentials via .env or cred.py

Simulates real-world API-based workflows

🔐 Security Considerations

API keys are never hard-coded

.env file is excluded using .gitignore

Math operations are evaluated using AST parsing to prevent unsafe execution

Input validation is enforced before tool execution

📌 Learning Outcomes

Strong understanding of LangChain’s agent architecture

Practical experience in building secure, reusable tools

Knowledge of agent-driven reasoning workflows

Ability to design clean, scalable, and maintainable AI projects
