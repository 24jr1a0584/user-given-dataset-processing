import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Smart Analytics Tool")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("Dataset Loaded Successfully")

    # Dataset Preview
    st.header("Dataset Preview")
    st.dataframe(df.head())

    # Dataset Information
    st.header("Dataset Information")

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.subheader("Column Names")
    st.write(list(df.columns))

    st.subheader("Data Types")
    st.write(df.dtypes)

    # Missing Value Analysis
    st.header("Missing Value Analysis")

    missing_values = df.isnull().sum()

    st.dataframe(
        missing_values.reset_index().rename(
            columns={
                "index": "Column Name",
                0: "Missing Values"
            }
        )
    )

    # Statistical Summary
    st.header("Statistical Summary")

    st.dataframe(df.describe())

    # Numeric Columns
    numeric_cols = df.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    # Categorical Columns
    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns.tolist()

    # Histogram
    if len(numeric_cols) > 0:

        st.header("Histogram")

        hist_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        fig, ax = plt.subplots()

        ax.hist(df[hist_col].dropna())

        ax.set_title(f"Histogram of {hist_col}")

        st.pyplot(fig)

    # Bar Chart
    if len(categorical_cols) > 0:

        st.header("Bar Chart")

        bar_col = st.selectbox(
            "Select Categorical Column",
            categorical_cols
        )

        counts = df[bar_col].value_counts().head(10)

        fig, ax = plt.subplots()

        ax.bar(
            counts.index.astype(str),
            counts.values
        )

        plt.xticks(rotation=45)

        ax.set_title(f"Top Categories in {bar_col}")

        st.pyplot(fig)

    # Scatter Plot
    if len(numeric_cols) >= 2:

        st.header("Scatter Plot")

        x_col = st.selectbox(
            "Select X Axis",
            numeric_cols,
            key="x"
        )

        y_col = st.selectbox(
            "Select Y Axis",
            numeric_cols,
            key="y"
        )

        fig, ax = plt.subplots()

        ax.scatter(
            df[x_col],
            df[y_col]
        )

        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)

        ax.set_title(f"{x_col} vs {y_col}")

        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to begin analysis.")