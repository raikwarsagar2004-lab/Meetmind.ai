# 🧠 MeetMind

### AI Meeting Knowledge System • Enterprise RAG Platform • Production-Grade GenAI Project

> Transform meeting transcripts into a searchable organizational memory using Retrieval-Augmented Generation (RAG), structured information extraction, and hybrid semantic search.

---

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791)
![pgvector](https://img.shields.io/badge/pgvector-VectorDB-orange)
![LangChain](https://img.shields.io/badge/LangChain-RAG-success)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

</p>

---

# 🚀 Overview

Every day, organizations spend thousands of hours in meetings.

Unfortunately, valuable knowledge disappears inside recordings and transcripts.

Months later, engineers still ask:

* What was decided about authentication?
* Why was Feature X delayed?
* Who approved the architecture?
* What action items are still pending?

MeetMind solves this problem by converting unstructured meeting transcripts into a persistent, searchable organizational knowledge base powered by modern AI.

Instead of manually reading thousands of lines of transcripts, users simply ask questions in natural language.

---

# ✨ Features

## 📄 Transcript Ingestion

Supports

* TXT
* VTT
* SRT

Upload meeting transcripts through a REST API.

---

## 🔍 Hybrid Search

Combines

* Vector Search
* Full Text Search
* Reciprocal Rank Fusion (RRF)

for highly accurate retrieval.

---

## 🤖 AI-Powered Question Answering

Ask questions like:

> What decisions were made about authentication?

> What security risks were discussed?

> Which action items belong to John?

Receive grounded answers with source citations.

---

## 📌 Structured Information Extraction

Automatically extracts

* Decisions
* Action Items
* Risks
* Participants
* Deadlines

from unstructured meeting conversations.

---

## 📚 Meeting Memory

Every meeting becomes part of a long-term organizational knowledge base.

Instead of searching files...

Search organizational memory.

---

# 🏗 High-Level Architecture

```text
                         ┌────────────────────────────┐
                         │       React Frontend       │
                         └─────────────┬──────────────┘
                                       │
                                       ▼
                         ┌────────────────────────────┐
                         │        FastAPI API         │
                         └─────────────┬──────────────┘
                                       │
                  ┌────────────────────┼────────────────────┐
                  ▼                    ▼                    ▼
          Authentication        Meeting Upload       Query Service
                  │                    │                    │
                  ▼                    ▼                    ▼
          PostgreSQL DB      Processing Pipeline      Hybrid Retrieval
                                      │                    │
                                      ▼                    ▼
                           Chunking + Embeddings      Vector Search
                                      │                    │
                                      ▼                    ▼
                             Information Extraction     BM25 Search
                                      │                    │
                                      └──────────┬─────────┘
                                                 ▼
                                        GPT Response Engine
                                                 │
                                                 ▼
                                     Answer + Source Citations
```

---

# ⚙️ Technology Stack

| Layer            | Technology                       |
| ---------------- | -------------------------------- |
| Frontend         | React + TypeScript + TailwindCSS |
| Backend          | FastAPI                          |
| Database         | PostgreSQL                       |
| Vector Search    | pgvector                         |
| ORM              | SQLAlchemy                       |
| Authentication   | JWT                              |
| AI Framework     | LangChain                        |
| LLM              | OpenAI GPT-4o-mini               |
| Embeddings       | text-embedding-3-small           |
| Background Jobs  | Celery                           |
| Cache            | Redis                            |
| Testing          | Pytest                           |
| Containerization | Docker                           |
| CI/CD            | GitHub Actions                   |

---

# 🧩 System Architecture

```text
                Upload Transcript
                        │
                        ▼
              File Parsing Service
                        │
                        ▼
               Text Normalization
                        │
                        ▼
               Recursive Chunking
                        │
                        ▼
               Embedding Generation
                        │
                        ▼
              Store in PostgreSQL
                + pgvector Index
                        │
                        ▼
          Information Extraction Engine
                        │
                        ▼
     Decisions | Risks | Action Items | Participants
                        │
                        ▼
          Natural Language Query Engine
                        │
                        ▼
             Hybrid Retrieval (RRF)
                        │
                        ▼
                 LLM Answer Generation
                        │
                        ▼
            Grounded Response + Citations
```

---

# 📂 Repository Structure

```text
meetmind/

├── backend/
│
├── frontend/
│
├── scripts/
│
├── .github/
│
├── docker-compose.yml
│
└── README.md
```

---

# 📊 Processing Pipeline

```text
Meeting Transcript
        │
        ▼
File Parser
        │
        ▼
Chunking
        │
        ▼
Embedding Generation
        │
        ▼
Vector Storage
        │
        ▼
Information Extraction
        │
        ▼
Decision Database
        │
        ▼
Question Answering
        │
        ▼
Grounded Response
```

---

# 🎯 Example Query

### User

```text
What decisions were made regarding authentication?
```

### AI Response

```text
The engineering team decided to adopt JWT authentication
with refresh tokens.

Reason:
Improved scalability and stateless authentication.

Approved By:
Engineering Manager

Meeting:
Backend Architecture Review

Confidence:
0.92
```

---

# 📈 Project Roadmap

## ✅ Version 0 (Current)

* Authentication
* Transcript Upload
* PostgreSQL Storage
* REST APIs

---

## 🚧 Version 1

* Chunking
* Embeddings
* pgvector
* Hybrid Search
* RAG
* Source Citations

---

## 🔥 Version 2

* Decision Extraction
* Action Item Tracking
* Risk Detection
* Timeline Search

---

## 🚀 Version 3

* Slack Integration
* Google Meet Integration
* Zoom Integration
* Knowledge Graph
* Cross-meeting Search

---

## 🌟 Version 4

* Live Meeting Intelligence
* Real-time Decision Detection
* Live Action Item Tracking
* AI Meeting Copilot

---

# 📦 Local Development

```bash
git clone https://github.com/<username>/meetmind.git

cd meetmind

docker compose up --build
```

Backend

```
http://localhost:8000
```

Swagger

```
http://localhost:8000/docs
```

Frontend

```
http://localhost:3000
```

---

# 🧪 Testing

```bash
pytest
```

Future releases include

* Integration Tests
* RAG Evaluation
* Load Testing
* Retrieval Benchmarks

---

# 📌 Why This Project?

MeetMind is designed to demonstrate production-level software engineering and AI engineering skills.

Key concepts implemented:

* Retrieval-Augmented Generation (RAG)
* Vector Search
* Hybrid Retrieval
* Information Extraction
* REST API Design
* Async Backend Development
* PostgreSQL
* Distributed Background Processing
* JWT Authentication
* Dockerized Deployment
* CI/CD
* Evaluation Frameworks

---

# 🎓 Learning Outcomes

This project explores many of the same engineering problems solved by enterprise AI products:

* Enterprise Search
* AI Knowledge Management
* Internal Copilots
* Developer Productivity
* Meeting Intelligence
* Organizational Memory

---

# 📜 License

MIT License

---

<p align="center">

**Built to explore production-grade AI systems, modern backend engineering, and enterprise knowledge retrieval.**

⭐ If you found this project interesting, consider giving it a star.

</p>
