
import streamlit as st
import backend as demo

st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="📌",
    layout="centered"
)

st.title("📌 Memory Chatbot")
st.caption("Powered by Google Gemini + LangChain")


with st.sidebar:
    st.header("Controls")
    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.memory = demo.create_conversation_chain()
        st.session_state.chat_history = []
        st.rerun()

    st.divider()
    st.markdown(
        "**About this bot**\n\n"
        "- Uses summary-buffer memory\n"
        "- Remembers full session context\n"
        "- Model: `gemini-2.5-flash`"
    )


if "memory" not in st.session_state:
    st.session_state.memory = demo.create_conversation_chain()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])


input_text = st.chat_input("Ask me anything...")
if input_text:
    
    with st.chat_message("user"):
        st.markdown(input_text)
    st.session_state.chat_history.append({"role": "user", "text": input_text})


    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = demo.run_conversation(
     input_text=input_text,
    conversation_chain=st.session_state.memory
)
        st.markdown(response)

    
    st.session_state.chat_history.append({"role": "assistant", "text": response})