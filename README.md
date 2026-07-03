---
title: Portfolio
emoji: 🌍
colorFrom: pink
colorTo: pink
sdk: docker
pinned: false
---

# 🤖 ResuME – RAG-Based AI Assistant

A personalized AI-powered assistant built for my portfolio using **Retrieval-Augmented Generation (RAG)**, semantic similarity, and a fine-tuned **T5 model**.

The system, called **ResuME**, answers questions about my background, education, skills, projects, certifications, interests, and other portfolio-related information. It retrieves relevant information from a custom Q&A dataset using semantic similarity and generates personalized responses through a fine-tuned T5 model.

## ✨ Overview

ResuME is designed as a personalized RAG-based chatbot that combines:

- Custom Q&A dataset
- Semantic question matching
- Sentence embeddings
- Similarity-based retrieval
- Fine-tuned T5 response generation
- Similarity threshold filtering
- Personalized portfolio knowledge
- FastAPI backend
- Docker-based deployment

The system retrieves the most relevant information for a user query before passing the retrieved context to the fine-tuned generation model.

## 🧠 How It Works

```text
User Question
      │
      ▼
┌──────────────────────┐
│ Sentence Transformer │
│  Generate Embedding  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Semantic Retrieval  │
│ Compare with Dataset │
│     Embeddings       │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Similarity Threshold │
│       ≥ 0.5          │
└──────────┬───────────┘
           │
     ┌─────┴─────┐
     │           │
   Match       No Match
     │           │
     ▼           ▼
┌────────────┐  ┌────────────────┐
│ Retrieved  │  │ Fallback       │
│  Context   │  │ Response       │
└─────┬──────┘  └────────────────┘
      │
      ▼
┌──────────────────────┐
│  Fine-Tuned T5 Model │
│ Generate Personalized│
│      Response        │
└──────────┬───────────┘
           │
           ▼
     Final Response
```

The retrieval stage ensures that the generation model receives relevant information instead of generating responses without portfolio-specific context.

## 🔄 RAG Pipeline

A typical request follows this pipeline:

```text
1. User sends a question
          ↓
2. Question is converted into an embedding
          ↓
3. Embedding is compared with dataset embeddings
          ↓
4. Most semantically similar entry is identified
          ↓
5. Similarity score is checked against threshold
          ↓
6. Relevant context is retrieved
          ↓
7. Fine-tuned T5 model generates a response
          ↓
8. API returns the final answer
```

For example:

```text
"What are Harshith's skills?"
          ↓
Sentence Transformer
          ↓
Question Embedding
          ↓
Semantic Similarity Search
          ↓
Relevant Dataset Entry
          ↓
Fine-Tuned T5 Model
          ↓
Personalized Response
```

## 🔎 Semantic Retrieval

ResuME uses sentence embeddings to understand the semantic meaning of user questions.

Instead of relying only on exact keyword matching, semantically similar questions can retrieve relevant information.

For example:

```text
User Question:
"What technologies does he know?"

Dataset Question:
"What are Harshith's technical skills?"
```

Even though the wording differs, semantic similarity allows the system to identify the relationship between the questions.

## 📊 Custom Q&A Dataset

The knowledge base is built from a custom dataset containing personalized information about me.

The dataset includes information related to:

- Personal background
- Education
- Technical skills
- Programming languages
- Projects
- Certifications
- Achievements
- Hobbies
- Interests
- Career goals
- Contact information
- ResuME itself

The original dataset follows a question-answer structure such as:

```json
{
  "question": "What are his skills?",
  "answer": "His skills include machine learning, NLP, programming, web development, and other technologies."
}
```

This custom dataset provides portfolio-specific knowledge for retrieval and model training.

## 🧩 Retrieval Strategy

The retrieval process compares the user query embedding against precomputed dataset embeddings.

```text
User Query
    │
    ▼
Query Embedding
    │
    ▼
Compare Against
Dataset Embeddings
    │
    ▼
Highest Similarity Score
    │
    ▼
Threshold Check
```

The system uses a similarity threshold of:

```text
0.5
```

