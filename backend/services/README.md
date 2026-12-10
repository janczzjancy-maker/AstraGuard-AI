# AstraGuard AI
### Autonomous AI Cyber Threat Intelligence & Adversarial Attack Simulation Platform

AstraGuard AI is an AI-powered cybersecurity platform designed to analyze security threats, assess risk levels, provide threat intelligence, and generate incident reports.

## Features

- AI-powered Threat Analysis
- Threat Detection and Risk Scoring
- Risk Classification (Low, Medium, High)
- Threat Intelligence
- Gemini AI Security Analysis
- Security Analytics Dashboard
- Threat History Tracking
- PDF Incident Report Generation
- Incident Response Recommendations

## Technology Stack

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Google Gemini API
- SQLite
- ReportLab

## Project Structure

```text
AstraGuard-AI/
├── backend/
│   ├── api/
│   ├── agents/
│   ├── core/
│   ├── rag/
│   ├── services/
│   ├── models/
│   └── utils/
├── frontend/
│   └── index.html
├── data/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/janczzjancy-maker/AstraGuard-AI.git
```

### 2. Open the Project Folder

```bash
cd AstraGuard-AI
```

### 3. Create and Activate the Environment

```bash
conda create -n astraguard python=3.11
conda activate astraguard
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_configured_model
```

Replace the placeholder with your actual API key and configured model. Never upload your API key to GitHub.

### 6. Start the Backend

```bash
uvicorn backend.main:app --reload
```

### 7. Open API Documentation

Visit:

http://127.0.0.1:8000/docs

### 8. Run the Frontend

Open `frontend/index.html` using VS Code Live Server.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/threat/analyze` | Analyze security threats |
| GET | `/api/analytics/summary` | Get analytics summary |
| GET | `/api/analytics/history` | View threat history |
| GET | `/api/reports/latest` | Download latest PDF report |

## Project Goal

To support cybersecurity analysis through AI-assisted threat assessment, threat intelligence, risk classification, and incident response recommendations.

## Author

Jancy
