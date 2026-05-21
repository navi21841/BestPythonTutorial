# ============================================================
# TOPIC 27: INTRO TO LOCAL AI TOOLS
# ============================================================
# Local AI tools let you run AI models on your own machine.
# This gives you privacy, no API costs, and full control.
# ============================================================

# ------------------------------------------------------------
# 27.1 LOCAL LLM BASICS
# ------------------------------------------------------------
# LLM = Large Language Model (like GPT, Llama, Mistral)
#
# Running locally means:
# - No API costs
# - Complete privacy
# - Works offline
# - Full control over the model
#
# Popular local LLM tools:
# - Ollama: Easiest to use
# - llama.cpp: Most efficient
# - vLLM: High performance
# - LocalAI: API-compatible

# ------------------------------------------------------------
# 27.2 OLLAMA BASICS
# ------------------------------------------------------------
# Ollama is the easiest way to run local LLMs.
#
# Installation:
# 1. Download from https://ollama.ai
# 2. Install and run
#
# Terminal commands:
# ollama pull llama3        # Download a model
# ollama list               # List installed models
# ollama run llama3         # Interactive chat
# ollama serve              # Start API server

# ------------------------------------------------------------
# 27.3 PYTHON + OLLAMA
# ------------------------------------------------------------
# Install: pip install ollama

# Basic usage:
"""
from ollama import chat

response = chat(
    model='llama3',
    messages=[
        {'role': 'user', 'content': 'What is Python?'}
    ]
)
print(response['message']['content'])
"""

# Streaming response:
"""
from ollama import chat

stream = chat(
    model='llama3',
    messages=[
        {'role': 'user', 'content': 'Write a short poem'}
    ],
    stream=True
)

for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
print()
"""

# ------------------------------------------------------------
# 27.4 BUILDING A CHAT INTERFACE
# ------------------------------------------------------------

"""
from ollama import chat

def chat_with_ai(model='llama3'):
    conversation = []
    print(f"Chat with {model} (type 'quit' to exit)")
    print("-" * 40)

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            break

        conversation.append({'role': 'user', 'content': user_input})

        response = chat(model=model, messages=conversation)
        assistant_message = response['message']['content']

        conversation.append({'role': 'assistant', 'content': assistant_message})
        print(f"AI: {assistant_message}")
        print()

# chat_with_ai()
"""

# ------------------------------------------------------------
# 27.5 AI WITH SYSTEM PROMPTS
# ------------------------------------------------------------

"""
from ollama import chat

def ask_with_persona(question, persona="a helpful Python expert"):
    response = chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': f'You are {persona}. Be concise and helpful.'
            },
            {
                'role': 'user',
                'content': question
            }
        ]
    )
    return response['message']['content']

# Example:
# answer = ask_with_persona("What is a decorator?")
# print(answer)
"""

# ------------------------------------------------------------
# 27.6 AI WORKFLOWS
# ------------------------------------------------------------

"""
from ollama import chat

# Text analysis:
def analyze_text(text):
    response = chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': 'Analyze the following text. Provide: sentiment, key topics, and a one-sentence summary.'
            },
            {'role': 'user', 'content': text}
        ]
    )
    return response['message']['content']

# Code generation:
def generate_code(description):
    response = chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': 'Generate clean, well-commented Python code. Only output the code, no explanation.'
            },
            {'role': 'user', 'content': description}
        ]
    )
    return response['message']['content']

# Data extraction:
def extract_data(text, format_desc):
    response = chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': f'Extract data from the text and format it as: {format_desc}'
            },
            {'role': 'user', 'content': text}
        ]
    )
    return response['message']['content']
"""

# ------------------------------------------------------------
# 27.7 ALTERNATIVE: HUGGING FACE
# ------------------------------------------------------------
# pip install transformers torch

"""
from transformers import pipeline

# Sentiment analysis:
classifier = pipeline("sentiment-analysis")
result = classifier("I love Python!")
print(result)  # [{'label': 'POSITIVE', 'score': 0.9998}]

# Text generation:
generator = pipeline("text-generation", model="gpt2")
result = generator("Python is", max_length=50)
print(result[0]['generated_text'])

# Question answering:
qa = pipeline("question-answering")
result = qa(
    question="What is Python?",
    context="Python is a high-level programming language."
)
print(result['answer'])
"""

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Install Ollama and chat with a model

# EXERCISE 2: Build a code reviewer that uses AI to review code

# EXERCISE 3: Build a text summarizer using local AI
