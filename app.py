# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Diabetes EDA Dashboard", layout="wide")

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return pd.DataFrame()

df = load_data("metadata_sample.csv")  # replace with metadata.csv if available

if df.empty:
    st.error("Dataset is empty. Please check your CSV file.")
    st.stop()

# -----------------------------
# Generic EDA
# -----------------------------
def show_generic_eda(df):
    st.subheader("📊 Generic EDA")

    st.write("### Dataset Preview")
    st.dataframe(df.head())

    st.write("### Summary Info")
    st.write(df.describe(include="all").transpose())

    # Nulls
    st.write("### Missing Values")
    st.write(df.isnull().sum())

    # Column selection for categorical
    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    bin_cols = [c for c in df.columns if df[c].nunique() <= 10 and df[c].dtype in ["int64", "int32"]]
    sel_cat = st.selectbox("Select categorical column", cat_cols + bin_cols)

    if sel_cat:
        counts = df[sel_cat].dropna().value_counts().head(20)
        if counts.shape[0] > 0:
            fig, ax = plt.subplots()
            counts.plot(kind="barh", ax=ax)
            st.pyplot(fig)
        else:
            st.warning(f"No values to plot for {sel_cat}")

    # Column selection for numeric
    num_cols = df.select_dtypes(include=["float64", "int64", "int32"]).columns
    sel_num = st.selectbox("Select numerical column", num_cols)

    if sel_num:
        if df[sel_num].dropna().shape[0] > 0:
            fig, ax = plt.subplots()
            sns.histplot(df[sel_num].dropna(), kde=True, ax=ax)
            st.pyplot(fig)
        else:
            st.warning(f"No numeric values to plot for {sel_num}")

# -----------------------------
# Health-Specific Visualizations
# -----------------------------
def show_health_eda(df):
    st.subheader("🩺 Health-Specific EDA")

    # BMI Distribution
    if "BMI" in df.columns:
        st.write("### BMI Distribution")
        fig, ax = plt.subplots()
        sns.histplot(df["BMI"].dropna(), kde=True, bins=30, ax=ax)
        st.pyplot(fig)

    # Diabetes vs Physical Activity
    if "Diabetes_binary" in df.columns and "PhysActivity" in df.columns:
        st.write("### Diabetes vs Physical Activity")
        cross_tab = pd.crosstab(df["PhysActivity"], df["Diabetes_binary"])
        fig, ax = plt.subplots()
        cross_tab.plot(kind="bar", stacked=True, ax=ax)
        st.pyplot(fig)

    # Correlation Heatmap
    st.write("### Correlation Heatmap")
    num_cols = df.select_dtypes(include=["float64", "int64", "int32"])
    if not num_cols.empty:
        corr = num_cols.corr()
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(corr, annot=False, cmap="coolwarm", ax=ax)
        st.pyplot(fig)
    else:
        st.warning("No numeric columns available for correlation.")

# -----------------------------
# Main
# -----------------------------
st.title("📈 Diabetes Dataset Explorer")

tab1, tab2 = st.tabs(["Generic EDA", "Health-Specific EDA"])

with tab1:
    show_generic_eda(df)

with tab2:
    show_health_eda(df)
