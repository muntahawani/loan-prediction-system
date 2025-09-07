import pandas as pd
import numpy as np

def preprocess_data(df):
    """Preprocess loan prediction data without chained assignment warnings"""
    # Create a true copy of the DataFrame
    df_clean = df.copy()
    
    # ===== 1. Handle Missing Values =====
    # Numerical columns - use median
    df_clean['LoanAmount'] = df_clean['LoanAmount'].fillna(
        df_clean['LoanAmount'].median()
    )
    
    # Categorical columns - use mode
    df_clean['Gender'] = df_clean['Gender'].fillna(
        df_clean['Gender'].mode()[0]
    )
    
    # ===== 2. Encode Categorical Variables =====
    # Binary encoding
    df_clean['Loan_Status'] = df_clean['Loan_Status'].map({'Y': 1, 'N': 0})
    
    # One-hot encoding
    df_clean = pd.get_dummies(
        df_clean, 
        columns=['Property_Area'], 
        drop_first=True
    )
    
    # ===== 3. Feature Engineering =====
    df_clean['Income_Loan_Ratio'] = (
        df_clean['ApplicantIncome'] / df_clean['LoanAmount']
    )
    
    # ===== 4. Drop Unnecessary Columns =====
    df_clean = df_clean.drop(['Loan_ID'], axis=1)
    
    return df_clean

# Usage
train = pd.read_csv("train.csv")
train_processed = preprocess_data(train)

#missing values
print(train_processed.isnull().sum())
#data types
print(train_processed.dtypes)
#sample data
print(train_processed.head())

# 1. Check missing values
print("Missing Values After Preprocessing:")
print(train_processed.isnull().sum())

# 2. Verify categorical encoding
print("\nLoan_Status Values:", train_processed['Loan_Status'].unique())

# 3. Check one-hot encoding
print("\nProperty_Area Columns:", 
      [col for col in train_processed.columns if 'Property_Area' in col])

