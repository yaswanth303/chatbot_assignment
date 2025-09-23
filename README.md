# chatbot_assignment
This project implements an Agentic AI Chatbot using a combination of document processing, large language models, and agent frameworks.

## 🚀 Complete Setup Guide

### 📋 Prerequisites

<table>
<tr>
<td>

**🔧 Required Components**
- 🐳 Docker & Docker Compose
- 🦙 Ollama (Local LLM)
- 🐍 Python 3.8+ (optional)

</td>
<td>

**💻 System Requirements**
- 16GB+ RAM (recommended)
- 50GB+ disk space
- macOS/Linux/Windows

</td>
</tr>
</table>

---

## ⚡ Quick Start (5 Steps)

### 1️⃣ **Clone the repo**

```bash
https://github.com/yaswanth303/chatbot_assignment.git

```
### 2️⃣ **Ollama Setup**
This repository demonstrates how to run **Ollama** using Docker Compose.

Start Ollama server using Docker Compose

```bash
cd src\ollama_setup
docker-compose up -d
```

Verify the container is running

```bash
docker ps
```

You should see something like:
```bash
CONTAINER ID   IMAGE                    COMMAND            CREATED      STATUS        PORTS                      NAMES
25c279a5370d   ollama/ollama:latest     "/bin/ollama serve" 2 days ago   Up 2 days    0.0.0.0:11434->11434/tcp   ollama

```
Using Ollama API

Once the server is up, you can access the API endpoints:

Chat endpoint:
http://localhost:11434/api/chat

Generate endpoint:
http://localhost:11434/api/generate

Use these endpoints with any HTTP client (e.g., curl, Postman, or your Python/JS scripts).

### 3️⃣ **PostgreSQL database with pgvector Setup**
This repository demonstrates how to run a **PostgreSQL database with pgvector** extension using Docker Compose, suitable for storing vector embeddings (e.g., from LLMs or sentence transformers).

Start PostgreSQL with pgvector using Docker Compose

```bash
cd src\pg_db_setup
docker-compose up -d
```

Verify the container is running

```bash
docker ps
```

You should see something like:
```bash
CONTAINER ID   IMAGE                     COMMAND                  CREATED      STATUS       PORTS                      NAMES
87bba99c5691   ankane/pgvector:latest    "docker-entrypoint.s…"   4 days ago   Up 4 days   0.0.0.0:5432->5432/tcp     pg_db_setup-postgres-1


```

Run below script to create the db

```bash
python setup_db.py
```

Run below script for data ingestion with llama indec

```bash
cd test_scripts
python data_ingest.py
```

### 4️⃣ **Arize - Phoenix Setup**

This repository demonstrates how to run **Arize Phoenix** using Docker Compose.  
Phoenix is an open-source observability platform for LLMs and generative AI applications.


Start Arize Phoenix server using Docker Compose

```bash
cd src\pg_db_setup
docker-compose up -d
```

Verify the container is running

```bash
docker ps
```

You should see something like:
```bash
CONTAINER ID   IMAGE                       COMMAND                  CREATED      STATUS       PORTS                       NAMES
abcd1234efgh   arizephoenix/phoenix:latest "phoenix server"         2 days ago   Up 2 days   0.0.0.0:6006->6006/tcp      phoenix


```

To Push the Prompts to Phoenix, sample code can be found below:

```bash
python push_prompts_phoenix.py
```

### 5️⃣ **Deploy OpenWebUI(Local)**

This repository demonstrates how to install and run **Open WebUI** locally without Docker.  
Open WebUI is a user-friendly web interface for interacting with LLMs (e.g., Ollama, OpenAI, HuggingFace models).

Install Python dependencies

```bash
pip install open-webui
```

Start the application

```bash
open-webui serve
```

Accessing Open WebUI

Once the server is running, you can access the UI in your browser at:

👉 http://localhost:8080 (default port)


### 5️⃣ **FastAPI Service Setup (Local)**
This repository demonstrates how to set up and run a **FastAPI** application locally.  

Install dependencies

```bash
pip install -r requirements.txt
```

Run the FastAPI app

```bash
python app.py
```
Accessing the Application

Once the server is running, open your browser:

API Root: http://localhost:8000


### Procedure Start/Use the Application

#### 1.Document Processing :
When you run test_scripts/document_processing.py, you give it a folder that has PDF files. The script reads each PDF, pulls out the text, and creates a JSON file for it. In the JSON, every header from the PDF becomes a key, and the text under that header becomes the value. The output is saved in a folder of JSON files, one per PDF.

#### 2.Chunking, Ingestion:
When you run test_script/data_ingest.py, it reads the data from a JSON file. The script breaks the text into smaller chunks, creates metadata for those chunks, generates embeddings, and then pushes the processed data into the PostgreSQL database.

#### 3. Ask the question in OpenwebUI Chat window:

After all the setup is completed, you can open Open WebUI and start asking questions. It will use the processed PDFs, metadata, and embeddings stored in the database to provide relevant answers.

#### 4. Evalution of results thorugh ragas:

Evaluation data is provided in `/data/eval_dataset_ref.json`, and running `evaluation_raga.py` will generate the results.


## 🙏 Acknowledgments

- 🚢 [CrewAI](https://crewai.com) - Multi-agent orchestration
- 🦙 [LlamaIndex](https://llamaindex.ai) - Document processing & retrieval
- 🦙 [Ollama](https://ollama.ai) - Local LLM inference
- 🐘 [PostgreSQL](https://postgresql.org) + [pgvector](https://github.com/pgvector/pgvector) - Vector database
- 🌐 [OpenWebUI](https://openwebui.com) - Beautiful chat interface
- 🐦 [Arize Phoenix](https://phoenix.arize.com) - Observability & tracing

---







