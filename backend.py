import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationSummaryBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

load_dotenv()
def create_llm():
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found. Create a .env file with: "
            "GOOGLE_API_KEY=your_key_here"
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",          
        temperature=0.3,                    
        google_api_key=api_key,
        max_output_tokens=1024,
        
    )
    return llm
def create_memory():
    """
    Create a summary buffer memory.
    - Keeps recent turns verbatim
    - Summarizes older turns once token limit is hit
    - Prevents context window blow-up in long chats
    """
    llm = create_llm()
    memory = ConversationSummaryBufferMemory(
        llm=llm,
        max_token_limit=1000,
        return_messages=False,
        memory_key="history",
        input_key="input"
    )
    return memory

CHAT_PROMPT = PromptTemplate(
    input_variables=["history", "input"],
    template="""You are a helpful, friendly AI assistant.
Use the conversation history when it is relevant to the user's question. Answer clearly and concisely in a short paragraph of maximum 5 sentences.
If you don't know something, say honestly instead of making things up.

Conversation so far:
{history}

User: {input}
Assistant:"""
)

def create_conversation_chain():
    llm = create_llm()
    memory = create_memory()

    conversation_chain = ConversationChain(
        llm=llm,
        memory=memory,
        prompt=CHAT_PROMPT,
        verbose=False
    )

    return conversation_chain

def run_conversation(input_text, conversation_chain):
    try:
        chat_reply = conversation_chain.predict(
            input=input_text
        )
    except Exception as e:
        chat_reply = f"Sorry, something went wrong: {str(e)}"

    return chat_reply