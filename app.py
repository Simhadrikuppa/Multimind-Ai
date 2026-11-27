
import streamlit as st
import tempfile
import os

from graph.workflow import multimind_graph
from memory.chat_memory import get_chat_history
from memory.chat_storage import init_db, save_chat, load_chats

from rag.document_loader import load_pdf
from rag.text_splitter import split_documents
from rag.vector_store import create_vector_store, search_documents


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MultiMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# INITIALIZE DATABASE
# --------------------------------------------------

init_db()


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

    .main {
        background-color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1100px;
    }

    .main-title {
        font-size: 36px;
        font-weight: 750;
        color: #2563eb;
        margin-bottom: 5px;
    }

    .sub-title {
        font-size: 15px;
        color: #64748b;
        margin-bottom: 25px;
    }

    .stChatMessage {
        border-radius: 14px;
        padding: 12px;
        border: 1px solid #e2e8f0;
    }

    [data-testid="stSidebar"] {
        background-color: #eef2ff;
    }

    [data-testid="stSidebar"] h1 {
        color: #1d4ed8;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE AND LOAD SAVED CHATS
# --------------------------------------------------

if "chats" not in st.session_state:

    saved_chats = load_chats()

    if saved_chats:
        st.session_state.chats = saved_chats

    else:
        st.session_state.chats = {"Chat 1": []}
        save_chat("Chat 1", [])

if "active_chat" not in st.session_state:

    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

if st.session_state.active_chat not in st.session_state.chats:

    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

messages = st.session_state.chats[
    st.session_state.active_chat
]


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🧠 MultiMind AI")
    st.caption("Multiple Expert AI Chatbot")

    st.divider()

    # Create new chat
    if st.button("➕ New Chat", use_container_width=True):

        chat_number = len(st.session_state.chats) + 1
        new_chat_name = f"Chat {chat_number}"

        while new_chat_name in st.session_state.chats:
            chat_number += 1
            new_chat_name = f"Chat {chat_number}"

        st.session_state.chats[new_chat_name] = []
        st.session_state.active_chat = new_chat_name

        save_chat(new_chat_name, [])

        st.rerun()

    st.divider()

    # Display saved conversations
    st.subheader("💬 Your Conversations")

    for chat_name in st.session_state.chats:

        if chat_name == st.session_state.active_chat:
            button_label = f"🟦 {chat_name}"
        else:
            button_label = f"💬 {chat_name}"

        if st.button(
            button_label,
            key=f"select_{chat_name}",
            use_container_width=True
        ):

            st.session_state.active_chat = chat_name
            st.rerun()

    st.divider()

    # AI Experts
    st.subheader("🤖 AI Experts")

    st.write("🔧 Technical Expert")
    st.write("💼 Career Expert")
    st.write("🧠 Critical Thinker")
    st.write("✨ Final Answer Synthesizer")

    st.divider()

    st.caption("Powered by Groq LLM")
    st.caption("Built with Python, Streamlit and LangGraph")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🧠 MultiMind AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Your personal AI team — Technical, Career and Critical Thinking'
    '</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Current conversation: {st.session_state.active_chat}"
)


# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

if not messages:

    st.markdown("### 👋 Welcome to MultiMind AI!")

    st.write(
        "Ask any question. Three specialized AI experts "
        "will analyze it and provide one combined answer."
    )

    st.markdown("#### Try asking:")

    st.info("💻 Explain Python OOP concepts with examples.")

    st.info(
        "💼 How can a fresher prepare for a GenAI Developer job?"
    )

    st.info(
        "🧠 What are the limitations of Large Language Models?"
    )

    st.info(
        "📄 Attach a PDF using the + button and ask questions about it."
    )


# --------------------------------------------------
# DISPLAY PREVIOUS CHAT MESSAGES
# --------------------------------------------------

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "details" in message:

            with st.expander("🔍 View Expert Analysis"):

                tab1, tab2, tab3 = st.tabs([
                    "🔧 Technical",
                    "💼 Career",
                    "🧠 Critical Thinking"
                ])

                with tab1:
                    st.markdown(message["details"]["technical"])

                with tab2:
                    st.markdown(message["details"]["career"])

                with tab3:
                    st.markdown(message["details"]["critical"])


# --------------------------------------------------
# CHAT INPUT WITH PDF ATTACHMENT
# --------------------------------------------------

