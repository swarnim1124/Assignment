# Assignment

## 1. API Data Retrieval and Storage
`fetch_books.py` fetches books from the Open Library API, stores them in SQLite (`books.db`), and prints them.

## 2. Data Processing and Visualization
`student_scores.py` fetches student scores, calculates the average, and shows a bar chart.

## 3. CSV Data Import to a Database
`import_users.py` reads `users.csv` and inserts the users into SQLite (`users.db`).

## 4. Most complex Python code

[PocketRAG document assistant (rag.py)](https://github.com/swarnim1124/PocketRAG/blob/main/backend/app/rag.py)

## 5. Most complex database code

[EduCore examination schema (schema.sql)](https://github.com/swarnim1124/Educore-backend/blob/main/modules/m_exam/schema.sql)

## Run

    pip install -r requirements.txt
    python fetch_books.py
    python student_scores.py
    python import_users.py

## Assignment 2

### 1. How would I rate myself?

| Area | Rating |
| --- | --- |
| Large language models (LLMs) | B |
| Deep learning | B |
| Artificial intelligence | B |
| Machine learning | B |

I’d give myself a B in all four areas. I understand the basics and can write code with supervision when I need guidance.

### 2. How would I build an LLM chatbot?

- **Chat interface and backend.** The user types a question in the chat interface. The backend receives it and manages the request.
- **Conversation history and prompt.** The backend combines the latest question, relevant earlier messages, and instructions for the model.
- **Optional document search.** If the chatbot needs to answer from a specific set of documents, the backend uses a vector database to find relevant passages and adds them to the prompt.
- **Language model.** The LLM generates an answer, and the backend sends it back to the chat interface.

### 3. What is a vector database, and which one would I pick?

A vector database stores embeddings, which are lists of numbers that represent things like passages of text. To search, I turn the question into an embedding and look for nearby embeddings. This helps find passages with similar meaning even when they use different words.

I’d use **ChromaDB** for a small chatbot that answers questions from college PDFs. I can run it locally from Python and filter results by details such as the source document or page number. That’s enough to build and test a first version without setting up a separate hosted database. [Chroma metadata filtering docs](https://docs.trychroma.com/docs/querying-collections/metadata-filtering)

## Assignment 3

[Advanced AI Framework for Proactive Industrial Hazard Mitigation and Safety Compliance](https://github.com/swarnim1124/ai-industrial-safety-framework)

- Designing one incident format for different events, such as a missing helmet, a suspected fall, or a sensor reading above its threshold, was challenging.
- The dashboard needed to let a supervisor review evidence, acknowledge an incident, and mark it resolved.
- I had to think through how to test the incident workflow with sample events when cameras or sensors weren’t connected.
