# 🚇 MTA Daily Ridership Analysis & Forecasting (2020–2024)

**Python • PostgreSQL • Power BI • Excel • Tableau**

## 📌 Project Overview

The **MTA Daily Ridership Analysis & Forecasting** project is a comprehensive data analytics project focused on exploring public transportation usage and traffic patterns across New York City.

The project uses daily ridership data published by the Metropolitan Transportation Authority (MTA), covering seven transportation services from March 2020 to October 2024.

The main goal is to understand how public transportation was affected by the COVID-19 pandemic, track the recovery of different transportation services, identify significant trends, and forecast future ridership patterns.

By combining SQL, Python, Excel, Power BI, and Tableau, the project transforms raw transportation data into meaningful insights, predictive analysis, and interactive visual reports.

## 🎯 Project Objectives

The project aims to achieve the following objectives:

- Analyze daily ridership trends across MTA transportation services.
- Investigate the impact of COVID-19 on public transportation.
- Evaluate transportation recovery compared to pre-pandemic levels.
- Calculate Year-over-Year (YOY) changes and growth rates.
- Compare recovery performance across transportation services.
- Identify seasonal patterns and changes in transportation demand.
- Detect unusual observations and analyze outliers.
- Perform forecasting using Python to explore future ridership trends.
- Develop interactive dashboards and meaningful visualizations.
- Support data-driven insights through analytical reporting.

## 📂 Dataset Description

The project is based on the MTA Daily Ridership dataset.

The original dataset contains **1,706 daily records** covering the period from **March 2020 to October 2024**.

### 🚉 Transportation Services

The analysis covers seven major transportation services:

1. Subway
2. Bus
3. Long Island Rail Road (LIRR)
4. Metro-North Railroad
5. Access-A-Ride
6. Bridges and Tunnels
7. Staten Island Railway

### 📊 Dataset Information

The dataset includes:

- Daily ridership and traffic counts.
- Pre-pandemic comparison percentages.
- Daily and monthly date attributes.
- Transportation recovery indicators.
- Ridership distribution and service-level information.

**Important Note:**

The dataset starts in March 2020, so actual daily pre-pandemic records are not available. Recovery analysis relies on the comparable pre-pandemic percentages provided by the original MTA dataset.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data exploration, organization, and dashboard development |
| PostgreSQL | Database implementation, SQL queries, filtering, and aggregation |
| Python | Data exploration, cleaning, EDA, and forecasting |
| Pandas | Data manipulation and preprocessing |
| Power BI | Data modeling, DAX calculations, analysis, and interactive dashboards |
| Tableau | Data visualization and interactive dashboard development |
| GitHub | Project documentation and version control |
| Google Drive | Project files and resource sharing |

## ⚙️ Project Workflow

The project followed a structured data analytics workflow, starting with raw data exploration and ending with interactive dashboards and forecasting.

### 📥 1. Data Collection

Collected the MTA Daily Ridership dataset containing daily transportation statistics.

The dataset includes seven transportation services and their corresponding pre-pandemic comparison percentages.

### 🔍 2. Data Understanding & Exploration

The initial exploration focused on understanding the dataset structure and identifying the most important analytical variables.

Main activities included:

- Exploring dataset dimensions and columns.
- Understanding data types and date formats.
- Examining missing values and unusual observations.
- Identifying relationships between transportation services.
- Reviewing available recovery indicators.

### 🧹 3. Data Preparation & Data Modeling

The dataset was prepared and organized to support analysis and visualization.

The project uses a structured data model consisting of:

| Table | Description |
|---|---|
| Fact_Daily_Service | Daily ridership and traffic values for each service |
| Dim_Service | Transportation service names, groups, and measurement types |
| Dim_Date | Date attributes including year, month, quarter, season, and day type |
| Metrics | Intended for analytical metrics and calculations |

The Fact and Dimension tables help organize the data and support time-based and service-level analysis.

### 🐍 4. Python Data Analysis & Forecasting

Python was used for data exploration and predictive analysis.

**Data Analysis Activities:**

- Loading and exploring datasets using Pandas.
- Examining data distributions.
- Identifying trends and patterns.
- Detecting and investigating outliers.
- Preparing data for forecasting.

**Forecasting Activities:**

- Analyzing historical ridership behavior.
- Exploring changes in transportation demand over time.
- Studying trends and potential seasonal patterns.
- Building forecasting models to estimate future ridership.
- Evaluating predicted trends against historical data.

Forecasting adds a predictive perspective to the project beyond traditional historical analysis.