chat_input = st.chat_input(
    "Message MultiMind AI...",
    accept_file="multiple",
    file_type=["pdf"]
)

if chat_input:

    question = (chat_input.text or "").strip()

    uploaded_files = chat_input.files

    # Allow sending a PDF without typing a question
    if not question and uploaded_files:
        question = "Please explain and summarize the attached PDF documents."

    if question:

        # --------------------------------------------------
        # SAVE USER MESSAGE
        # --------------------------------------------------

        attached_names = [
            uploaded_file.name
            for uploaded_file in uploaded_files
        ]

        user_message = question

        if attached_names:
            user_message += (
                "\n\n📎 Attached files: "
                + ", ".join(attached_names)
            )

        messages.append({
            "role": "user",
            "content": user_message
        })

        save_chat(st.session_state.active_chat, messages)

        # Get previous conversation
        chat_history = get_chat_history(messages[:-1])

        # Display user message
        with st.chat_message("user"):

            st.markdown(question)

            for file_name in attached_names:
                st.caption(f"📎 {file_name}")

        # --------------------------------------------------
        # GENERATE AI RESPONSE
        # --------------------------------------------------

        with st.chat_message("assistant"):

            with st.spinner(
                "🤖 MultiMind experts are analyzing your question..."
            ):

                temp_paths = []

                try:

                    # --------------------------------------------------
                    # PROCESS ATTACHED PDF FILES
                    # --------------------------------------------------

                    document_context = ""
                    vector_store = None

                    if uploaded_files:

                        with st.spinner("📄 Processing your PDF documents..."):

                            all_documents = []

                            for uploaded_file in uploaded_files:

                                temp_path = None

                                try:

                                    with tempfile.NamedTemporaryFile(
                                        delete=False,
                                        suffix=".pdf"
                                    ) as temp_file:

                                        temp_file.write(
                                            uploaded_file.getvalue()
                                        )

                                        temp_path = temp_file.name
                                        temp_paths.append(temp_path)

                                    # Extract PDF text
                                    documents = load_pdf(temp_path)

                                    all_documents.extend(documents)

                                finally:

                                    # Files are deleted after processing
                                    pass

                            # Split all PDF documents into chunks
                            chunks = split_documents(all_documents)

                            if not chunks:
                                raise ValueError(
                                    "No readable text found in the PDF."
                                )

                            # Create FAISS vector database
                            vector_store = create_vector_store(chunks)

                            st.success(
                                f"PDF processing completed! "
                                f"Total chunks: {len(chunks)}"
                            )

                    # --------------------------------------------------
                    # RETRIEVE RELEVANT PDF INFORMATION
                    # --------------------------------------------------

                    if vector_store is not None:

                        retrieved_documents = search_documents(
                            vector_store,
                            question,
                            k=3
                        )

                        document_context = "\n\n".join(
                            document.page_content
                            for document in retrieved_documents
                        )

                    # --------------------------------------------------
                    # LANGGRAPH INITIAL STATE
                    # --------------------------------------------------

                    initial_state = {
                        "question": question,
                        "chat_history": chat_history,
                        "document_context": document_context,
                        "technical_analysis": "",
                        "career_analysis": "",
                        "critical_analysis": "",
                        "final_answer": ""
                    }

                    # Run LangGraph workflow
                    result = multimind_graph.invoke(initial_state)

                    answer = result["final_answer"]

                    # Display final answer
                    st.markdown(answer)

                    # Store expert analysis
                    details = {
                        "technical": result["technical_analysis"],
                        "career": result["career_analysis"],
                        "critical": result["critical_analysis"]
                    }

                    # Display expert analysis
                    with st.expander("🔍 View Expert Analysis"):

                        tab1, tab2, tab3 = st.tabs([
                            "🔧 Technical",
                            "💼 Career",
                            "🧠 Critical Thinking"
                        ])

                        with tab1:
                            st.markdown(details["technical"])

                        with tab2:
                            st.markdown(details["career"])

                        with tab3:
                            st.markdown(details["critical"])

                    # Save assistant response
                    messages.append({
                        "role": "assistant",
                        "content": answer,
                        "details": details
                    })

                    save_chat(
                        st.session_state.active_chat,
                        messages
                    )

                except Exception as e:

                    st.error(f"Something went wrong: {e}")

                finally:

                    # Delete temporary PDF files
                    for temp_path in temp_paths:

                        if os.path.exists(temp_path):
                            os.remove(temp_path)
