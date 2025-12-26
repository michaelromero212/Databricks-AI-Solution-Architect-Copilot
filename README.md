# Databricks-AI-Solution-Architect-Copilot

An AI-powered assistant designed specifically for Databricks Solution Architects to accelerate engagement intake and technical architecture design.

## Features

- **Engagement Intake Builder**: Structured capture of customer data sources, workloads, and constraints.
- **AI Architecture Engine**: LLM-powered recommendations based on Databricks Professional Services best practices.
- **Delta Lake Integration**: All engagement metadata and architectural decisions persisted in Delta Lake via Unity Catalog.
- **Pattern Library**: Save and reuse gold-standard architectures across customer engagements.
- **Impact Dashboard**: Visualize PS productivity gains and adoption metrics.

## Technical Stack

- **Frontend**: React (Vite) + Lucide Icons
- **Backend**: FastAPI + Pydantic
- **AI Engine**: Supports multiple LLM providers:
  - **HuggingFace** (FREE - Recommended) - Mistral-7B-Instruct
  - **Groq** (FREE) - Llama 3.3 70B, extremely fast
  - **Google Gemini** (FREE tier available)
  - **OpenAI** (Paid)
- **Data Layer**: Databricks SQL Warehouse, Delta Lake, Unity Catalog
- **Analytics**: Dash + Plotly

## Quick Start

### 1. Clone and Setup Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables

```bash
# Copy template and edit with your credentials
cp .env.template .env
```

**For FREE LLM (Recommended for POC):**
- Sign up at [HuggingFace](https://huggingface.co/settings/tokens) for a free API token
- Set `LLM_PROVIDER=huggingface` and add your `HUGGINGFACE_API_KEY`

**Alternative FREE options:**
- **Groq** (faster): Get key at [console.groq.com](https://console.groq.com), set `LLM_PROVIDER=groq`
- **Gemini**: Get key at [aistudio.google.com](https://aistudio.google.com/apikey), set `LLM_PROVIDER=gemini`

### 3. Start the Backend

```bash
source venv/bin/activate
python -c "import uvicorn; from backend.api.main import app; uvicorn.run(app, host='0.0.0.0', port=8000)"
```

The API will be available at http://localhost:8000

### 4. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

The UI will be available at http://localhost:5173

### 5. (Optional) Databricks Setup

Run the notebook `notebooks/01_setup_environment.py` in your Databricks workspace to initialize the Delta tables.

## Demo Workflow

1. **Intake**: Open the React UI and fill out the "New Engagement" form with customer details
2. **Generate**: Click "Generate Solution Design" - the AI will analyze inputs and create a tailored architecture
3. **Review**: Examine the component recommendations and justifications
4. **Library**: Save successful architectures to the Pattern Library for reuse
5. **Metrics**: Check the Impact Dashboard for PS productivity tracking

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/api/generate-architecture` | POST | Generate AI architecture recommendation |
| `/api/patterns` | GET | List available patterns |
| `/api/metrics` | GET | Get PS impact metrics |

## Project Structure

```
├── backend/
│   ├── api/           # FastAPI routes
│   ├── ai_engine/     # LLM orchestration (Groq/Gemini/OpenAI)
│   ├── databricks/    # SQL Warehouse client
│   └── ingestion/     # Engagement intake service
├── frontend/
│   ├── src/           # React components
│   └── styles/        # Design system (CSS)
├── notebooks/         # Databricks workspace assets
├── dashboards/        # Dash/Plotly metrics app
├── requirements.txt   # Python dependencies
└── .env.template      # Environment configuration template
```

## Security

- All credentials stored in `.env` (excluded from git)
- No secrets committed to repository
- Token-based authentication for Databricks
