import streamlit as st
import pandas as pd

st.title("📦 Inventory vs. Scans Analyzer")

st.write("Upload your Master Stock list and your Daily Scans to find the differences.")

# File uploaders
master_file = st.file_with_container = st.file_uploader("Upload Master Stock (CSV)", type="csv")
scans_file = st.file_uploader("Upload Scanned Items (CSV)", type="csv")

if master_file and scans_file:
    df_master = pd.read_csv(master_file)
    df_scans = pd.read_csv(scans_file)
    
    st.subheader("Data Preview")
    col1, col2 = st.columns(2)
    with col1:
        st.write("Master List", df_master.head())
    with col2:
        st.write("Scans List", df_scans.head())

    # Column selection
    sku_col = st.selectbox("Select the SKU/Barcode column", df_master.columns)
    
    if st.button("Analyze Inventory"):
        # Count scans
        scan_counts = df_scans[sku_col].value_counts().reset_index()
        scan_counts.columns = [sku_col, 'Items_Sold']
        
        # Merge with master
        result = pd.merge(df_master, scan_counts, on=sku_col, how='left').fillna(0)
        
        st.success("Analysis Complete!")
        st.dataframe(result)
        
        # Download button
        csv = result.to_csv(index=False).encode('utf-8')
        st.download_button("Download Report", data=csv, file_name="inventory_report.csv", mime="text/csv")
