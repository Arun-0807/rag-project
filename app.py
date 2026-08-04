import streamlit as st
from rag import (
    extract_text,
    chunk_text,
    get_embeddings,
    store_in_chroma,
    retrieve_top_k,
    generate_answer,
)

# --------------------------------
# Page Config
# --------------------------------
st.set_page_config(
    page_title="RAG Assistant",
    page_icon="🔎",
    layout="wide"
)

# --------------------------------
# Custom CSS
# --------------------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#2196F3;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

.answer-box {
    background-color:#1E1E1E;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# Session State
# --------------------------------
if "processed" not in st.session_state:
    st.session_state.processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------
# Sidebar
# --------------------------------
with st.sidebar:

    st.header("⚙ Settings")

    top_k = st.slider(
        "Top K Results",
        1,
        10,
        3
    )

    chunk_size = st.slider(
        "Chunk Size",
        100,
        1000,
        500
    )

    chunk_overlap = st.slider(
        "Chunk Overlap",
        0,
        200,
        50
    )

    st.markdown("---")

    uploaded_files = st.file_uploader(
        "📁 Upload Documents",
        type=["txt", "pdf"],
        accept_multiple_files=True
    )

    if st.button("📄 Process Documents"):

        if uploaded_files:

            with st.spinner("Processing documents..."):

                all_chunks = []

                for file in uploaded_files:

                    text = extract_text(file)

                    chunks = chunk_text(
                        text,
                        chunk_size=chunk_size,
                        chunk_overlap=chunk_overlap
                    )

                    all_chunks.extend(chunks)

                embeddings = get_embeddings(all_chunks)

                store_in_chroma(
                    all_chunks,
                    embeddings
                )

                st.session_state.processed = True

                st.success(
                    f"{len(all_chunks)} chunks stored."
                )

    st.markdown("---")

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

# --------------------------------
# Title
# --------------------------------
st.markdown(
    '<div class="title">🔎 RAG Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions about your documents</div>',
    unsafe_allow_html=True
)

# --------------------------------
# Show Previous Chat
# --------------------------------
for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"],
        avatar="👤" if msg["role"] == "user" else "🤖"
    ):

        st.write(msg["content"])

# --------------------------------
# Question Input
# --------------------------------
question = st.chat_input(
    "Ask anything..."
)

if question:

    if not st.session_state.processed:

        st.warning(
            "Upload and process documents first."
        )

    else:

        st.session_state.messages.append(
            {
                "role":"user",
                "content":question
            }
        )

        with st.chat_message(
            "user",
            avatar="👤"
        ):

            st.write(question)

        # Retrieval
        results = retrieve_top_k(
            question,
            k=top_k
        )

        context = "\n\n".join(
            [
                r["text"]
                for r in results
            ]
        )

        # Generate Answer
        answer = generate_answer(
            context,
            question
        )

        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer
            }
        )

        with st.chat_message(
            "assistant",
            avatar="🤖"
        ):

            st.subheader("Answer")

            placeholder = st.empty()

            response = ""

            for word in answer.split():

                response += word + " "

                placeholder.markdown(response)

            st.markdown("---")

            st.subheader("📄 Sources")

            for i, doc in enumerate(results):

                with st.expander(
                    f"Chunk {i+1}"
                ):

                    st.write(
                        doc["text"]
                    )

                    if doc["score"] is not None:

                        st.write(
                            "Similarity Score:",
                            round(doc["score"],4)
                        )