### 🗄️ 5. SQL Analysis – PostgreSQL

PostgreSQL was used to explore and analyze the transportation dataset through SQL.

Key activities included:

- Importing and querying datasets.
- Filtering and sorting records.
- Using aggregate functions.
- Grouping data by transportation services and dates.
- Analyzing daily and monthly ridership.
- Extracting analytical results to support the project objectives.

### 📐 6. Power BI Data Modeling & DAX

Power BI was used to build the analytical data model and develop interactive reports.

Main activities included:

- Creating relationships between Fact and Dimension tables.
- Organizing the data model.
- Developing DAX measures for analytical calculations.
- Calculating key performance indicators.
- Analyzing YOY changes and growth rates.
- Measuring recovery percentages.
- Comparing transportation services.
- Creating dynamic calculations for interactive analysis.

### 📊 7. Dashboard Development

The project uses multiple visualization tools to present the analysis from different perspectives.

**Excel Dashboard**

Used for organizing and presenting important transportation statistics through visual reports.

**Power BI Dashboard**

Used for interactive analysis, KPI monitoring, DAX calculations, and comparing transportation recovery trends.

**Tableau Dashboard**

Used to create interactive visualizations and explore ridership patterns across different transportation services.

## 📏 Key Performance Indicators (KPIs)

The analysis focuses on several important performance indicators:

| KPI | Description |
|---|---|
| Total Daily Ridership | Total recorded daily transportation ridership |
| Average Ridership | Average ridership across selected periods |
| Recovery Percentage | Ridership or traffic compared to pre-pandemic reference levels |
| YOY Change | Difference between current and previous year's values |
| YOY Growth Rate | Percentage change compared to the previous year |
| Recovery Ranking | Comparison of recovery performance across services |
| Pre-Pandemic Difference | Difference from comparable pre-pandemic levels |
| Forecasted Ridership | Estimated future transportation demand |

## 🤖 Forecasting & Predictive Analysis

One of the important parts of this project is using Python for forecasting.

Instead of focusing only on historical data, forecasting helps explore possible future transportation trends.

The analysis focuses on:

- Historical ridership patterns.
- Changes in transportation demand.
- Long-term trends.
- Potential future ridership levels.
- Forecasting comparisons across transportation services.

The forecasting results provide additional analytical insights that complement the Power BI and Tableau dashboards.

## 📈 Expected Analytical Insights

The project aims to answer important questions, including:

- How did COVID-19 affect public transportation usage?
- Which transportation services experienced the strongest recovery?
- How did ridership change between 2020 and 2024?
- Which services are closest to their pre-pandemic levels?
- How do weekday and weekend ridership patterns differ?
- Which transportation services have higher annual growth rates?
- What future ridership patterns can be expected based on historical trends?

## 👥 Team Members & Responsibilities

| Team Member | Responsibilities |
|---|---|
| **Fatma Sayed** | (Team Leader), Project leadership, presentation, documentation, Power BI visualization, and data exploration using Python |
| **Aya Kourany** | Power BI data modeling, SQL analysis, and forecasting using Python |
| **Fatma Osama** | Data cleaning, data preparation, and Excel dashboard development |
| **Mohamed Moumen** | Tableau visualization and dashboard development |

## 👩‍🏫 Instructor

**Fatima Ehab Farouk**


## 📂 Project Resources

Explore the project dashboards and access all related files through the links below:

### 🤖 Forecasting Dashboard
An interactive dashboard for exploring MTA ridership forecasting results.

🔗 [Open Forecasting Dashboard](https://mta-forecast-syc9zs4pujnwbr697ctyqk.streamlit.app/)

### 📁 Google Drive – Project Files
Access the complete project materials, including datasets, analysis files, dashboards, and reports.

🔗 [Open Google Drive Folder](https://drive.google.com/drive/folders/1QgqaMcvzNl5xW6pUWvccDULZfH0LPjIQ)

## ⏳ Project Status

**Status: In Progress**

## 🚀 Project Outcome

The project aims to transform raw MTA transportation data into a complete data analytics solution combining:

- Structured and organized datasets.
- SQL-based data exploration and analysis.
- Python-based exploratory analysis and forecasting.
- Power BI data modeling and DAX measures.
- Interactive Excel, Power BI, and Tableau dashboards.
- Analytical insights into transportation recovery and future trends.

Through this project, we apply practical data analytics skills to a real-world transportation dataset and explore how historical data can support better understanding of public transportation demand.

---

**MTA Daily Ridership Analysis & Forecasting Team**
