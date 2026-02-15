AUTO-Heal: Multi-agent DevOps Swarm
An autonomous infrastructure self-healing system using Large Language Models (LLlama3)

Overview:
This project demonstrates an Agentic Workflow for real-time DevOps. Instead of static scripts, it utilizes a swarm of AI agents to detect, diagnose, and  fix server outages autonomously.
The system runs a "Chaos Container" that simulates random failures (Memor Leaks, Database Disconnects). The Agent Swarm monitors logs, identifies the root cause, and executes remediation commands but only after passing a strict "Safety Gatekeeper" check.

Architecture:
The Victim: A Dockerized Flask service designed to fail randomly.
The Analyst Agent: Llama-3 parsing raw logs to identify root causes.
The Engineer Agent: Generates specific Bash/Docker commands to fix the issue.
The GateKeeper Agent: A dedicated security layer that validates commands (preventing rm -rf or dangerous operations) before execution.

Tech Stack:
LLM Engine: Llama-3 (GROQ API) for sub-second inference.
Orchestration: LangChain
infrastructure: Docker SDK for Python
Environment: Linux (Ubunutu Server)

How to Run:
1. Clone the repo
2. Setup environment:
    python3 -m venv venv
    source venv/bin.activate
    pip install -r requirements.txt
3. Configure API Keys:
    Create a .env file and add your Groq API key:
    GROQ_API_KEY=gsk_
4. Start the Chaos 
    docker build -t chaos-app ./chaos_service
    docker run -d --name victim-container -p 5000:5000 chaos-app
5. Unleash the swarm:
    python src/main.py
