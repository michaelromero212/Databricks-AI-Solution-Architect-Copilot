# Databricks AI Solution Architect Copilot

An AI-powered assistant designed specifically for Databricks Solution Architects to accelerate engagement intake and technical architecture design.

![Dashboard](docs/screenshots/dashboard.png)

## Overview

The **Databricks AI Solution Architect Copilot** is a specialized tool developed to streamline the pre-sales and engagement delivery lifecycle for Databricks Professional Services. By leveraging Large Language Models (LLMs) and Databricks' best practices, it helps architects quickly translate customer requirements into robust, scalable Lakehouse architectures.

## Visual Overview

### 1. Engagement Intake
Capture customer context through a streamlined intake form. Use **Import Sample** to quickly load pre-configured demo engagements, or manually enter customer details, data sources, workload types, and compliance requirements.

![Intake Form](docs/screenshots/intake_form.png)

**With Sample Data Imported:**
![Intake Form Filled](docs/screenshots/intake_form_filled.png)

### 2. Solution Design Generation
AI-powered architecture recommendations featuring component justifications, PS best practices, and engagement details. **Save to Library** preserves patterns for future reuse.

![Solution Design](docs/screenshots/solution_design.png)

### 3. Pattern Library
Browse saved architecture patterns alongside curated templates. Patterns saved from engagements are marked with a "Saved" badge and appear at the top.

![Pattern Library](docs/screenshots/pattern_library.png)

### 4. Impact Dashboard
Track productivity metrics, industry breakdown, and workload distribution. Includes live SQL Warehouse status and AI-generated insights.

![Impact Dashboard](docs/screenshots/dashboard.png)

## Features

- **Structured Engagement Intake**: specialized forms for capturing industry-specific data constraints and technical requirements.
- **AI Architecture Engine**: Dynamic generation of tailored solution designs using state-of-the-art LLMs (Mistral, Llama 3, Gemini).
- **Automated Documentation**: Generates architectural summaries and component-level justifications.
- **Best Practices Integration**: Incorporates Databricks Medallion architecture and Unity Catalog governance by default.
- **Pattern Reuse**: Centralized repository for saving and discovering high-impact architectural patterns.
- **Productivity Analytics**: Visualize hours saved and design efficiency through the Impact Dashboard.

## Technical Stack

- **Frontend**: React 18, Vite, Tailwind CSS, Lucide Icons, Recharts
- **Backend**: FastAPI (Python 3.10+), Pydantic v2
- **AI Engine**: LangChain-based orchestration supporting:
  - **HuggingFace** (Mistral-7B-Instruct)
  - **Groq** (Llama 3.3 70B)
  - **Google Gemini**
- **Data Layer**: 
  - **Primary**: Databricks SQL Warehouse, Delta Lake, Unity Catalog
  - **Local (Optional)**: SQLite / ChromaDB for POC environments
- **DevOps**: Docker ready, GitHub Actions CI/CD

## Quick Start

### 1. Clone and Setup Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables

```bash
# Copy template and edit with your credentials
cp .env.template .env
```

**Recommended Configuration (Free LLM):**
- Get a free token at [HuggingFace](https://huggingface.co/settings/tokens).
- Set `LLM_PROVIDER=huggingface` in your `.env`.

### 3. Launch Application

**Backend:**
```bash
source venv/bin/activate
python -c "import uvicorn; from backend.api.main import app; uvicorn.run(app, host='0.0.0.0', port=8000)"
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173` to start using the Copilot.

## Project Structure

```
├── backend/
│   ├── api/           # FastAPI routes and endpoint handlers
│   ├── ai_engine/     # LLM orchestration and prompt engineering
│   ├── databricks/    # Databricks SQL Warehouse & Unity Catalog integration
│   └── ingestion/     # Core logic for handling engagement intake
├── frontend/
│   ├── src/           # React component architecture
│   │   ├── components/ # Reusable UI modules
│   │   └── pages/      # Main application views
│   └── styles/        # CSS design system (Tailwind + Custom)
├── docs/              # Project documentation and screenshots
├── notebooks/         # Databricks-native setup and maintenance notebooks
└── requirements.txt   # Backend Python dependencies
```

## Security & Governance

- **Credential Management**: Environment variables via `.env`.
- **Data Privacy**: No customer data is stored in the LLM provider; metadata is persisted in customer-owned Delta Lake.
- **Access Control**: Integrates with Unity Catalog for fine-grained security.
