import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
import os

RAW_DATA_PATH = "data/raw_data.csv"
PROCESSED_DATA_PATH = "data/processed_data.csv"
os.makedirs("data", exist_ok=True)

def extract_data(path):
    print("📥 Extracting data...")
    df = pd.read_csv(path)
    print(f"✅ Data extracted: {df.shape}")
    return df

def transform_data(df):
    print("🔄 Transforming data...")
    num_cols = df.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = df.select_dtypes(include=["object"]).columns

    num_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="mean")),
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer([
        ("num", num_pipeline, num_cols),
        ("cat", cat_pipeline, cat_cols)
    ])

    transformed = preprocessor.fit_transform(df)
    encoded_cols = preprocessor.named_transformers_['cat']['encoder'].get_feature_names_out(cat_cols)
    all_cols = np.concatenate([num_cols, encoded_cols])

    df_processed = pd.DataFrame(transformed, columns=all_cols)
    print(f"✅ Transformation complete: {df_processed.shape}")
    return df_processed

def load_data(df, output_path):
    print("💾 Saving processed data...")
    df.to_csv(output_path, index=False)
    print(f"✅ Data saved at {output_path}")

def main():
    print("🚀 Starting ETL Pipeline...")

    if not os.path.exists(RAW_DATA_PATH):
        print("⚠️ No raw data found. Creating sample dataset...")
        sample_data = {
            'age': [25, 30, np.nan, 40, 35],
            'salary': [50000, 54000, 58000, np.nan, 62000],
            'city': ['Delhi', 'Mumbai', 'Delhi', 'Chennai', np.nan],
            'gender': ['M', 'F', 'F', np.nan, 'M']
        }
        pd.DataFrame(sample_data).to_csv(RAW_DATA_PATH, index=False)

    df_raw = extract_data(RAW_DATA_PATH)
    df_transformed = transform_data(df_raw)
    load_data(df_transformed, PROCESSED_DATA_PATH)

    print("🎯 ETL process completed successfully!")

if __name__ == "__main__":
    main()
