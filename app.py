{\rtf1\ansi\ansicpg1252\cocoartf2513
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;\f1\fnil\fcharset0 AppleColorEmoji;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww10800\viewh8400\viewkind0
\pard\tx566\tx1133\tx1700\tx2267\tx2834\tx3401\tx3968\tx4535\tx5102\tx5669\tx6236\tx6803\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import streamlit as st\
import pandas as pd\
\
st.set_page_config(page_title="Inventory Analyzer", layout="wide")\
st.title("
\f1 \uc0\u55357 \u56550 
\f0  Inventory vs. Sales Analyzer")\
st.write("Upload your files to automatically calculate stock levels\'97no VLOOKUP needed.")\
\
# 1. File Uploaders\
col1, col2 = st.columns(2)\
with col1:\
    master_file = st.file_uploader("Upload Master Inventory (CSV)", type="csv")\
with col2:\
    scanned_file = st.file_uploader("Upload Scanned/Sales Data (CSV)", type="csv")\
\
if master_file and scanned_file:\
    # Load Data\
    df_master = pd.read_csv(master_file)\
    df_scanned = pd.read_csv(scanned_file)\
\
    # USER INPUT: Select the ID column (e.g., SKU or Barcode)\
    common_col = st.selectbox("Select the column to match (e.g., SKU or Barcode)", df_master.columns)\
\
    if st.button("Analyze Data"):\
        # 2. The "VLOOKUP" equivalent: Merging the data\
        # We group scans in case an item was scanned multiple times\
        df_scanned_sum = df_scanned.groupby(common_col).size().reset_index(name='Items_Sold')\
        \
        # Merge Master with Scanned\
        result = pd.merge(df_master, df_scanned_sum, on=common_col, how='left').fillna(0)\
\
        # 3. Calculations\
        # Assuming your Master has a column named 'Expected_Stock'\
        stock_col = st.selectbox("Select your 'Initial Stock' column", df_master.columns)\
        result['Current_Inventory'] = result[stock_col] - result['Items_Sold']\
        \
        # 4. Reporting Categories\
        sold_items = result[result['Items_Sold'] > 0]\
        no_inventory = result[result['Current_Inventory'] <= 0]\
        in_stock = result[result['Current_Inventory'] > 0]\
\
        # 5. Display Results\
        st.divider()\
        metrics = st.columns(3)\
        metrics[0].metric("Items Sold", len(sold_items))\
        metrics[1].metric("Still In Stock", len(in_stock))\
        metrics[2].metric("Out of Stock", len(no_inventory))\
\
        st.subheader("Final Reconciliation Report")\
        st.dataframe(result)\
\
        # 6. Download Button\
        csv = result.to_csv(index=False).encode('utf-8')\
        st.download_button("Download Report as CSV", data=csv, file_name="inventory_report.csv")}