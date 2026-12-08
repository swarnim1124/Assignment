# AccuKnox AI Security Engineer Assignment

Name: Swarnim Deshpande

## Assignment 1

### 1. API Data Retrieval and Storage

`fetch_books.py` fetches books from the Open Library API,
stores them in SQLite (books.db) and displays the records.

### 2. Data Processing and Visualization

`student_scores.py` calculates the average student score
and displays the scores using a bar chart with Matplotlib.
Currently, it uses mock data as a fallback.

### 3. CSV Data Import to a Database

`import_users.py` reads user details from users.csv
and inserts them into a SQLite database (users.db).

### 4. Most Complex Python Code

[PocketRAG](https://github.com/swarnim1124/PocketRAG/blob/main/backend/app/rag.py)

### 5. Most Complex Database Code

[EduCore](https://github.com/swarnim1124/Educore-backend/blob/main/modules/m_exam/schema.sql)

### Assumptions

- Open Library API is used to fetch book details.
- The number of books is limited to 10.
- Mock student scores are used since no specific
  student scores API was provided.
- Student scores are assumed to be out of 100.
- The CSV file contains sample names and email addresses.
- SQLite is used since the data is stored locally.
- Running the database scripts multiple times may
  result in duplicate records.

### How to Run

Install the dependencies:

    pip install -r requirements.txt

Run the scripts:

    python fetch_books.py
    python student_scores.py
    python import_users.py

## Assignment 2

### 1. How would I rate myself?

| Area | Rating |
| --- | --- |
| Large Language Models (LLMs) | B |
| Deep Learning | B |
| Artificial Intelligence | B |
| Machine Learning | B |

I'd give myself a B in all four areas. I understand
the basics and can write code with supervision when
I need guidance.

### 2. How would I build an LLM chatbot?

- **Chat interface and backend:** The user types a
  question in the chat interface. The backend receives
  it and manages the request.

- **Conversation history and prompt:** The backend
  combines the latest question, relevant earlier
  messages and instructions for the model.

- **Optional document search:** If the chatbot needs
  to answer from a specific set of documents, the
  backend uses a vector database to find relevant
  passages and adds them to the prompt.

- **Language model:** The LLM generates an answer
  and the backend sends it back to the chat interface.

### 3. What is a vector database, and which one would I pick?

A vector database stores embeddings, which are lists
of numbers that represent things like passages of text.
To search, I turn the question into an embedding and
look for nearby embeddings. This helps find passages
with similar meaning even when they use different words.

I'd use **ChromaDB** for a small chatbot that answers
questions from college PDFs. I can run it locally from
Python and filter results by details such as the source
document or page number. That's enough to build and
test a first version without setting up a separate
hosted database.

Reference:
[ChromaDB Documentation](https://docs.trychroma.com/docs/querying-collections/metadata-filtering)

## Assignment 3

### Project

[Advanced AI Framework for Proactive Industrial Hazard Mitigation and Safety Compliance](https://github.com/swarnim1124/ai-industrial-safety-framework)

### Why it was challenging

- Designing one incident format for different events,
  such as a missing helmet, a suspected fall or a
  sensor reading above its threshold, was challenging.

- The dashboard needed to let a supervisor review
  evidence, acknowledge an incident and mark it resolved.

- I had to think through how to test the incident
  workflow with sample events when cameras or sensors
  weren't connected.
