import pandas as pd
from typing import Any

# 1. ЖОЛ / БАҒАН САНЫ

def get_shape(df: pd.DataFrame) -> dict:
    row_count, column_count = df.shape
    column_names = df.columns.tolist()

    return {
        'row_count': row_count,
        'column_count': column_count,
        'column_names': column_names
    }

# 2. БОС МӘНДЕР (NULL) СТАТИСТИКАСЫ

def get_null_info(df: pd.DataFrame) -> dict:
    null_series = df.isnull().sum()
    null_dict = null_series.to_dict()

    total_nulls = int(null_series.sum())
    row_count = len(df)

    null_percent = {
        col: round((count / row_count) * 100, 2)
        for col, count in null_dict.items()
    }

    return {
        'null_counts': null_dict,
        'total_nulls': total_nulls,
        'null_percent': null_percent
    }

# 3. САНДЫҚ БАҒАНДАР СТАТИСТИКАСЫ

def get_numeric_stats(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include='number')
    stats = {}

    for col in numeric_df.columns:
        stats[col] = {
            'min': round(float(numeric_df[col].min()), 2),
            'max': round(float(numeric_df[col].max()), 2),
            'mean': round(float(numeric_df[col].mean()), 2),
        }

    return {
        'stats': stats,
        'numeric_columns': numeric_df.columns.tolist()
    }

# 4. ЕҢ ЖИІІ КЕЗДЕСЕТІН МӘНДЕР (TOP-N)

def get_top_values(df: pd.DataFrame, top_n: int = 5) -> dict:
    top_values = {}

    for col in df.columns:
        value_counts = df[col].value_counts().head(top_n)

        top_values[col] = [
            {'value': idx, 'count': int(cnt)}
            for idx, cnt in value_counts.items()
        ]

    return {
        'top_values': top_values
    }

# 5. ДЕРЕКТЕРДІ ТАЗАЛАУ — ҚОСЫМША ТАПСЫРМА

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    # 1) Баған атауларын кіші әріпке келтіру
    cleaned_df.columns = cleaned_df.columns.str.lower()

    # 2) Қайталанатын жолдарды жою
    cleaned_df = cleaned_df.drop_duplicates()

    # 3) Сандық бағандардағы бос мәндерді орташамен толтыру
    numeric_cols = cleaned_df.select_dtypes(include='number').columns
    for col in numeric_cols:
        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())

    # 4) Жолдық (string) бағандардағы бос орындарды жою
    string_cols = cleaned_df.select_dtypes(include='object').columns
    for col in string_cols:
        cleaned_df[col] = cleaned_df[col].astype(str).str.strip()

    return cleaned_df