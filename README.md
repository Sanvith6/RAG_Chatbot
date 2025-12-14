# Retrieval-Augmented Generation (RAG) Chatbot

**STATUS: OPERATIONAL** | **PYTHON 3.8+** | **ARCHITECTURE: RAG**

---

## � Project Overview

This Project is a specialized chatbot system capable of reading, understanding, and citing your own documents. By implementing a **Retrieval-Augmented Generation (RAG)** architecture, it solves the "black box" problem of standard AI models. Instead of relying on pre-trained knowledge that might be outdated or incorrect, this system looks up information in your provided files before generating an answer.

It is designed for accuracy, transparency, and ease of use. Whether you are analyzing financial reports, technical manuals, or legal contracts, this tool ensures the AI speaks from *your* data, not its imagination.

---

## ✨ Key Features & Capabilities

*   **Document Ingestion Engine**
    *   Supports a wide variety of formats including **PDF**, **TXT**, **DOCX**, and **Markdown**.
    *   Automatically cleans and pre-processes text to ensure high-quality data ingestion.
    *   Segments large documents into semantic chunks for precise retrieval.

*   **Advanced Semantic Search**
    *   Utilizes state-of-the-art vector embeddings to understand the *meaning* behind your query, not just keyword matching.
    *   Powered by **FAISS** (Facebook AI Similarity Search) for sub-millisecond retrieval speeds.
    *   Ranks information by relevance to ensure the most pertinent context is used.

*   **Grounded Generation**
    *   Strictly instructs the Language Model to answer using *only* the retrieved context.
    *   Provides citations for every claim, allowing users to verify the source.
    *   Virtual elimination of hallucinations (made-up facts).

*   **Comparative Analysis Tool**
    *   Includes a unique "Compare" feature to demonstrate the value of RAG.
    *   Shows the "Grounded" response side-by-side with a standard "Ungrounded" response.
    *    clearly visualizes how context improves accuracy.

*   **Modern Web Interface**
    *   Built with **Streamlit** for a responsive, clean user experience.
    *   Drag-and-drop file uploader.
    *   Real-time processing status indicators.

---

## 🛠️ Technical Architecture

The system operates in four distinct stages:

1.  **Loading**: Documents are uploaded via the UI or placed in a directory.
2.  **Indexing**: Content is split into chunks and converted into numerical vectors (embeddings).
3.  **Retrieval**: When a user asks a question, the system finds the most similar vectors in the database.
4.  **Synthesis**: The relevant text chunks + the user's question are sent to the LLM to generate a final answer.

---

## 🚀 Getting Started

Follow these steps to set up the environment and run the application.

### 1. System Prerequisites
*   **Python environment** (Version 3.8 or higher is required).
*   **Git** installed on your machine.
*   **LLM API Key** (Required for the generation step).

### 2. Installation Steps

*   **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/RAG-Chatbot.git
    cd RAG-Chatbot
    ```

*   **Set Up Virtual Environment** (Recommended)
    *   Create the environment: `python -m venv rag_env`
    *   Activate it:
        *   Windows: `rag_env\Scripts\activate`
        *   Mac/Linux: `source rag_env/bin/activate`

*   **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuration

*   **API Key Setup**
    *   The system requires an API key to access the Language Model.
    *   Create a file named `.env` in the root folder.
    *   Add your key using the variable name defined in the config (e.g., `GEMINI_API_KEY` or similar depending on the specific model driver you choose to use):
    ```env
    GEMINI_API_KEY=your_secret_key_here
    ```

### 4. Running the Application

*   **Option A: Web Interface (Recommended)**
    *   Run the following command to launch the dashboard:
        ```bash
        streamlit run demo_app.py
        ```
    *   The application will automatically open in your default web browser.

*   **Option B: Command Line Test**
    *   To verify the pipeline without the UI, you can run the demo script:
        ```bash
        python main.py
        ```

---

## 📂 Directory Structure

*   `demo_app.py`: The user-facing Streamlit application.
*   `rag_pipeline.py`: The core engine handling document logic and retrieval.
*   `llm_interface.py`: The bridge communicating with the LLM API.
*   `vector_store.py`: Manages the FAISS database operations.
*   `config.py`: Centralized configuration for models and thresholds.
*   `requirements.txt`: List of python packages required for the project.

---

## 🤝 Contribution Guidelines

We welcome contributions to improve this project!
*   **Fork** the repository.
*   Create a **Feature Branch** for your changes.
*   Submit a **Pull Request** with a detailed explanation of your improvements.

---

## 📄 License and Usage

This project is released under the **MIT License**. You are free to use, modify, and distribute this software for personal or commercial purposes.