## 📌 Overview
This project demonstrates a **serverless data lake and analytics pipeline** on AWS.  
The pipeline ingests raw data, processes it using ETL, stores it in a structured data warehouse, and enables interactive querying and visualization.

## 🏗️ Architecture
![Architecture]([./Screenshot%202025-08-27%20113353.png](https://github.com/ashish-ravale/spotify_data_pipeline/blob/main/project_architecture.png))

### Workflow:
1. **S3 Staging**  
   - Raw data is ingested and stored in an **Amazon S3 staging bucket**.

2. **AWS Glue ETL**  
   - Data is cleaned, transformed, and structured using **AWS Glue ETL jobs**.

3. **S3 Data Warehouse (DW)**  
   - Processed data is stored in another S3 bucket acting as a **data warehouse**.

4. **AWS Glue Crawler**  
   - Crawlers catalog the processed data and create/update tables in the **AWS Glue Data Catalog**.

5. **Amazon Athena**  
   - Data can be queried interactively using **SQL queries** on Athena without any infrastructure setup.

6. **Amazon QuickSight**  
   - For building dashboards and visualizations directly on top of Athena queries.

## 🚀 Features
- Serverless architecture (no servers to manage).  
- Scalable and cost-effective data processing.  
- Supports **structured, semi-structured, and unstructured data**.  
- Enables **interactive analytics** and **visual dashboards**.  

## 🔧 Technologies Used
- **Amazon S3** - Data storage (raw + curated).  
- **AWS Glue (ETL & Crawler)** - Data transformation and cataloging.  
- **Amazon Athena** - Interactive SQL querying.  
- **Amazon QuickSight** - Business intelligence and visualization.  

## ⚙️ Setup Instructions
1. Upload raw data files into **S3 staging bucket**.  
2. Create an **AWS Glue ETL job** to transform and move data into the **S3 DW bucket**.  
3. Configure a **Glue Crawler** to update the Data Catalog.  
4. Query data using **Athena**.  
5. Connect **QuickSight** to Athena for dashboards.  

## 📊 Example Use Cases
- Sales and marketing analytics.  
- Log data analysis.  
- Customer behavior insights.  
- Financial and operational reporting.  
