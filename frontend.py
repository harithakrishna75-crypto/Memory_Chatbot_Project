
import streamlit as st
import backend as demo

from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_chat_pdf(chat_history):
    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    content = []

    title = Paragraph("Memory Chatbot - Conversation History", styles["Title"])
    content.append(title)
    content.append(Spacer(1, 12))

    for message in chat_history:

        role = message["role"].capitalize()
        text = message["text"]

        paragraph = Paragraph(
            f"<b>{role}:</b> {text}",
            styles["BodyText"]
        )

        content.append(paragraph)
        content.append(Spacer(1, 8))

    doc.build(content)

    buffer.seek(0)
    return buffer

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

    st.divider()

    if st.session_state.get("chat_history"):
        pdf_file = generate_chat_pdf(
            st.session_state.chat_history
        )

        st.download_button(
    label="📄 Export Chat as PDF",
    data=pdf_file,
    file_name="chat_history.pdf",
    mime="application/pdf",
    use_container_width=True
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