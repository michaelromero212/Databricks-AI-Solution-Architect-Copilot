import os
import json
import uuid
from datetime import datetime
from dotenv import load_dotenv
import httpx

load_dotenv()

class ArchitectureEngine:
    """
    AI Engine for generating Databricks architecture recommendations.
    Supports multiple free LLM providers: HuggingFace, Groq, Google Gemini, OpenAI.
    """
    
    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "huggingface").lower()
        self.huggingface_api_key = os.getenv("HUGGINGFACE_API_KEY")
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        
    def generate_recommendation(self, engagement_data: dict) -> dict:
        """
        Generate architecture recommendations using the configured LLM provider.
        """
        prompt = self._build_prompt(engagement_data)
        system_prompt = """You are a Senior Databricks Solution Architect on the Professional Services team. 
You provide expert, technical, and well-justified architecture recommendations based on Databricks best practices 
including the Medallion Architecture, Unity Catalog, Delta Lake, and MLflow.

Always respond in valid JSON format with the following structure:
{
    "design_name": "A concise name for this architecture",
    "summary": "2-3 sentence executive summary of the recommended architecture",
    "components": [
        {"name": "Component Name", "description": "What it does", "justification": "Why it's recommended for this use case"}
    ],
    "ps_best_practices": ["Best practice 1", "Best practice 2", ...]
}"""
        
        try:
            return self._call_llm(system_prompt, prompt)
        except Exception as e:
            print(f"LLM API error: {e}")
            return self._generate_mock_response(engagement_data)

    def generate_metrics_insights(self, metrics_data: dict) -> dict:
        """
        Generate AI-powered insights from PS metrics.
        """
        prompt = f"Analyze these Databricks Professional Services (PS) metrics and provide 3 key executive insights:\n{json.dumps(metrics_data, indent=2)}"
        system_prompt = """You are a Principal Databricks PS Leader. 
Analyze the metrics and provide strategic insights.
Always respond in valid JSON format with the following structure:
{
    "insights": [
        {"title": "...", "content": "..."}
    ]
}"""
        try:
            return self._call_llm(system_prompt, prompt)
        except Exception as e:
            print(f"LLM API error in metrics insights: {e}")
            return {
                "insights": [
                    {"title": "Adoption Trend", "content": "Retail remains the leading sector for lakehouse adoption, accounting for 30% of total engagements."},
                    {"title": "Efficiency Gain", "content": "Standardized patterns have accelerated architecture design time by 15% this quarter."},
                    {"title": "Workload Shift", "content": "There is a significant uptick in Generative AI workloads, requiring more focused pattern development."}
                ]
            }

    def _call_llm(self, system_prompt: str, user_prompt: str) -> dict:
        """Unified method to call the configured LLM provider."""
        if self.provider == "huggingface" and self.huggingface_api_key:
            return self._call_huggingface(system_prompt, user_prompt)
        elif self.provider == "groq" and self.groq_api_key:
            return self._call_groq(system_prompt, user_prompt)
        elif self.provider == "gemini" and self.gemini_api_key:
            return self._call_gemini(system_prompt, user_prompt)
        elif self.openai_api_key:
            return self._call_openai(system_prompt, user_prompt)
        else:
            raise ValueError("No LLM provider configured with API key")

    
    def _call_huggingface(self, system_prompt: str, user_prompt: str) -> dict:
        """Call HuggingFace Inference API (free tier available)."""
        # Using Mistral-7B-Instruct - good balance of speed and quality
        model = os.getenv("HUGGINGFACE_MODEL", "mistralai/Mistral-7B-Instruct-v0.3")
        url = f"https://api-inference.huggingface.co/models/{model}"
        headers = {
            "Authorization": f"Bearer {self.huggingface_api_key}",
            "Content-Type": "application/json"
        }
        
        # Format prompt for instruction-tuned models
        full_prompt = f"<s>[INST] {system_prompt}\n\n{user_prompt} [/INST]"
        
        payload = {
            "inputs": full_prompt,
            "parameters": {
                "max_new_tokens": 2000,
                "temperature": 0.7,
                "return_full_text": False
            }
        }
        
        response = httpx.post(url, headers=headers, json=payload, timeout=60.0)
        response.raise_for_status()
        result = response.json()
        
        # Extract generated text
        generated_text = result[0]["generated_text"] if isinstance(result, list) else result["generated_text"]
        
        # Parse JSON from response
        # Try to find JSON in the response
        import re
        json_match = re.search(r'\{[\s\S]*\}', generated_text)
        if json_match:
            return json.loads(json_match.group())
        else:
            raise ValueError("No valid JSON found in HuggingFace response")
    
    
    def _call_groq(self, system_prompt: str, user_prompt: str) -> dict:
        """Call Groq API (free tier available with Llama/Mixtral models)."""
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.groq_api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama-3.3-70b-versatile",  # Fast, free model
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 2000,
            "response_format": {"type": "json_object"}
        }
        
        response = httpx.post(url, headers=headers, json=payload, timeout=30.0)
        response.raise_for_status()
        result = response.json()
        return json.loads(result["choices"][0]["message"]["content"])
    
    def _call_gemini(self, system_prompt: str, user_prompt: str) -> dict:
        """Call Google Gemini API (free tier available)."""
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.gemini_api_key}"
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{
                "parts": [{"text": f"{system_prompt}\n\n{user_prompt}"}]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 2000,
                "responseMimeType": "application/json"
            }
        }
        
        response = httpx.post(url, headers=headers, json=payload, timeout=30.0)
        response.raise_for_status()
        result = response.json()
        content = result["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(content)
    
    def _call_openai(self, system_prompt: str, user_prompt: str) -> dict:
        """Call OpenAI API."""
        from openai import OpenAI
        client = OpenAI(api_key=self.openai_api_key)
        model = os.getenv("OPENAI_MODEL_NAME", "gpt-4-turbo-preview")
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    
    def _build_prompt(self, engagement_data: dict) -> str:
        """Build the user prompt from engagement data."""
        workloads = ", ".join(engagement_data.get("workloads", [])) or "General Analytics"
        
        return f"""
Generate a Databricks architecture recommendation for this customer engagement:

**Customer:** {engagement_data.get('customerName', 'Unknown')}
**Industry:** {engagement_data.get('industry', 'Technology')}
**Data Sources:** {engagement_data.get('dataSources', 'Not specified')}
**Data Volume:** {engagement_data.get('dataVolume', 'Unknown')}
**Data Velocity:** {engagement_data.get('dataVelocity', 'Batch')}
**Workload Types:** {workloads}
**Security Requirements:** {engagement_data.get('securityReqs', 'Standard')}
**Timeline:** {engagement_data.get('timeline', 'Standard engagement')}

Provide a comprehensive Databricks Lakehouse architecture recommendation that:
1. Addresses their specific data sources and volume
2. Recommends appropriate Databricks components (Unity Catalog, Delta Lake, SQL Warehouses, Jobs, MLflow, etc.)
3. Follows the Medallion Architecture (Bronze/Silver/Gold) pattern
4. Includes specific justifications for each component choice
5. Lists 4-6 PS best practices relevant to this engagement

Output as JSON only.
"""
    
    def _generate_mock_response(self, engagement_data: dict) -> dict:
        """Generate a realistic mock response when no LLM is available."""
        customer = engagement_data.get('customerName', 'Customer')
        industry = engagement_data.get('industry', 'Technology')
        volume = engagement_data.get('dataVolume', '10-100 TB')
        velocity = engagement_data.get('dataVelocity', 'Batch')
        workloads = engagement_data.get('workloads', [])
        
        components = [
            {
                "name": "Unity Catalog",
                "description": "Centralized governance layer for all data and AI assets across workspaces",
                "justification": f"Essential for {industry} customers requiring enterprise-grade data governance, access control, and lineage tracking"
            },
            {
                "name": "Delta Lake",
                "description": "ACID-compliant storage layer with schema enforcement and time travel",
                "justification": f"Provides reliability and performance for {volume} data volumes with optimized query patterns"
            },
            {
                "name": "SQL Warehouse",
                "description": "Serverless SQL compute for BI and ad-hoc analytics workloads",
                "justification": "Enables cost-effective auto-scaling for variable analytical query patterns"
            },
            {
                "name": "Databricks Jobs",
                "description": "Orchestrated data pipelines with scheduling and monitoring",
                "justification": f"Supports {velocity.lower()} processing requirements with built-in retry logic and alerting"
            }
        ]
        
        if 'ml' in workloads or 'genai' in workloads:
            components.append({
                "name": "MLflow",
                "description": "End-to-end ML lifecycle management including experiment tracking and model registry",
                "justification": "Enables reproducible ML workflows and streamlined model deployment for production use cases"
            })
        
        if 'streaming' in workloads:
            components.append({
                "name": "Delta Live Tables",
                "description": "Declarative ETL framework for streaming and batch data pipelines",
                "justification": "Simplifies real-time data processing with automatic error handling and data quality checks"
            })
        
        return {
            "design_name": f"{industry} Lakehouse Platform",
            "summary": f"For {customer}, we recommend a modern Lakehouse architecture leveraging Delta Lake as the unified storage layer. Given the {volume} data volume and {velocity.lower()} processing requirements, this architecture provides the scalability, governance, and performance needed for enterprise workloads while maintaining cost efficiency through serverless compute options.",
            "components": components,
            "ps_best_practices": [
                "Implement Medallion Architecture (Bronze/Silver/Gold) for progressive data quality",
                "Use Unity Catalog for centralized access control and data lineage",
                "Leverage Auto Loader for efficient incremental data ingestion",
                "Configure SQL Warehouses with auto-scaling for cost optimization",
                "Implement Delta Live Tables for declarative, maintainable ETL pipelines",
                "Set up monitoring and alerting using Databricks Workflows"
            ]
        }


# Singleton instance
ai_engine = ArchitectureEngine()
