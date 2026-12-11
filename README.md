# ResearchRAG – Research Paper Question Answering System

## 1. Project Overview

ResearchRAG is a locally running Retrieval-Augmented Generation (RAG) application that answers questions based on information extracted from research papers in PDF format.

Traditional Large Language Models (LLMs) may generate answers using their general training knowledge, which can sometimes result in inaccurate or unsupported information.

ResearchRAG addresses this problem by retrieving relevant information from the provided research document before generating an answer. This helps produce more relevant, context-based responses with source references.

The application uses Python, Streamlit, Ollama, Qwen 2.5, and Nomic Embed Text to provide a document-grounded question-answering experience.

## 2. Objectives

- Extract meaningful text from research papers in PDF format.
- Divide extracted text into smaller, overlapping chunks.
- Generate numerical embeddings for document chunks.
- Retrieve relevant passages based on semantic similarity.
- Generate answers using only the retrieved document context.
- Display retrieved passages and their corresponding page numbers.
- Provide an honest response when the requested information is unavailable in the document.

## 3. Features

- **PDF Text Extraction:** Extracts text and page information using PyMuPDF.
- **Text Chunking:** Divides extracted text into manageable, overlapping chunks.
- **Embedding Generation:** Converts document chunks into numerical vectors using Nomic Embed Text.
- **Semantic Search:** Retrieves relevant passages using cosine similarity.
- **AI-Powered Answer Generation:** Uses Qwen 2.5 to generate answers from retrieved context.
- **Source References:** Displays source page numbers, retrieved passages, and similarity scores.
- **Hallucination Reduction:** Uses document-grounded prompting and a similarity threshold to reject unsupported questions.
- **Local Execution:** Runs using locally hosted Ollama models.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| NumPy | Numerical computations |
| Requests | Communication with Ollama API |
| Ollama | Local model execution |
| Nomic Embed Text | Text embedding generation |
| Qwen 2.5 (3B) | Answer generation |

## 5. System Architecture

The application follows a Retrieval-Augmented Generation pipeline.

1. **Document Input:** A research paper in PDF format is provided.
2. **Text Extraction:** PyMuPDF extracts text from the PDF while preserving page information.
3. **Text Chunking:** The extracted text is divided into smaller chunks with overlapping content.
4. **Embedding Generation:** Nomic Embed Text converts each chunk into a numerical vector.
5. **Question Embedding:** The user's question is converted into an embedding using the same embedding model.
6. **Similarity Search:** Cosine similarity is calculated between the question embedding and document embeddings.
7. **Passage Retrieval:** The three most relevant passages are selected.
8. **Answer Generation:** Qwen 2.5 generates an answer using the retrieved passages as context.
9. **Source Display:** The application displays the answer along with retrieved passages, page numbers, and similarity scores.

## 6. Project Structure

```text
ResearchRAG-A-Research-Paper-Question-Answering-System/
│
├── documents/
│   └── research_paper.pdf
│
├── app.py
├── extract_pdf.py
├── chunk_text.py
├── create_embeddings.py
├── retriever.py
├── rag_app.py
│
├── test_embedding.py
├── test_generation.py
│
├── chunks.json
├── embeddings.json
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Prerequisites

Before installing and running the project, make sure the following software is available:

### Software Requirements

1. **Python 3.10 or later**
   - Required to execute the application and its supporting scripts.
   - Download: https://www.python.org/downloads/

2. **Ollama**
   - Required to run the embedding and language models locally.
   - Download: https://ollama.com/

3. **Visual Studio Code (Recommended)**
   - Recommended for viewing and modifying the project source code.
   - Download: https://code.visualstudio.com/

### Hardware Requirements

- Minimum 8 GB RAM recommended.
- Sufficient disk space for the Ollama models and Python dependencies.
- Internet connection required initially to download the models and project dependencies.

## 8. Installation and Setup

Follow these steps to install and run ResearchRAG on your local machine.

### Step 1: Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/YOUR_USERNAME/ResearchRAG-A-Research-Paper-Question-Answering-System.git
```

Navigate into the project directory:

```bash
cd ResearchRAG-A-Research-Paper-Question-Answering-System
```

Replace `YOUR_USERNAME` with the GitHub username of the repository owner.

### Step 2: Create a Virtual Environment

Create an isolated Python environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Python Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

The required dependencies are:

- PyMuPDF
- Requests
- NumPy
- Streamlit

### Step 4: Install Ollama Models

Download the language model:

```bash
ollama pull qwen2.5:3b
```

Download the embedding model:

```bash
ollama pull nomic-embed-text
```

These models are used for answer generation and semantic embedding generation, respectively.

### Step 5: Start Ollama

Ensure that Ollama is running locally.

The application communicates with the Ollama API at:

```text
http://localhost:11434
```

### Step 6: Run the Application

Execute the following command from the project directory:

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local browser address.

Open the displayed address to access ResearchRAG.

## 9. Usage

1. Launch the ResearchRAG application.
2. Enter a question related to the provided research paper.
3. Click the **Generate Answer** button.
4. The system converts the question into an embedding.
5. Relevant document passages are retrieved using semantic similarity.
6. Qwen 2.5 generates an answer based on the retrieved context.
7. Review the generated answer and its source references.
8. Expand the retrieved passages to inspect the supporting document content.

If the requested information cannot be found with sufficient relevance, the application responds:

"The answer is not available in the provided document."

## 10. Sample Questions

The following questions can be used to test the application:

1. What are the main challenges of building RAG systems from PDF documents?
2. What techniques can improve information extraction from complex PDF documents?
3. What is Retrieval-Augmented Generation?
4. What are the limitations of PDF-based RAG systems?

You can also ask questions unrelated to the research paper to test the system's ability to reject unsupported queries.

## 11. Research Paper Used

**Title:** Developing Retrieval Augmented Generation (RAG) based LLM Systems from PDFs: An Experience Report

**Authors:** Ayman Asad Khan, Md Toufique Hasan, Kai Kristian Kemell, Jussi Rasku, and Pekka Abrahamsson.

**Source:** arXiv, October 2024.

Research paper: https://arxiv.org/abs/2410.15944

## 12. Limitations

- Answer quality depends on the quality of PDF text extraction and passage retrieval.
- Complex PDF layouts, scanned documents, tables, and charts may require additional preprocessing.
- The application requires locally installed Ollama models.
- Model responses may occasionally contain unsupported details despite context restrictions.
- Page references identify retrieved passages but are not independently verified for every individual claim.

## 13. Future Enhancements

- Support multiple PDF documents.
- Improve extraction from tables, images, and scanned documents.
- Implement advanced chunking strategies.
- Add more sophisticated retrieval and reranking techniques.
- Improve citation accuracy at the sentence level.
- Support additional embedding and language models.

## 14. Author

Developed as a Retrieval-Augmented Generation project using Python, Streamlit, and locally hosted AI models.