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
        # Note: In a real PS engagement, we might use DBUtils or larger batch inserts.
        # For POC, we'll use parameterized inserts for simplicity.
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

# Singleton instance
db_client = DatabricksClient()
