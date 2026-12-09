# import libraries
import pandas as pd #for working with tabular data
import numpy as np #for numerical and mathematical operations
import matplotlib.pyplot as plt #for creating data visualization
import seaborn as sns #for statistical data visualization
from pathlib import Path #for working with file and directory paths

sns.set_theme(style="whitegrid") #sets the chart theme to a white backgroung with gride lines
pd.set_option("display.max_columns", 120) #set the maximum number of the columns displayed by pandas
pd.set_option("display.width", 160) #set the display width to 160 caracters 

DATA_DIR = Path("C:/Users/chris/Documentos/GitHub/Olist_Pipeline_Data_Engineering/data") #directory containing the data files

customers = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv") 
geolocation = pd.read_csv(DATA_DIR / "olist_geolocation_dataset.csv") 
order_items = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv") 
order_payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv") 
order_reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv") 
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv") 
products = pd.read_csv(DATA_DIR / "olist_products_dataset.csv") 
sellers = pd.read_csv(DATA_DIR / "olist_sellers_dataset.csv") 
category_translation = pd.read_csv(DATA_DIR / "product_category_name_translation.csv") 

print("All datasets loaded successfully!") 

