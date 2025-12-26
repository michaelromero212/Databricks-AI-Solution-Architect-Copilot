-- Databricks SQL Initialization Script for PS Copilot
-- This script creates the necessary schemas and tables for the POC.

-- CREATE SCHEMA IF NOT EXISTS ${databricks_catalog}.${databricks_schema};
-- USE SCHEMA ${databricks_catalog}.${databricks_schema};

-- 1. Engagements Table: Stores intake session metadata
CREATE TABLE IF NOT EXISTS engagements (
    engagement_id STRING NOT NULL,
    customer_name STRING,
    industry STRING,
    created_at TIMESTAMP,
    intake_data STRING, -- JSON string of all inputs
    status STRING -- e.g., 'DRAFT', 'COMPLETED'
) USING DELTA;

-- 2. Architectures Table: Stores generated AI recommendations
CREATE TABLE IF NOT EXISTS architectures (
    architecture_id STRING NOT NULL,
    engagement_id STRING NOT NULL,
    version INT,
    generated_at TIMESTAMP,
    design_json STRING, -- Structured JSON of components
    justification STRING,
    ps_recommendations STRING
) USING DELTA;

-- 3. Pattern Library: Stores reusable architecture patterns
CREATE TABLE IF NOT EXISTS pattern_library (
    pattern_id STRING NOT NULL,
    name STRING,
    description STRING,
    industry STRING,
    workload_type STRING, -- e.g., 'Streaming', 'ML', 'Lakehouse'
    complexity STRING, -- 'Low', 'Medium', 'High'
    components STRING, -- JSON list of recommended Databricks components
    metadata STRING -- Any additional tags or context
) USING DELTA;

-- 4. Metrics Table: Aggregated data for dashboards
-- This might be updated by a periodic Databricks Job
CREATE TABLE IF NOT EXISTS ps_impact_metrics (
    metric_date DATE,
    engagements_count INT,
    patterns_reused INT,
    est_hours_saved FLOAT,
    top_industry STRING
) USING DELTA;
