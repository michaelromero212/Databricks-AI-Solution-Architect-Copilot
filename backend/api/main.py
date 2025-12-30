from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import uvicorn

# Import the AI engine
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ai_engine.engine import ai_engine

app = FastAPI(
    title="Databricks-AI-Solution-Architect-Copilot API",
    description="AI-powered architecture recommendations for Databricks Professional Services",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EngagementIntake(BaseModel):
    customerName: str
    industry: str
    dataSources: Optional[str] = ""
    dataVolume: Optional[str] = "Less than 1 TB"
    dataVelocity: Optional[str] = "Batch (Daily/Weekly)"
    workloads: Optional[List[str]] = []
    securityReqs: Optional[str] = ""
    timeline: Optional[str] = ""

class ArchitectureResponse(BaseModel):
    design_name: str
    summary: str
    components: List[Dict[str, str]]
    ps_best_practices: List[str]

@app.get("/")
async def root():
    return {"message": "PS Copilot API is running", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/api/generate-architecture", response_model=ArchitectureResponse)
async def generate_architecture(intake: EngagementIntake):
    """
    Generate AI-powered architecture recommendations based on engagement intake.
    Uses Groq (Llama), Gemini, or OpenAI depending on available API keys.
    """
    try:
        engagement_data = intake.dict()
        result = ai_engine.generate_recommendation(engagement_data)
        
        if not result:
            raise HTTPException(status_code=500, detail="Failed to generate architecture recommendation")
        
        return ArchitectureResponse(
            design_name=result.get("design_name", "Lakehouse Architecture"),
            summary=result.get("summary", ""),
            components=result.get("components", []),
            ps_best_practices=result.get("ps_best_practices", [])
        )
    except Exception as e:
        print(f"Error in generate_architecture: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/patterns")
async def list_patterns():
    """Return available architecture patterns from the library."""
    import json
    patterns_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "saved_patterns.json")
    
    # Base patterns
    patterns = [
        {
            "id": "medallion-lakehouse",
            "name": "Medallion Lakehouse",
            "industry": "Cross-Industry",
            "description": "Bronze-Silver-Gold architecture for progressive data refinement with Delta Lake.",
            "complexity": "Medium",
            "tags": ["Delta Lake", "ETL", "Best Practice"]
        },
        {
            "id": "realtime-analytics",
            "name": "Real-time Analytics Platform",
            "industry": "Retail",
            "description": "Streaming ingestion with Delta Live Tables for sub-minute freshness dashboards.",
            "complexity": "High",
            "tags": ["Streaming", "DLT", "Auto Loader"]
        },
        {
            "id": "ml-feature-store",
            "name": "ML Feature Store",
            "industry": "Financial Services",
            "description": "Centralized feature engineering with Unity Catalog and Feature Store integration.",
            "complexity": "High",
            "tags": ["MLflow", "Feature Store", "UC"]
        },
        {
            "id": "data-mesh",
            "name": "Data Mesh Foundation",
            "industry": "Enterprise",
            "description": "Domain-oriented data products with self-serve infrastructure and governance.",
            "complexity": "Very High",
            "tags": ["Governance", "Multi-domain", "UC"]
        }
    ]
    
    # Add saved patterns from file
    if os.path.exists(patterns_file):
        try:
            with open(patterns_file, 'r') as f:
                saved_patterns = json.load(f)
                patterns = saved_patterns + patterns
        except Exception as e:
            print(f"Error loading saved patterns: {e}")
    
    return patterns

class SavePatternRequest(BaseModel):
    customerName: str
    industry: str
    designName: str
    summary: str
    components: List[Dict[str, str]]
    bestPractices: List[str]
    workloads: Optional[List[str]] = []

@app.post("/api/patterns")
async def save_pattern(pattern: SavePatternRequest):
    """Save a new architecture pattern to the library."""
    import json
    import hashlib
    
    patterns_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "saved_patterns.json")
    
    # Generate unique ID from customer name and timestamp
    pattern_id = hashlib.md5(f"{pattern.customerName}-{pattern.designName}".encode()).hexdigest()[:12]
    
    # Determine complexity based on workloads
    complexity = "Medium"
    if pattern.workloads:
        if len(pattern.workloads) >= 3 or 'genai' in pattern.workloads:
            complexity = "High"
        elif len(pattern.workloads) >= 4:
            complexity = "Very High"
    
    # Generate tags from components
    tags = [comp.get("name", "") for comp in pattern.components[:3] if comp.get("name")]
    
    new_pattern = {
        "id": pattern_id,
        "name": pattern.designName,
        "industry": pattern.industry,
        "description": pattern.summary[:150] + "..." if len(pattern.summary) > 150 else pattern.summary,
        "complexity": complexity,
        "tags": tags,
        "customerName": pattern.customerName,
        "fullSummary": pattern.summary,
        "components": pattern.components,
        "bestPractices": pattern.bestPractices,
        "savedAt": __import__('datetime').datetime.now().isoformat()
    }
    
    # Load existing patterns
    saved_patterns = []
    if os.path.exists(patterns_file):
        try:
            with open(patterns_file, 'r') as f:
                saved_patterns = json.load(f)
        except Exception as e:
            print(f"Error loading existing patterns: {e}")
    
    # Add new pattern (avoid duplicates by ID)
    saved_patterns = [p for p in saved_patterns if p.get("id") != pattern_id]
    saved_patterns.insert(0, new_pattern)
    
    # Save to file
    try:
        with open(patterns_file, 'w') as f:
            json.dump(saved_patterns, f, indent=2)
        return {"success": True, "patternId": pattern_id, "message": "Pattern saved to library"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/metrics")
async def get_metrics():
    """Return PS impact metrics for the dashboard."""
    # Mock data for demo - in production, this would query Delta Lake
    return {
        "total_engagements": 47,
        "hours_saved": 312,
        "patterns_reused": 23,
        "avg_design_time": 2.4,
        "industry_breakdown": [
            {"label": "Retail & E-commerce", "value": 14},
            {"label": "Financial Services", "value": 11},
            {"label": "Healthcare", "value": 8},
            {"label": "Manufacturing", "value": 7},
            {"label": "Other", "value": 7}
        ],
        "workload_breakdown": [
            {"label": "Business Intelligence", "value": 32},
            {"label": "Real-time Streaming", "value": 24},
            {"label": "Machine Learning", "value": 18},
            {"label": "Generative AI", "value": 12}
        ]
    }

@app.get("/api/metrics-insights")
async def get_metrics_insights():
    """
    Generate AI-powered insights from PS metrics.
    """
    try:
        # Get metrics first
        metrics = {
            "total_engagements": 47,
            "hours_saved": 312,
            "patterns_reused": 23,
            "industry_breakdown": [
                {"label": "Retail & E-commerce", "value": 14},
                {"label": "Financial Services", "value": 11},
                {"label": "Healthcare", "value": 8},
                {"label": "Manufacturing", "value": 7}
            ]
        }
        
        result = ai_engine.generate_metrics_insights(metrics)
        return result
    except Exception as e:
        print(f"Error in get_metrics_insights: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/databricks/warehouse-status")
async def get_warehouse_status():
    """Check the live status of the SQL Warehouse."""
    try:
        from databricks.db_client import db_client
        status = db_client.get_warehouse_status()
        return {"status": status}
    except Exception as e:
        print(f"Error checking warehouse status: {e}")
        return {"status": "UNAVAILABLE"}

@app.post("/api/databricks/run-job/{job_id}")
async def run_databricks_job(job_id: str):
    """Trigger a Databricks Job."""
    from databricks.db_client import db_client
    
    # Handle placeholder from frontend
    target_job_id = job_id
    if job_id == "default_refresh_job":
        target_job_id = os.getenv("DATABRICKS_REFRESH_JOB_ID")
        
    if not target_job_id:
        raise HTTPException(status_code=400, detail="Job ID not configured")
        
    result = db_client.run_job(target_job_id)
    if result["status"] == "ERROR":
        raise HTTPException(status_code=500, detail=result["message"])
    return result


@app.get("/api/databricks/run-status/{run_id}")
async def get_run_status(run_id: str):
    """Check the status of a specific job run."""
    from databricks.db_client import db_client
    result = db_client.get_run_status(run_id)
    return result

@app.get("/api/sample-data")
async def list_sample_data():
    """List available sample engagement files for demo import."""
    import json
    sample_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "sample_data")
    
    if not os.path.exists(sample_dir):
        return {"samples": []}
    
    samples = []
    for filename in os.listdir(sample_dir):
        if filename.endswith('.json'):
            filepath = os.path.join(sample_dir, filename)
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    samples.append({
                        "id": filename.replace('.json', ''),
                        "name": data.get("customerName", filename),
                        "industry": data.get("industry", "Unknown"),
                        "filename": filename
                    })
            except Exception as e:
                print(f"Error reading {filename}: {e}")
    
    return {"samples": samples}

@app.get("/api/sample-data/{sample_id}")
async def get_sample_data(sample_id: str):
    """Get the contents of a sample engagement file."""
    import json
    sample_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "sample_data")
    filepath = os.path.join(sample_dir, f"{sample_id}.json")
    
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Sample not found")
    
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
