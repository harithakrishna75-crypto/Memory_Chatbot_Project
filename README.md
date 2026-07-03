# Memory Chatbot using Gemini and LangChain

A conversational AI chatbot built with Google Gemini, LangChain, and Streamlit that maintains context across interactions using summary-based memory.

## Features

- Conversational AI powered by Gemini 2.5 Flash
- Memory-enabled chatbot using LangChain
- ConversationSummaryBufferMemory for long conversations
- Streamlit-based chat interface
- Session memory reset functionality
- Export chat history as PDF
- Secure API key management through environment variables

## Tech Stack

- Python
- Google Gemini 2.5 Flash
- LangChain
- Streamlit
- python-dotenv

## How It Works

The chatbot uses LangChain's ConversationSummaryBufferMemory to maintain conversation context. Older interactions are summarized while recent messages remain available, allowing the chatbot to retain context during long conversations without exceeding token limits.
