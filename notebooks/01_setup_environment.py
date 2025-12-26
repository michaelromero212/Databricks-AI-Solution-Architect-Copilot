# Databricks notebook source
# MAGIC %md
# MAGIC # PS Copilot - Environment Setup
# MAGIC This notebook initializes the Delta tables required for the Databricks AI Solution Architect Copilot.

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Set these variables or use widgets if running manually
# MAGIC -- SET var.catalog = main;
# MAGIC -- SET var.schema = ps_copilot;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS ps_copilot;
# MAGIC USE ps_copilot;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Create Engagements Table
# MAGIC CREATE TABLE IF NOT EXISTS engagements (
# MAGIC     engagement_id STRING NOT NULL,
# MAGIC     customer_name STRING,
# MAGIC     industry STRING,
# MAGIC     created_at TIMESTAMP,
# MAGIC     intake_data STRING,
# MAGIC     status STRING
# MAGIC ) USING DELTA
# MAGIC TBLPROPERTIES (delta.enableChangeDataFeed = true);

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Create Architectures Table
# MAGIC CREATE TABLE IF NOT EXISTS architectures (
# MAGIC     architecture_id STRING NOT NULL,
# MAGIC     engagement_id STRING NOT NULL,
# MAGIC     version INT,
# MAGIC     generated_at TIMESTAMP,
# MAGIC     design_json STRING,
# MAGIC     justification STRING,
# MAGIC     ps_recommendations STRING
# MAGIC ) USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Create Pattern Library
# MAGIC CREATE TABLE IF NOT EXISTS pattern_library (
# MAGIC     pattern_id STRING NOT NULL,
# MAGIC     name STRING,
# MAGIC     description STRING,
# MAGIC     industry STRING,
# MAGIC     workload_type STRING,
# MAGIC     complexity STRING,
# MAGIC     components STRING,
# MAGIC     metadata STRING
# MAGIC ) USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Create Metrics Table
# MAGIC CREATE TABLE IF NOT EXISTS ps_impact_metrics (
# MAGIC     metric_date DATE,
# MAGIC     engagements_count INT,
# MAGIC     patterns_reused INT,
# MAGIC     est_hours_saved FLOAT,
# MAGIC     top_industry STRING
# MAGIC ) USING DELTA;
