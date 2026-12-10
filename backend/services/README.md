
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
├── .env
└── README.md
```

## Installation

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

```bash
cd AstraGuard-AI
```

3. Create and activate the environment.

```bash
conda create -n astraguard python=3.11
conda activate astraguard
```

4. Install dependencies.

```bash
pip install -r requirements.txt
```

5. Configure your Gemini API key in the root `.env` file.

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

6. Start the backend.

```bash
uvicorn backend.main:app --reload
```

7. Open API documentation.

http://127.0.0.1:8000/docs

8. Open `frontend/index.html` using VS Code Live Server.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/threat/analyze | Analyze threats |
| GET | /api/analytics/summary | Analytics summary |
| GET | /api/analytics/history | Threat history |
| GET | /api/reports/latest | Download PDF report |

## Project Goal

To support cybersecurity analysis through AI-assisted threat assessment, threat intelligence, and incident response recommendations.

## Author

jancy
