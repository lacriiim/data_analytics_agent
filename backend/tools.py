
import pandas as pd
from langchain.tools import tool

@tool
def load_csv_info(filepath: str):
    """Returns columns, dtypes, shape, and a sample of the data from a CSV file."""
    df = pd.read_csv(filepath)
    return {
        "columns": df.columns.tolist(),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "shape": df.shape,
        "sample_data": df.head().to_dict()
    }

@tool
def get_statistics(filepath: str, column: str):
    """Returns statistical summary for a column in a CSV file."""
    df = pd.read_csv(filepath)
    return df[column].describe().to_dict()

@tool
def get_correlations(filepath: str):
    """Returns the correlation matrix for numeric columns in a CSV file."""
    df = pd.read_csv(filepath)
    numeric_df = df.select_dtypes(include=['number'])
    return numeric_df.corr().to_dict()

@tool
def query_column(filepath: str, column: str, operation: str):
    """Performs aggregations (mean, sum, min, max, count) on a column."""
    df = pd.read_csv(filepath)
    if operation == 'mean':
        return df[column].mean()
    elif operation == 'sum':
        return df[column].sum()
    elif operation == 'min':
        return df[column].min()
    elif operation == 'max':
        return df[column].max()
    elif operation == 'count':
        return df[column].count()
    else:
        return "Unsupported operation"

@tool
def check_missing_values(filepath: str):
    """Checks for missing data in a CSV file."""
    df = pd.read_csv(filepath)
    return df.isnull().sum().to_dict()

@tool
def filter_data(filepath: str, column: str, condition: str, value: str):
    """Filters data based on a condition."""
    df = pd.read_csv(filepath)
    if condition == 'greater_than':
        return df[df[column] > float(value)].to_dict()
    elif condition == 'less_than':
        return df[df[column] < float(value)].to_dict()
    elif condition == 'equals':
        return df[df[column] == value].to_dict()
    else:
        return "Unsupported condition"
