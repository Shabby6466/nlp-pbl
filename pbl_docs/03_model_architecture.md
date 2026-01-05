# 03. Model Architecture and Pipeline

## Architecture Overview
The system utilizes a modern **RAG (Retrieval-Augmented Generation)** architecture, which separates knowledge storage (Vector DB) from reasoning (LLM).

## 1. Embedding Model
- **Model:** `all-MiniLM-L6-v2` (via Sentence-Transformers).
- **Role:** This model converts text chunks into 384-dimensional dense vectors. It is small, fast, and runs locally, making the "indexing" phase highly efficient without requiring GPU acceleration.

## 2. Vector Store (Storage)
- **Engine:** **FAISS** (Facebook AI Similarity Search).
- **Role:** FAISS stores the numerical embeddings and allows for ultra-fast "Similarity Search" using Euclidean distance or Inner Product. This enables the system to find the most relevant text snippets in milliseconds.

## 3. Large Language Model (Reasoning)
- **Model:** **DeepSeek-V3**.
- **Integration:** Accessed via an OpenAI-compatible API.
- **Role:** The LLM acts as the "brain." It receives the question along with the retrieved context and synthesizes a coherent, human-like response.

## 4. Operational Pipeline (The Chain)
- **Framework:** `LangChain`.
- **Chain Type:** `stuff` (Simple combination of all retrieved documents into a single prompt).
- **Process:**
    1. User asks a question.
    2. Question is converted to a vector.
    3. FAISS retrieves top-k matching chunks.
    4. Context + Question are sent to DeepSeek-V3.
    5. DeepSeek-V3 generates the final answer.
