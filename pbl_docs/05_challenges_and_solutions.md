# 05. Challenges Encountered and Solutions

## 1. Versioning and Dependency Hell
- **Challenge:** Changes in the `langchain` ecosystem moved many classes (like `RecursiveCharacterTextSplitter`) into sub-packages (`langchain-text-splitters`), causing `ModuleNotFoundError`.
- **Solution:** Performed a deep audit of the installed environment and updated imports to use `langchain-text-splitters`, `langchain-community`, and `langchain-classic` appropriately. A `requirements.txt` was frozen to ensure future stability.

## 2. API Connectivity and Security
- **Challenge:** Managing API keys and ensuring the connection to the DeepSeek server was reliable.
- **Solution:** Implemented a secure sidebar input for the API key that stores the key only in memory (`st.session_state`). Added error handling to catch and report API timeouts or invalid keys gracefully.

## 3. Context Maintenance
- **Challenge:** Simple keyword search often missed the context surrounding a fact, leading to incomplete AI answers.
- **Solution:** Implemented **"Sliding Window" chunking** with a 150-character overlap. This ensures that even if a concept spans two chunks, both chunks share enough context for the embedding model to recognize their relationship.

## 4. UI/UX Engagement
- **Challenge:** Basic Streamlit apps can feel static and uninspiring.
- **Solution:** Built a **Premium CSS Layer** using Glassmorphism principles, custom typography (Outfit), and animated chat bubbles to provide a modern "AI-Agent" feel.