If the best match meets the threshold, the relevant information is used for response generation.

If no suitable match is found, the system returns a fallback response rather than forcing an unrelated answer.

## 🧠 Fine-Tuned T5 Model

The generation component uses a fine-tuned **T5 model**.

The model was fine-tuned for personalized question-answering based on the custom portfolio dataset.

Its role is to:

- Receive relevant retrieved information
- Generate personalized responses
- Produce natural answers
- Keep responses aligned with portfolio knowledge

This combines retrieval with generation rather than relying only on direct dataset lookup.

## 🛡️ Fallback Handling

When the semantic similarity score does not meet the required threshold, ResuME avoids using an unrelated dataset entry.

The flow becomes:

```text
User Question
      │
      ▼
Semantic Search
      │
      ▼
Best Score < 0.5
      │
      ▼
Fallback Response
```

This helps reduce irrelevant responses for unsupported questions.

## 🚀 Tech Stack

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### AI & NLP

- Hugging Face Transformers
- Fine-tuned T5
- Sentence Transformers
- Semantic Similarity
- Sentence Embeddings
- Retrieval-Augmented Generation (RAG)
- Natural Language Processing

### Models

- `t5-small`
- `all-MiniLM-L6-v2`

### Machine Learning

- PyTorch
- SentencePiece

### NLP Processing

- spaCy
- `en_core_web_sm`

### Deployment

- Docker
- Hugging Face Spaces

## 🌐 API

### Chat

```http
POST /chat
```

Request:

```json
{
  "message": "What are Harshith's skills?"
}
```

Example response:

```json
{
  "answer": "Harshith has experience in machine learning, NLP, programming, and full-stack development."
}
```

> The exact API response structure depends on the backend response schema.

## 💬 Example Questions

You can ask ResuME questions such as:

- Who is Harshith?
- What did he study?
- What are his technical skills?
- What programming languages does he know?
- What projects has he worked on?
- Tell me about his certifications.
- What are his achievements?
- What are his hobbies?
- What are his strengths?
- What motivates Harshith?
- How can I contact him?
- What is ResuME?
- Who created ResuME?

## ⚙️ Local Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <your-repository-name>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn main:app --reload
```

The API will typically be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🐳 Docker Deployment

The project is configured for Docker-based deployment.

Build the image:

```bash
docker build -t resume-rag .
```

Run the container:

```bash
docker run -p 7860:7860 resume-rag
```

## 🤗 Hugging Face Spaces

The project is deployed as a Docker-based Hugging Face Space.

The Docker container runs the FastAPI backend and exposes the application through the Space environment.

### Live Backend

```text
https://harshith1817-portfolio.hf.space
```

## 🔐 Security

Sensitive configuration should be managed through environment variables and deployment secrets.

Files such as the following should not be committed when they contain sensitive information:

```text
.env
__pycache__/
*.pyc
```

## 🗺️ Evolution of ResuME

ResuME originally started as a personalized AI assistant built using:

- Custom Q&A data
- Sentence Transformer embeddings
- Semantic similarity retrieval
- Fine-tuned T5 generation
- RAG-based response flow

The project later evolved into a separate **agent-based architecture** with:

- AI planning
- Dynamic tool selection
- Multi-source retrieval
- GitHub integration
- Resume parsing
- Portfolio source parsing
- Structured personal profile data
- LLM-powered conversational responses

This RAG implementation represents the original retrieval-and-generation architecture of ResuME.

## 🔮 Future Improvements

Potential improvements for the RAG architecture include:

- Vector database integration
- Larger and more diverse knowledge base
- Improved embedding models
- Multi-document retrieval
- Top-k context retrieval
- Better reranking strategies
- Persistent vector storage
- Improved fallback handling
- Retrieval evaluation metrics
- Automated dataset updates

## 👨‍💻 Author

**Bhargav Sri Harshith Chintakindi**

AI and Data Science graduate focused on building practical AI systems, intelligent assistants, machine learning solutions, and full-stack AI applications.

## 📄 License

This project is intended for portfolio, learning, and demonstration purposes.