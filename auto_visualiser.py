# auto_visualizer.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Detect column types
def get_column_types(df):
    numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    # Optional: treat long text columns separately
    text_cols = [col for col in categorical_cols if df[col].apply(lambda x: len(str(x)) > 20).any()]
    categorical_cols = [col for col in categorical_cols if col not in text_cols]
    
    return numerical_cols, categorical_cols, text_cols

# Step 2: Plot numerical columns
def plot_numerical(df, cols):
    for col in cols:
        plt.figure(figsize=(12,4))
        
        plt.subplot(1,3,1)
        sns.histplot(df[col], kde=True)
        plt.title(f'Histogram of {col}')
        
        plt.subplot(1,3,2)
        sns.boxplot(x=df[col])
        plt.title(f'Boxplot of {col}')
        
        others = [c for c in cols if c != col]
        if others:
            plt.subplot(1,3,3)
            sns.scatterplot(x=df[col], y=df[others[0]])
            plt.title(f'Scatter {col} vs {others[0]}')
        
        plt.tight_layout()
        plt.show()

# Step 3: Plot categorical columns
def plot_categorical(df, cols):
    for col in cols:
        plt.figure(figsize=(6,4))
        sns.countplot(data=df, x=col, order=df[col].value_counts().index)
        plt.title(f'Count Plot of {col}')
        plt.xticks(rotation=45)
        plt.show()

# Step 4: Plot text columns (top 10 frequent values)
def plot_text(df, cols):
    for col in cols:
        top_values = df[col].value_counts().nlargest(10)
        plt.figure(figsize=(8,4))
        sns.barplot(x=top_values.index, y=top_values.values)
        plt.title(f'Top 10 Values in {col}')
        plt.xticks(rotation=45)
        plt.show()

# Step 5: Main visualize function
def visualize(df):
    numerical_cols, categorical_cols, text_cols = get_column_types(df)
    
    if numerical_cols:
        plot_numerical(df, numerical_cols)
    if categorical_cols:
        plot_categorical(df, categorical_cols)
    if text_cols:
        plot_text(df, text_cols)
