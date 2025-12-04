"""
Data loading and preprocessing module for survey analysis.
Handles reading Excel files and transforming raw data into analysis-ready formats.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from config import QUESTIONS


def load_survey_data(filepath: str) -> pd.DataFrame:
    """Load survey data from Excel file and clean it."""
    df = pd.read_excel(filepath)

    # Skip the first row which contains question labels in each cell
    # Filter out rows where values look like question labels (starting with Q1_, Q2_, etc.)
    # Check the first survey column for this pattern
    first_survey_col = df.columns[19]  # First actual question column
    mask = ~df[first_survey_col].astype(str).str.startswith(('Q1', 'Q2', 'Q3', 'Q4', 'Q5'))
    df_clean = df[mask].copy()

    print(f"Loaded {len(df_clean)} valid responses (removed {len(df) - len(df_clean)} header rows)")
    return df_clean


def find_column(df: pd.DataFrame, pattern: str) -> Optional[str]:
    """Find a column name containing the given pattern."""
    for col in df.columns:
        if pattern in col:
            return col
    return None


def get_single_choice_data(df: pd.DataFrame, question_key: str) -> pd.Series:
    """
    Extract single choice question data.
    Returns: Series with value counts.
    """
    q_config = QUESTIONS[question_key]
    col_pattern = q_config["column"]

    # Find the actual column name (handle encoding variations)
    col = find_column(df, col_pattern[:30]) or col_pattern

    if col not in df.columns:
        print(f"Warning: Column not found for {question_key}")
        return pd.Series()

    data = df[col].dropna()
    counts = data.value_counts()

    # Apply ordering if specified
    if "order" in q_config:
        order = q_config["order"]
        # Reindex to match order, keeping only values that exist
        existing_order = [v for v in order if v in counts.index]
        counts = counts.reindex(existing_order)
        counts = counts.dropna()

    return counts


def get_multiple_choice_data(df: pd.DataFrame, question_key: str) -> pd.DataFrame:
    """
    Extract multiple choice question data.
    Returns: DataFrame with options and their selection counts/percentages.
    """
    q_config = QUESTIONS[question_key]
    columns = q_config["columns"]

    results = []
    total_respondents = len(df)

    for col_pattern, label in columns:
        # Find the actual column name
        col_name = find_column(df, col_pattern) or col_pattern

        if col_name in df.columns:
            # For multiple choice, 1 = selected, 0 = not selected
            col_data = df[col_name]

            # Convert to numeric if needed, treating non-numeric as 0
            if col_data.dtype == 'object':
                col_data = pd.to_numeric(col_data, errors='coerce').fillna(0)

            count = (col_data == 1).sum()

            # Use Chinese label extracted from column pattern
            option_cn = col_pattern.split("-")[-1] if "-" in col_pattern else col_pattern
            results.append({
                "option": option_cn,  # Use Chinese label
                "option_en": label,   # Keep English as backup
                "count": count,
                "percentage": count / total_respondents * 100 if total_respondents > 0 else 0
            })
        else:
            print(f"Warning: Column not found: {col_pattern[:50]}...")

    return pd.DataFrame(results)


def get_likert_data(df: pd.DataFrame, question_key: str) -> Dict:
    """
    Extract Likert scale (1-5) question data.
    Returns: Dict with distribution, mean, std, and median.
    """
    q_config = QUESTIONS[question_key]
    col_pattern = q_config["column"]

    # Find the actual column name
    col = find_column(df, col_pattern[:30]) or col_pattern

    if col not in df.columns:
        print(f"Warning: Column not found for {question_key}")
        return {"distribution": pd.Series(), "mean": 0, "std": 0, "median": 0, "n": 0}

    data = df[col].dropna()

    # Parse likert values from string responses like "4 分-感兴趣"
    def parse_likert(val):
        if pd.isna(val):
            return np.nan
        val_str = str(val)
        for i in range(1, 6):
            if f"{i} 分" in val_str or f"{i}分" in val_str:
                return i
        return np.nan

    numeric_data = data.apply(parse_likert).dropna()

    if len(numeric_data) == 0:
        return {"distribution": pd.Series([0]*5, index=[1,2,3,4,5]),
                "mean": 0, "std": 0, "median": 0, "n": 0}

    distribution = numeric_data.value_counts().sort_index()
    # Ensure all 5 values are present
    distribution = distribution.reindex([1, 2, 3, 4, 5], fill_value=0)

    return {
        "distribution": distribution,
        "mean": numeric_data.mean(),
        "std": numeric_data.std(),
        "median": numeric_data.median(),
        "n": len(numeric_data)
    }


def get_matrix_likert_data(df: pd.DataFrame, question_key: str) -> pd.DataFrame:
    """
    Extract matrix Likert question data (multiple items, each with 1-5 rating).
    Returns: DataFrame with items as rows, containing mean scores and distribution.
    """
    q_config = QUESTIONS[question_key]
    items = q_config["items"]

    results = []

    for item_cn, item_en in items:
        # Find columns for this item (5 columns, one for each rating)
        item_scores = []

        for rating in range(1, 6):
            # Try to find the column for this item and rating
            for col in df.columns:
                if item_cn in col and f"{rating} 分" in col:
                    # For matrix questions, 1 = selected this rating
                    col_data = df[col]
                    if col_data.dtype == 'object':
                        col_data = pd.to_numeric(col_data, errors='coerce').fillna(0)

                    selected_count = (col_data == 1).sum()
                    item_scores.extend([rating] * selected_count)
                    break

        if item_scores:
            scores_array = np.array(item_scores)
            dist = pd.Series(item_scores).value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)

            results.append({
                "item": item_cn,  # Use Chinese label
                "item_en": item_en,
                "mean": scores_array.mean(),
                "std": scores_array.std(),
                "n": len(scores_array),
                "dist_1": dist[1],
                "dist_2": dist[2],
                "dist_3": dist[3],
                "dist_4": dist[4],
                "dist_5": dist[5],
            })
        else:
            # Item not found or no data
            results.append({
                "item": item_cn,  # Use Chinese label
                "item_en": item_en,
                "mean": 0,
                "std": 0,
                "n": 0,
                "dist_1": 0,
                "dist_2": 0,
                "dist_3": 0,
                "dist_4": 0,
                "dist_5": 0,
            })

    return pd.DataFrame(results)


def get_open_ended_data(df: pd.DataFrame, question_key: str) -> List[str]:
    """
    Extract open-ended question responses.
    Returns: List of non-empty responses.
    """
    q_config = QUESTIONS[question_key]
    col_pattern = q_config["column"]

    col = find_column(df, col_pattern[:30]) or col_pattern

    if col not in df.columns:
        return []

    data = df[col].dropna()
    responses = [str(r).strip() for r in data if str(r).strip() and str(r).strip() != 'nan']
    return responses


def get_demographics_summary(df: pd.DataFrame) -> Dict[str, pd.Series]:
    """
    Get summary of all demographic questions.
    Returns: Dict mapping question key to value counts.
    """
    demo_keys = ["gender", "age", "education", "hk_travel_frequency"]
    summary = {}

    for key in demo_keys:
        data = get_single_choice_data(df, key)
        # Filter out any remaining header-like values
        data = data[~data.index.astype(str).str.startswith('Q')]
        summary[key] = data

    return summary


def get_cross_tabulation(df: pd.DataFrame, question_key: str,
                         demo_key: str) -> pd.DataFrame:
    """
    Create cross-tabulation of a question by demographic variable.
    Useful for understanding how responses vary by group.
    """
    q_config = QUESTIONS[question_key]
    d_config = QUESTIONS[demo_key]

    q_col = find_column(df, q_config["column"][:30])
    d_col = find_column(df, d_config["column"][:30])

    if q_col and d_col:
        cross_tab = pd.crosstab(df[d_col], df[q_col], normalize='index') * 100
        return cross_tab
    return pd.DataFrame()


# =============================================================================
# DATA QUALITY FUNCTIONS
# =============================================================================

def check_data_quality(df: pd.DataFrame) -> Dict:
    """
    Check data quality and return summary statistics.
    """
    total = len(df)

    # Check completion rate (exclude open-ended text columns)
    survey_cols = [c for c in df.columns if c not in df.columns[:17]]
    core_cols = [c for c in survey_cols if "文本" not in c and "开放式" not in c]
    completion_rates = df[core_cols].notna().sum() / total * 100

    # Check response time (if available)
    time_col = "作答总时长(秒)"
    response_time_mean = None
    response_time_median = None

    if time_col in df.columns:
        response_times = pd.to_numeric(df[time_col], errors='coerce')
        response_time_mean = response_times.mean()
        response_time_median = response_times.median()

    return {
        "total_responses": total,
        "avg_completion_rate": completion_rates.mean(),
        "min_completion_rate": completion_rates.min(),
        "response_time_mean": response_time_mean,
        "response_time_median": response_time_median,
    }
