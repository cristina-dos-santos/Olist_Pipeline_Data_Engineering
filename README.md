# Olist Data Pipeline

A learning project where I transcribe and study a complete data engineering
pipeline in Python, using the public Brazilian E-Commerce dataset by Olist.

## What it covers

- **Ingestion**: loading multiple CSV files with pandas
- **Validation**: converting date columns and checking data types
- **Data quality**: reports on missing values
- **Cleaning**: deduplicating geolocation data with `groupby`
- **Feature engineering**: delivery time, delay vs. estimate, late-delivery flag
- **Aggregation**: consolidating payments at order level
- **Integration**: joining 7+ tables into one analytical base
- **Visualization**: logistics performance vs. customer satisfaction

## Tech stack

Python, pandas, NumPy, Matplotlib, Seaborn, Jupyter

## Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
(~100k orders, 2016-2018). Download it from Kaggle and update `DATA_DIR`
in the notebook to your local path.

## Status

Work in progress, I'm learning Python and updating this as I go.

## Credits

Code based on the reading material "Ingestão, Análise e Manipulação de dados"
from the Modern Data Engineering postgraduate course at Universidade Europeia
Online. I'm using it to learn Python.
