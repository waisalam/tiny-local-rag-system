# Terminal Memory AI Assistant

A simple local AI assistant built with:

* Python
* TinyLlama
* Sentence Transformers
* ChromaDB

This project is mainly built for learning how modern AI systems work internally using open-source models instead of paid APIs.

---

# Features

* Local AI text generation using TinyLlama
* Semantic memory using embeddings
* Long-term memory storage using ChromaDB
* Retrieval-Augmented Generation (RAG)
* Stores previous conversations
* Retrieves related memories before answering
* Fully terminal-based

---

# How It Works

## 1. User asks a question

The assistant receives your input from the terminal.

---

## 2. Text gets converted into embeddings

The project uses:

```python
all-MiniLM-L6-v2
```

from Sentence Transformers to convert text into vectors.

These vectors help the AI understand semantic meaning.

---

## 3. Memories are stored in ChromaDB

Every conversation is stored inside a vector database:

* User message
* AI response
* Embedding vectors

This allows the assistant to remember previous conversations.

---

## 4. Similar memories are retrieved

When a new question is asked:

* The new input is converted into an embedding
* ChromaDB searches for similar past conversations
* Relevant memories are injected into the prompt

This is the core concept behind RAG (Retrieval-Augmented Generation).

---

## 5. TinyLlama generates the response

The assistant uses:

```python
TinyLlama/TinyLlama-1.1B-Chat-v1.0
```

to generate answers locally on your machine.

---

# Tech Stack

* Python
* HuggingFace Transformers
* TinyLlama
* Sentence Transformers
* ChromaDB

---

# Installation

## Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

---

## Install dependencies

```bash
pip install transformers
pip install sentence-transformers
pip install chromadb
pip install torch
```

---

# Run the Project

```bash
python app.py
```

---

# Important Note

This project downloads open-source AI model weights locally.

The TinyLlama model can take several GB of storage depending on cache and dependencies.

First-time setup may take some time.

---

# Example

```text
you : which language wais loves

AI : Wais loves Python language and AI development.
```

---

# Learning Purpose

This project is built only for learning purposes.

The goal of this project was to understand:

* How LLMs work
* How embeddings work
* How vector databases work
* How memory systems are built
* How RAG pipelines work
* How AI assistants store context

---

# Future Improvements

* GPU acceleration
* Better memory ranking
* Streaming responses
* Persistent database storage
* Web UI using Next.js
* Multiple AI models working together
* Agent workflows

---

# Author

Built by Wais Alam while learning AI Engineering and open-source LLM workflows.
