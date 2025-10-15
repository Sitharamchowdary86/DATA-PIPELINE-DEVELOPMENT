# 🧪 ETL Pipeline in Python

This repository contains a simple yet effective **ETL (Extract, Transform, Load)** pipeline using Python, **Pandas**, and **Scikit-Learn**.

It reads raw data from a CSV file, processes it by handling missing values, scaling numeric features, encoding categorical variables, and finally saves the cleaned data into a new CSV file.

---

## 📂 Project Structure

├── data/
│ ├── raw_data.csv # Input data (auto-generated if not found)
│ └── processed_data.csv # Transformed output data
├── etl_pipeline.py # Main ETL script
└── README.md # Project documentation


---

## ⚙️ Requirements

- Python 3.7+
- pandas
- numpy
- scikit-learn

### 📦 Install dependencies

``bash
pip install pandas numpy scikit-learn

🚀 How to Run
python etl_pipeline.py


If data/raw_data.csv does not exist, the script will generate a sample dataset automatically.

🔄 ETL Steps
✅ Extract

Loads data from data/raw_data.csv.

🔧 Transform

Numerical Features

Impute missing values with column mean

Scale using StandardScaler

Categorical Features

Impute missing values with most frequent category

Encode using OneHotEncoder

💾 Load

Saves the transformed data to data/processed_data.csv.

📊 Sample Input
age,salary,city,gender
25,50000,Delhi,M
30,54000,Mumbai,F
NaN,58000,Delhi,F
40,,Chennai,
35,62000,,M

📈 Sample Output

A fully transformed dataset with scaled numeric values and one-hot encoded categorical values.

🛠️ Customization

Feel free to:

Replace the sample dataset with your own in data/raw_data.csv

Modify imputation strategies or encoding methods

Integrate additional preprocessing or validation logic

📄 License

This project is open-source under the MIT License
.

🙏 Acknowledgements

Pandas

Scikit-Learn


---

### ✅ Next Steps (Optional but Recommended for GitHub):

1. *Save the content above** into a file named `README.md` in your project folder.
2. Create a `requirements.txt` with the following content:
    ``txt
    pandas
    numpy
    scikit-learn
    ```
3. Add a `.gitignore` file (optional) for Python:
    ``
    __pycache__/
    *.pyc
    .DS_Store
    data/processed_data.csv
    ```
visualoization:"C:\Users\Sitharam Chowdary\Downloads\Processed Data Visualization Chart.png"
