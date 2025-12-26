import uuid
from datetime import datetime
import json
import pandas as pd
from backend.databricks.db_client import db_client

class IngestionService:
    @staticmethod
    def create_engagement(customer_name, industry, intake_data):
        """
        Normalizes intake data and persists to Delta Lake.
        """
        engagement_id = str(uuid.uuid4())
        created_at = datetime.now()
        
        # Normalize inputs into structured schema
        entry = {
            "engagement_id": engagement_id,
            "customer_name": customer_name,
            "industry": industry,
            "created_at": created_at,
            "intake_data": json.dumps(intake_data),
            "status": "DRAFT"
        }
        
        df = pd.DataFrame([entry])
        success = db_client.insert_dataframe("engagements", df)
        
        if success:
            return entry
        else:
            raise Exception("Failed to persist engagement to Delta Lake")

    @staticmethod
    def get_engagement(engagement_id):
        """Retrieves engagement metadata."""
        query = f"SELECT * FROM ps_copilot.engagements WHERE engagement_id = %s"
        results = db_client.execute_query(query, (engagement_id,))
        return results[0] if results else None
