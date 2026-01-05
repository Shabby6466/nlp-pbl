# 02. Data Used: Source, Size, and Preprocessing

## Data Source
- **Primary Source:** User-uploaded PDF documents. These can range from academic papers and technical manuals to business reports.
- **Dynamic Content:** The system does not rely on a static dataset but creates a temporary vector database for each session.

## Data Size and Characteristics
- **Unstructured Text:** The data consists of raw text extracted from PDF files.
- **Variable Length:** The system is designed to handle multiple PDFs simultaneously, scaling from single-page documents to multi-hundred-page reports.

## Preprocessing Pipeline
To transform raw PDFs into a format suitable for AI querying, the following steps are performed:

1.  **Text Extraction:** Using the `PyPDF2` library, the system iterates through every page of the uploaded PDF to extract raw string data.
2.  **Noise Removal:** Basic filtering ensures that empty pages or non-textual elements do not interfere with the embedding process.
3.  **Text Splitting (Chunking):** 
    - **Method:** `RecursiveCharacterTextSplitter`.
    - **Chunk Size:** 1,000 characters.
    - **Chunk Overlap:** 150 characters.
    - **Rationale:** Large documents exceed the "context window" of LLMs. By splitting text into smaller fragments with overlaps, we ensure that meaning is preserved even if a sentence is cut off at the end of a chunk.
