import os
import pandas as pd
from databricks import sql
from dotenv import load_dotenv

load_dotenv()

class DatabricksClient:
    def __init__(self):
        self.server_hostname = os.getenv("DATABRICKS_HOST", "").replace("https://", "")
        self.http_path = os.getenv("DATABRICKS_SQL_HTTP_PATH")
        self.access_token = os.getenv("DATABRICKS_TOKEN")
        self.catalog = os.getenv("DATABRICKS_CATALOG", "main")
        self.schema = os.getenv("DATABRICKS_SCHEMA", "ps_copilot")

    def execute_query(self, query, params=None):
        """Executes a SQL query and returns results as a list of dictionaries."""
        try:
            with sql.connect(
                server_hostname=self.server_hostname,
                http_path=self.http_path,
                access_token=self.access_token
            ) as connection:
                with connection.cursor() as cursor:
                    cursor.execute(query, params)
                    result = cursor.fetchall()
                    columns = [desc[0] for desc in cursor.description]
                    return [dict(zip(columns, row)) for row in result]
        except Exception as e:
            print(f"Error executing query: {e}")
            return []

    def insert_dataframe(self, table_name, df):
        """Inserts a pandas DataFrame into a Databricks table."""
        if df.empty:
            return

        columns = ", ".join(df.columns)
        placeholders = ", ".join(["%s"] * len(df.columns))
        query = f"INSERT INTO {self.catalog}.{self.schema}.{table_name} ({columns}) VALUES ({placeholders})"
        
        try:
            with sql.connect(
                server_hostname=self.server_hostname,
                http_path=self.http_path,
                access_token=self.access_token
            ) as connection:
                with connection.cursor() as cursor:
                    for _, row in df.iterrows():
                        cursor.execute(query, tuple(row))
            return True
        except Exception as e:
            print(f"Error inserting data: {e}")
            return False

    def get_warehouse_status(self):
        """Gets the status of the SQL Warehouse using Databricks REST API."""
        import httpx
        
        warehouse_id = os.getenv("DATABRICKS_WAREHOUSE_ID")
        if not warehouse_id:
            return "UNKNOWN (ID missing)"

        try:
            url = f"https://{self.server_hostname}/api/2.0/sql/warehouses/{warehouse_id}"
            headers = {"Authorization": f"Bearer {self.access_token}"}
            
            response = httpx.get(url, headers=headers, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                return data.get("state", "UNKNOWN")
            return f"ERROR: {response.status_code}"
        except Exception as e:
            return f"EXCEPTION: {str(e)}"

    def run_job(self, job_id):
        """Triggers a Databricks Job run using REST API."""
        import httpx

        try:
            url = f"https://{self.server_hostname}/api/2.1/jobs/run-now"
            headers = {"Authorization": f"Bearer {self.access_token}"}
            payload = {"job_id": int(job_id)}
            
            response = httpx.post(url, headers=headers, json=payload, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                return {"status": "SUCCESS", "run_id": data.get("run_id")}
            return {"status": "ERROR", "message": f"API Error {response.status_code}: {response.text}"}
        except Exception as e:
            return {"status": "EXCEPTION", "message": str(e)}

    def get_run_status(self, run_id):
        """Gets the status of a specific job run using REST API."""
        import httpx

        try:
            url = f"https://{self.server_hostname}/api/2.1/jobs/runs/get"
            headers = {"Authorization": f"Bearer {self.access_token}"}
            params = {"run_id": int(run_id)}
            
            response = httpx.get(url, headers=headers, params=params, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                state = data.get("state", {})
                return {
                    "life_cycle_state": state.get("life_cycle_state"),
                    "result_state": state.get("result_state")
                }
            return {"status": "ERROR", "message": f"API Error {response.status_code}"}
        except Exception as e:
            return {"status": "EXCEPTION", "message": str(e)}



# Singleton instance
db_client = DatabricksClient()
