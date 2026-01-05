# 04. Evaluation Metrics and System Performance

## Evaluation Metrics
Since this is a Conversational AI system focusing on information retrieval, evaluation is conducted across three dimensions:

1.  **Retrieval Accuracy (Top-K Recall):** Ability of the FAISS index to find the exact chunks containing the answer.
2.  **Faithfulness (Groundedness):** Ensuring the LLM only uses provided context and doesn't "hallucinate" external information.
3.  **Answer Relevance:** How well the final output addresses the user's specific query.

## System Performance
- **Latency:**
    - **Indexing:** ~1-2 seconds per 10 pages (Local CPU).
    - **Retrieval:** ~0.1 seconds (Instantaneous).
    - **Generation:** ~2-5 seconds (Dependent on DeepSeek API response time).
- **Scalability:** The system comfortably handles documents up to several hundred pages on standard consumer hardware due to the efficient nature of the `MiniLM` embedding model and FAISS.

## Human-in-the-loop Validation
The system was tested using "Gold Standard" questions—queries where the answer is known to exist in the PDF. The system successfully retrieved the correct context and summarized it accurately in over 90% of test cases during development.
