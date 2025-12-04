"""
Visualization module for survey analysis.
Contains different chart types optimized for survey data presentation.
All functions return matplotlib figure objects for flexibility.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.font_manager as fm
import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Tuple
from config import (PALETTE, FIGURE_SIZES, FONT_SETTINGS, LIKERT_5_COLORS,
                    LIKERT_5_LABELS, LIKERT_5_LABELS_CN, QUESTIONS)


def find_chinese_font():
    """Find a font that supports Chinese characters on the system."""
    # Common Chinese fonts on macOS/Windows/Linux
    chinese_fonts = [
        'PingFang SC',        # macOS
        'Heiti SC',           # macOS
        'STHeiti',            # macOS
        'Hiragino Sans GB',   # macOS
        'Microsoft YaHei',    # Windows
        'SimHei',             # Windows
        'WenQuanYi Micro Hei', # Linux
        'Noto Sans CJK SC',   # Cross-platform
        'Arial Unicode MS',   # Cross-platform
    ]

    available_fonts = set(f.name for f in fm.fontManager.ttflist)

    for font in chinese_fonts:
        if font in available_fonts:
            return font

    # Fallback: search for any font containing 'SC', 'Chinese', 'CJK'
    for f in fm.fontManager.ttflist:
        if any(keyword in f.name for keyword in ['SC', 'Chinese', 'CJK', 'Hei', 'Song']):
            return f.name

    return 'DejaVu Sans'  # Final fallback


# Find and set Chinese font
CHINESE_FONT = find_chinese_font()
print(f"Using font for Chinese: {CHINESE_FONT}")

# Configure matplotlib for Chinese support
plt.rcParams['font.sans-serif'] = [CHINESE_FONT] + FONT_SETTINGS["family"]
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'sans-serif'


def setup_style():
    """Apply consistent styling to all charts."""
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams.update({
        'font.size': FONT_SETTINGS["tick_size"],
        'axes.titlesize': FONT_SETTINGS["title_size"],
        'axes.labelsize': FONT_SETTINGS["label_size"],
        'figure.facecolor': 'white',
        'axes.facecolor': 'white',
        'axes.edgecolor': '#cccccc',
        'grid.color': '#e0e0e0',
        'grid.linestyle': '-',
        'grid.linewidth': 0.5,
        'font.sans-serif': [CHINESE_FONT] + FONT_SETTINGS["family"],
    })


setup_style()


# =============================================================================
# CHART TYPE 1: HORIZONTAL BAR CHART (for single/multiple choice)
# =============================================================================

def plot_horizontal_bar(data: pd.Series, title: str, xlabel: str = "Count",
                        color: str = None, show_percentage: bool = True,
                        figsize: Tuple = None) -> plt.Figure:
    """
    Create horizontal bar chart for categorical data.
    Great for comparing options in single/multiple choice questions.
    """
    fig, ax = plt.subplots(figsize=figsize or FIGURE_SIZES["medium"])

    # Handle empty data
    if data is None or len(data) == 0:
        ax.text(0.5, 0.5, "No data available", ha='center', va='center',
                fontsize=12, transform=ax.transAxes)
        ax.set_title(title, fontweight='bold', pad=15)
        plt.tight_layout()
        return fig

    colors = color or PALETTE["primary"]
    y_pos = np.arange(len(data))

    bars = ax.barh(y_pos, data.values, color=colors, edgecolor='white', height=0.6)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data.index)
    ax.set_xlabel(xlabel)
    ax.set_title(title, fontweight='bold', pad=15)

    # Add value labels
    total = data.sum()
    max_val = max(data) if len(data) > 0 else 1
    for i, (bar, val) in enumerate(zip(bars, data.values)):
        if show_percentage and total > 0:
            pct = val / total * 100
            label = f"{int(val)} ({pct:.1f}%)"
        else:
            label = f"{int(val)}"
        ax.text(bar.get_width() + max_val * 0.02, bar.get_y() + bar.get_height()/2,
                label, va='center', fontsize=9)

    ax.set_xlim(0, max_val * 1.25)
    ax.invert_yaxis()  # Top to bottom order

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 2: PIE/DONUT CHART (for distribution overview)
# =============================================================================

def plot_donut(data: pd.Series, title: str, colors: List[str] = None,
               figsize: Tuple = None) -> plt.Figure:
    """
    Create donut chart for showing proportions.
    Best for demographic distribution or simple choice questions.
    """
    fig, ax = plt.subplots(figsize=figsize or FIGURE_SIZES["small"])

    colors = colors or PALETTE["categorical"][:len(data)]

    wedges, texts, autotexts = ax.pie(
        data.values,
        labels=None,
        colors=colors,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=0.75,
        wedgeprops=dict(width=0.5, edgecolor='white')
    )

    # Style percentage labels
    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')

    # Add legend
    ax.legend(wedges, data.index, title="", loc="center left",
              bbox_to_anchor=(1, 0, 0.5, 1), fontsize=9)

    ax.set_title(title, fontweight='bold', pad=15)

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 3: LIKERT SCALE BAR (for 1-5 rating questions)
# =============================================================================

def plot_likert_bar(distribution: pd.Series, mean: float, title: str,
                    show_mean: bool = True, figsize: Tuple = None) -> plt.Figure:
    """
    Create stacked bar showing Likert scale distribution.
    Shows both distribution and mean score.
    """
    fig, ax = plt.subplots(figsize=figsize or FIGURE_SIZES["wide"])

    # Normalize to percentages
    total = distribution.sum()
    percentages = distribution / total * 100

    # Create stacked horizontal bar
    left = 0
    bars = []
    for i, (rating, pct) in enumerate(percentages.items()):
        bar = ax.barh(0, pct, left=left, color=LIKERT_5_COLORS[i],
                      edgecolor='white', height=0.5)
        bars.append(bar)

        # Add percentage label if segment is wide enough
        if pct > 8:
            ax.text(left + pct/2, 0, f"{pct:.1f}%",
                    ha='center', va='center', fontsize=10, fontweight='bold',
                    color='white' if i in [0, 1, 4] else 'black')
        left += pct

    # Add mean indicator
    if show_mean:
        mean_pos = (mean - 1) / 4 * 100  # Convert 1-5 scale to 0-100 position
        ax.axvline(mean_pos, color='black', linestyle='--', linewidth=2)
        ax.text(mean_pos, 0.35, f"Mean: {mean:.2f}", ha='center', fontsize=11,
                fontweight='bold')

    # Styling
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, 0.8)
    ax.set_yticks([])
    ax.set_xlabel("Percentage (%)")
    ax.set_title(title, fontweight='bold', pad=15)

    # Legend (LIKERT_5_LABELS already includes the number prefix)
    legend_labels = [LIKERT_5_LABELS[i] for i in range(1, 6)]
    legend_patches = [mpatches.Patch(color=LIKERT_5_COLORS[i], label=legend_labels[i])
                      for i in range(5)]
    ax.legend(handles=legend_patches, loc='upper center', bbox_to_anchor=(0.5, -0.1),
              ncol=5, fontsize=8)

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 4: MATRIX HEATMAP (for matrix Likert questions)
# =============================================================================

def plot_matrix_heatmap(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """
    Create heatmap showing mean scores for multiple items.
    Best for comparing interest levels across different activities.
    """
    fig, ax = plt.subplots(figsize=figsize or FIGURE_SIZES["matrix"])

    # Sort by mean score
    data_sorted = data.sort_values('mean', ascending=True)

    # Create horizontal bar chart with gradient colors
    y_pos = np.arange(len(data_sorted))
    means = data_sorted['mean'].values

    # Color based on mean value
    colors = plt.cm.RdYlGn((means - 1) / 4)  # Normalize 1-5 to 0-1

    bars = ax.barh(y_pos, means, color=colors, edgecolor='white', height=0.7)

    # Add labels
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=10)
    ax.set_xlabel("Mean Interest Score (1-5)")
    ax.set_title(title, fontweight='bold', pad=15)
    ax.set_xlim(0, 5.5)

    # Add value labels
    for bar, mean_val, n in zip(bars, means, data_sorted['n']):
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                f"{mean_val:.2f} (n={int(n)})", va='center', fontsize=9)

    # Add reference lines
    ax.axvline(3, color='gray', linestyle='--', alpha=0.5, label='Neutral (3.0)')

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 5: STACKED BAR FOR MATRIX (detailed distribution)
# =============================================================================

def plot_matrix_stacked(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """
    Create stacked horizontal bars showing full distribution for matrix question.
    Shows how responses are distributed across all rating levels.
    """
    fig, ax = plt.subplots(figsize=figsize or (14, 8))

    # Sort by mean score
    data_sorted = data.sort_values('mean', ascending=True)

    y_pos = np.arange(len(data_sorted))
    bar_height = 0.6

    # Calculate percentages for each item
    for idx, row in data_sorted.iterrows():
        total = row['dist_1'] + row['dist_2'] + row['dist_3'] + row['dist_4'] + row['dist_5']
        if total == 0:
            continue

        left = 0
        for rating in range(1, 6):
            pct = row[f'dist_{rating}'] / total * 100
            i = data_sorted.index.get_loc(idx)
            ax.barh(i, pct, left=left, color=LIKERT_5_COLORS[rating-1],
                    edgecolor='white', height=bar_height)
            left += pct

    # Add mean scores on the right
    for i, (_, row) in enumerate(data_sorted.iterrows()):
        ax.text(102, i, f"x̄={row['mean']:.2f}", va='center', fontsize=9,
                fontweight='bold')

    # Styling
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=10)
    ax.set_xlabel("Percentage (%)")
    ax.set_xlim(0, 115)
    ax.set_title(title, fontweight='bold', pad=15)

    # Legend
    legend_labels = ["1: Not Interested", "2: Slightly Uninterested",
                     "3: Neutral", "4: Interested", "5: Very Interested"]
    legend_patches = [mpatches.Patch(color=LIKERT_5_COLORS[i], label=legend_labels[i])
                      for i in range(5)]
    ax.legend(handles=legend_patches, loc='upper center', bbox_to_anchor=(0.5, -0.08),
              ncol=5, fontsize=8)

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 6: MULTIPLE CHOICE BAR (with percentage bars)
# =============================================================================

def plot_multiple_choice(data: pd.DataFrame, title: str,
                         figsize: Tuple = None) -> plt.Figure:
    """
    Create horizontal bar chart for multiple choice questions.
    Shows selection count and percentage for each option.
    """
    fig, ax = plt.subplots(figsize=figsize or FIGURE_SIZES["medium"])

    # Sort by count
    data_sorted = data.sort_values('percentage', ascending=True)

    y_pos = np.arange(len(data_sorted))

    # Use gradient colors based on percentage
    max_pct = data_sorted['percentage'].max()
    colors = plt.cm.Blues(data_sorted['percentage'] / max_pct * 0.7 + 0.3)

    bars = ax.barh(y_pos, data_sorted['percentage'], color=colors,
                   edgecolor='white', height=0.6)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['option'], fontsize=10)
    ax.set_xlabel("Selection Rate (%)")
    ax.set_title(title, fontweight='bold', pad=15)

    # Add labels
    for bar, pct, count in zip(bars, data_sorted['percentage'], data_sorted['count']):
        ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                f"{pct:.1f}% (n={int(count)})", va='center', fontsize=9)

    ax.set_xlim(0, max_pct * 1.35)

    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 7: DEMOGRAPHIC GRID (combined demographics view)
# =============================================================================

def plot_demographics_grid(demo_data: Dict[str, pd.Series],
                           figsize: Tuple = None) -> plt.Figure:
    """
    Create a grid of donut charts for demographic variables.
    Provides quick overview of respondent profile.
    """
    fig, axes = plt.subplots(2, 2, figsize=figsize or (12, 10))
    axes = axes.flatten()

    titles = {
        'gender': 'Gender Distribution',
        'age': 'Age Distribution',
        'education': 'Education Level',
        'hk_travel_frequency': 'HK Travel Frequency'
    }

    color_sets = [
        ['#2E86AB', '#A23B72'],
        PALETTE["categorical"][:6],
        ['#3A7D44', '#2E86AB', '#A23B72'],
        PALETTE["categorical"][:4],
    ]

    for i, (key, data) in enumerate(demo_data.items()):
        ax = axes[i]
        colors = color_sets[i][:len(data)]

        wedges, texts, autotexts = ax.pie(
            data.values,
            labels=None,
            colors=colors,
            autopct='%1.1f%%',
            startangle=90,
            pctdistance=0.75,
            wedgeprops=dict(width=0.5, edgecolor='white')
        )

        for autotext in autotexts:
            autotext.set_fontsize(9)
            autotext.set_fontweight('bold')

        ax.legend(wedges, data.index, loc='upper center',
                  bbox_to_anchor=(0.5, -0.05), ncol=2, fontsize=8)
        ax.set_title(titles.get(key, key), fontweight='bold', fontsize=12)

    plt.suptitle("Respondent Demographics Overview", fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    return fig


# =============================================================================
# CHART TYPE 8: SUMMARY STATISTICS TABLE
# =============================================================================

def plot_summary_table(stats: Dict, title: str,
                       figsize: Tuple = None) -> plt.Figure:
    """
    Create a visual table showing summary statistics.
    """
    fig, ax = plt.subplots(figsize=figsize or (8, 4))
    ax.axis('off')

    # Prepare table data
    table_data = []
    for key, value in stats.items():
        if value is not None:
            if isinstance(value, float):
                table_data.append([key.replace('_', ' ').title(), f"{value:.2f}"])
            else:
                table_data.append([key.replace('_', ' ').title(), str(value)])

    table = ax.table(
        cellText=table_data,
        colLabels=['Metric', 'Value'],
        loc='center',
        cellLoc='left',
        colWidths=[0.5, 0.3]
    )

    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 1.8)

    # Style header
    for i in range(2):
        table[(0, i)].set_facecolor(PALETTE["primary"])
        table[(0, i)].set_text_props(color='white', fontweight='bold')

    ax.set_title(title, fontweight='bold', pad=20, fontsize=14)

    plt.tight_layout()
    return fig


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def save_figure(fig: plt.Figure, filename: str, output_dir: str = "output",
                dpi: int = 150, format: str = "png"):
    """Save figure to file."""
    import os
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.{format}")
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Saved: {filepath}")
    return filepath


def create_title(question_key: str, use_chinese: bool = False) -> str:
    """Generate chart title from question configuration."""
    q_config = QUESTIONS.get(question_key, {})
    if use_chinese:
        return q_config.get('label_cn', question_key)
    return q_config.get('label', question_key)
