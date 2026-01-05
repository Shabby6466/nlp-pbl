import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_classic.chains.question_answering import load_qa_chain
import os
import time

st.set_page_config(
    page_title="NLP PBL AI Chatbot",
    page_icon="�",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    /* Main Background */
    .stApp {
        background: radial-gradient(circle at top right, #0a0a12, #111122, #050510);
        color: #ffffff;
    }

    /* Sidebar Glassmorphism */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* Chat Bubbles */
    .stChatMessage {
        background-color: rgba(255, 255, 255, 0.02) !important;
        border-radius: 20px !important;
        padding: 20px !important;
        margin-bottom: 15px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        transition: transform 0.2s ease;
    }
    
    .stChatMessage:hover {
        transform: translateX(5px);
        background-color: rgba(255, 255, 255, 0.04) !important;
    }

    /* Custom Header */
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        letter-spacing: -1px;
    }

    .subtitle {
        text-align: center;
        color: rgba(255, 255, 255, 0.6);
        margin-bottom: 3rem;
        font-size: 1.1rem;
    }

    /* Button Styling */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        color: #000;
        border: none;
        padding: 0.6rem;
        font-weight: 700;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 10px 20px rgba(79, 172, 254, 0.3);
        color: #000;
    }

    /* Input Styling */
    .stTextInput>div>div>input {
        background: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }

    /* File Uploader */
    [data-testid="stFileUploadDropzone"] {
        background: rgba(255, 255, 255, 0.02);
        border: 2px dashed rgba(255, 255, 255, 0.1);
        border-radius: 15px;
    }

    /* Success/Error Alerts */
    .stAlert {
        background: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
    }
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "processed_filename" not in st.session_state:
    st.session_state.processed_filename = None

with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>⚡ NLP PBL AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.8rem; color: #4facfe;'>DeepSeek-V3 Engine</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    with st.expander("🔐 API KEY CONFIG", expanded=False):
        api_key = st.text_input("Enter DeepSeek Key", type="password")
        st.caption("Don't have one? Use this -> sk-92f926b8daa24f91ba6dbed01a7411f4")
    
    st.markdown("---")
    
    st.subheader("📁 UPLOAD DOCUMENTS")
    pdf_docs = st.file_uploader("Drop your PDF files here", accept_multiple_files=True, type=['pdf'])
    
    if st.button("INTELLECTUALIZE"):
        if not api_key:
            st.error("Please provide an API Key first.")
        elif not pdf_docs:
            st.error("Upload at least one PDF file.")
        else:
            with st.status("🚀 Processing Knowledge Base...", expanded=True) as status:
                try:
                    raw_text = ""
                    st.write("Reading PDF content...")
                    for pdf in pdf_docs:
                        pdf_reader = PdfReader(pdf)
                        for page in pdf_reader.pages:
                            text = page.extract_text()
                            if text: raw_text += text
                    
                    if not raw_text:
                        st.error("Could not extract any text from the provided PDFs.")
                        st.stop()

                    st.write("Fragmenting data for context preservation...")
                    text_splitter = RecursiveCharacterTextSplitter(
                        chunk_size=1000,
                        chunk_overlap=150,
                        length_function=len
                    )
                    chunks = text_splitter.split_text(raw_text)
                    
                    st.write("Initializing neural embeddings...")
                    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
                    
                    st.write("Building FAISS vector index...")
                    vector_store = FAISS.from_texts(chunks, embedding=embeddings)
                    
                    st.session_state.vector_store = vector_store
                    st.session_state.processed_filename = [p.name for p in pdf_docs]
                    status.update(label="✅ Brain Sync Complete!", state="complete", expanded=False)
                    time.sleep(1)
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Sync Failed: {str(e)}")

    if st.session_state.vector_store:
        st.markdown("---")
        st.success(f"**Indexed:** {', '.join(st.session_state.processed_filename)}")
        if st.button("🧹 CLEAR MEMORY"):
            st.session_state.messages = []
            st.rerun()

st.markdown("<div class='main-title'>Advanced Document Intelligence</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Chat with your private data using RAG pipeline</div>", unsafe_allow_html=True)

if not st.session_state.messages:
    cols = st.columns([1, 2, 1])
    with cols[1]:
        st.markdown("""
        <div style="background: rgba(255,255,255,0.02); border-radius: 24px; padding: 40px; border: 1px solid rgba(255,255,255,0.05); text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 20px;">🐋</div>
            <h3 style="color: #4facfe;">Awaiting Knowledge Base</h3>
            <p style="color: rgba(255,255,255,0.6);">Extract insights, summarize findings, and query your documents in real-time. Start by uploading files in the sidebar.</p>
            <div style="display: flex; justify-content: center; gap: 15px; margin-top: 30px; opacity: 0.5;">
                <div style="border: 1px solid #4facfe; padding: 5px 15px; border-radius: 20px; font-size: 0.7rem;">DEEPSEEK-V3</div>
                <div style="border: 1px solid #4facfe; padding: 5px 15px; border-radius: 20px; font-size: 0.7rem;">RAG ARCH</div>
                <div style="border: 1px solid #4facfe; padding: 5px 15px; border-radius: 20px; font-size: 0.7rem;">FAISS INDEX</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
if prompt := st.chat_input("Query your knowledge base..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not st.session_state.vector_store:
        with st.chat_message("assistant"):
            st.warning("⚠️ Please intellectualize your documents first (sidebar).")
    elif not api_key:
        with st.chat_message("assistant"):
            st.error("⚠️ DeepSeek API Key is missing. Configure it in the sidebar.")
    else:
        with st.chat_message("assistant"):
            with st.spinner("Analyzing semantic relationships..."):
                try:
                    docs = st.session_state.vector_store.similarity_search(prompt, k=4)
                    
                    llm = ChatOpenAI(
                        model_name="deepseek-chat",
                        openai_api_key=api_key,
                        openai_api_base="https://api.deepseek.com",
                        temperature=0.3
                    )
                    
                    chain = load_qa_chain(llm, chain_type="stuff")
                    response = chain.run(input_documents=docs, question=prompt)
                    
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    st.error(f"Intelligence Failure: {str(e)}")