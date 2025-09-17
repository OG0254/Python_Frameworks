# Robust Metadata / Generic EDA Explorer

The Streamlit app below auto-detects whether your dataset looks like CORD-19 metadata (has `title`, `publish_time`, `journal`)
and runs metadata-specific analyses. If not, it performs generic exploratory data analysis (EDA).

Files created in /mnt/data:
- metadata_sample.csv  (sampled CSV created from your uploaded Excel)
- metadata_sample.xlsx (Excel saved copy of the sample)
- app.py               (the Streamlit app)
- requirements.txt     (dependencies)

Run:
pip install -r requirements.txt
streamlit run app.py
