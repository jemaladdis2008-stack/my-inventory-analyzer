import streamlit as st
import pandas as pd

st.set_page_config(page_title="Inventory Analyzer", layout="wide")
st.title("📦 Inventory vs. Scans Analyzer")

# 1. File Uploaders
master_file = st.file_uploader("Upload Master Stock (CSV)", type="csv")
scans_file = st.file_uploader("Upload Scanned Items (CSV)", type="csv")

if master_file and scans_file:
    df_master = pd.read_csv(master_file)
    df_scans = pd.read_csv(scans_file)
    
    # 2. Select the ID Column (e.g., SKU or Barcode)
    sku_col = st.selectbox("Select the SKU/Barcode column", df_master.columns)
    stock_col = st.selectbox("Select your 'Opening Stock' column", df_master.columns)
    
    if st.button("Analyze Inventory"):
        # 3. Process the math: count occurrences of each SKU in the scans file
        scan_counts = df_scans[sku_col].value_counts().reset_index()
        scan_counts.columns = [sku_col, 'Items_Sold']
        
        # Merge scan counts with the master list and calculate Current Stock
        result = pd.merge(df_master, scan_counts, on=sku_col, how='left').fillna(0)
        result['Current_Stock'] = result[stock_col] - result['Items_Sold']
        
        # 4. Styling Function: Highlight rows in Red if Current_Stock is less than 10
        def highlight_low_stock(row):
            # You can change '10' to any number that fits your needs
            color = 'background-color: #ffcccc' if row.Current_Stock < 10 else ''
            return [color] * len(row)

        st.subheader("Inventory Report")
        st.write("🔴 Highlighted rows indicate stock is below 10 units.")
        
        # Apply the style and display the table
        styled_df = result.style.apply(highlight_low_stock, axis=1)
        st.dataframe(styled_df, use_container_width=True)
        
        # 5. Download Button for the processed report
        csv = result.to_csv(index=False).encode('utf-8')
        st.download_button("Download Report", data=csv, file_name="inventory_report.csv", mime="text/csv")
