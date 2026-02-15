import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")

analyst_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Senior DevOps Engineer. Analyze the following server logs." 
                "Identify the specific error (e.g., MemoryError, ConnectionRefused)."
                " Output ONLY the root cause description. be concise."),
    ("human", "Logs:\n{logs}")
    ])
analyst_agent = analyst_prompt | llm

engineer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Linux System Administrator. You fix server issues."
                "Given a root cause, output a SINGLE bash command to fix it."
                "If it's a memory issue or crash, the command should usually be 'restart. "
                "Output ONLY the command string, no markdown, no quotes."),
    ("human", "Root Cause: {cause}")
    ])
engineer_agent = engineer_prompt | llm

gatekeeper_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Security Auditor. You approve or reject shell commands. "
                "If the command is safe (like 'echo', 'ls', 'restart', 'kill'), output 'SAFE'. "
                "If it is dangerous (like 'rm', 'mkfs', 'shutdown', '> /dev/null'), output 'UNSAFE'. "
                "Only output the word SAFE of UNSAFE."),
    ("human", "Proposed Command: {command}")
    ])
gatekeeper_agent = gatekeeper_prompt | llm
