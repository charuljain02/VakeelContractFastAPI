# ⚖️ Vakeel – AI-Powered Contract Analysis

Vakeel is an AI-powered legal contract analysis application built using **FastAPI, MongoDB, Google Gemini, and Streamlit**. It allows users to upload legal documents, extract contract content, identify important clauses, and generate AI-powered insights and potential risk assessments.

## ✨ Features

- 📄 Upload PDF and TXT legal contracts.
- 📝 Extract document text, page count, and word count.
- 🗄️ Store and retrieve contract information using MongoDB.
- 🤖 Analyze contracts using Google Gemini.
- 🔍 Identify important contractual clauses.
- ⚠️ Detect potential contractual risks.
- 💡 Generate AI-powered recommendations.
- 🚀 RESTful API development using FastAPI.
- 🎨 Interactive Streamlit dashboard.
- 🐳 Docker support for MongoDB.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| MongoDB | Database |
| PyMongo | Database integration |
| Google Gemini | AI-powered analysis |
| PyPDF2 | PDF text extraction |
| Pydantic | Data validation |
| Streamlit | Frontend |
| Requests | API communication |
| Docker | Containerization |

## 📁 Project Structure

```text
VakeelContractFastAPI/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── contracts.py
│   │   └── analysis.py
│   │
│   └── service/
│       ├── document_parser.py
│       ├── gemini_analyse.py
│       └── prompt.py
│
├── frontend/
│   └── streamlit_app.py
│
├── samples/
│   └── sample_nda.txt
│
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/charuljain02/VakeelContractFastAPI.git
cd VakeelContractFastAPI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

**Activate on Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

**Using uv:**

```bash
uv pip install -r requirements.txt
```

**Alternatively:**

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
MONGO_URI=your_mongodb_connection_string
```

Use the exact variable names configured in `app/config.py`.

Never commit your `.env` file or expose API credentials.

### 5. Start MongoDB

**Using Docker Compose:**

```bash
docker compose up -d
```

Ensure your MongoDB credentials and connection string match your application configuration.

### 6. Run the FastAPI Backend

```bash
python -m fastapi dev app/main.py
```

**Backend:**

```text
http://127.0.0.1:8000
```

**Swagger API Documentation:**

```text
http://127.0.0.1:8000/docs
```

### 7. Run the Streamlit Frontend

Open another terminal and execute:

```bash
streamlit run frontend/streamlit_app.py
```

**Frontend:**

```text
http://localhost:8501
```

---

## 🔗 API Endpoints

### Contract Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/contracts/upload` | Upload and process a contract |
| GET | `/contracts/` | Retrieve all contracts |
| GET | `/contracts/{contract_id}` | Retrieve a specific contract |

### Contract Analysis

| Method | Endpoint | Description |
|---|---|---|
| POST | `/analysis/analyse/{contract_id}` | Analyze a contract using Gemini |
| GET | `/analysis/` | Retrieve all analysis records |
| GET | `/analysis/{analysis_id}` | Retrieve a specific analysis |
| GET | `/analysis/contract/{contract_id}` | Retrieve analysis records for a contract |

---

## 🔄 Application Workflow

1. Upload a PDF or TXT contract.
2. Validate and process the uploaded document.
3. Extract contract text and document statistics.
4. Store contract information in MongoDB.
5. Select an uploaded contract for analysis.
6. Retrieve the contract text from MongoDB.
7. Send the extracted content to Google Gemini.
8. Generate structured contract insights and risk assessments.
9. Store and retrieve the generated analysis.

---

## 🚀 Future Enhancements

- Retrieval-Augmented Generation (RAG).
- Semantic search across contract documents.
- Context-aware contract question answering.
- Vector database integration.
- Enhanced risk visualization.
- User authentication and role-based access control.
- Cloud deployment and monitoring.

---

## 🔐 Security

- Store API keys and database credentials in environment variables.
- Keep `.env` and confidential documents out of version control.
- Validate uploaded file types and sizes.
- Secure database authentication and network access.

---

## ⚠️ Disclaimer

Vakeel provides AI-generated contract insights for informational purposes only. It does not replace professional legal advice or review by a qualified lawyer.

---

## 👩‍💻 Author

**Charul Jain**

B.Tech Computer Science and Engineering  
JECRC Foundation

- GitHub: [@charuljain02](https://github.com/charuljain02)

---
