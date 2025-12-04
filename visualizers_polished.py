"""
Polished visualization module for survey analysis.
Beautiful, modern chart styles with enhanced aesthetics.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.font_manager as fm
import matplotlib.patheffects as path_effects
import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Tuple
from config import (PALETTE, FIGURE_SIZES, FONT_SETTINGS, LIKERT_5_COLORS,
                    LIKERT_5_LABELS, LIKERT_5_LABELS_CN, QUESTIONS)


def find_chinese_font():
    """Find a font that supports Chinese characters."""
    chinese_fonts = [
        'PingFang SC', 'Heiti SC', 'STHeiti', 'Hiragino Sans GB',
        'Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC', 'Arial Unicode MS',
    ]
    available_fonts = set(f.name for f in fm.fontManager.ttflist)
    for font in chinese_fonts:
        if font in available_fonts:
            return font
    return 'DejaVu Sans'


CHINESE_FONT = find_chinese_font()
print(f"Using font: {CHINESE_FONT}")

# Modern color palettes
COLORS = {
    'primary': '#6366F1',      # Indigo
    'secondary': '#EC4899',    # Pink
    'accent': '#F59E0B',       # Amber
    'success': '#10B981',      # Emerald
    'warning': '#F97316',      # Orange
    'danger': '#EF4444',       # Red
    'info': '#3B82F6',         # Blue
    'dark': '#1F2937',         # Gray 800
    'light': '#F9FAFB',        # Gray 50
    'gradient_start': '#667EEA',
    'gradient_end': '#764BA2',
}

# Beautiful gradient colors for charts
GRADIENT_COLORS = ['#667EEA', '#764BA2', '#F093FB', '#F5576C', '#4FACFE', '#00F2FE']
PASTEL_COLORS = ['#A78BFA', '#F472B6', '#FBBF24', '#34D399', '#60A5FA', '#F87171']
LIKERT_COLORS_POLISHED = ['#EF4444', '#F97316', '#FBBF24', '#34D399', '#10B981']

# Configure matplotlib
plt.rcParams['font.sans-serif'] = [CHINESE_FONT, 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'sans-serif'


def setup_polished_style():
    """Apply modern, polished styling."""
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams.update({
        'font.size': 11,
        'axes.titlesize': 16,
        'axes.titleweight': 'bold',
        'axes.labelsize': 12,
        'axes.labelweight': 'medium',
        'figure.facecolor': 'white',
        'axes.facecolor': '#FAFAFA',
        'axes.edgecolor': '#E5E7EB',
        'axes.linewidth': 1.5,
        'grid.color': '#E5E7EB',
        'grid.linestyle': '-',
        'grid.linewidth': 0.8,
        'grid.alpha': 0.7,
        'xtick.color': '#4B5563',
        'ytick.color': '#4B5563',
        'text.color': '#1F2937',
        'figure.dpi': 120,
        'savefig.dpi': 150,
        'savefig.bbox': 'tight',
        'savefig.pad_inches': 0.2,
    })


setup_polished_style()


def add_shadow(ax):
    """Add subtle shadow effect to axes."""
    ax.patch.set_alpha(0.95)


def format_title(title: str) -> str:
    """Format title with proper styling."""
    return title


# =============================================================================
# POLISHED HORIZONTAL BAR CHART
# =============================================================================

def plot_horizontal_bar(data: pd.Series, title: str, xlabel: str = "Count",
                        color: str = None, show_percentage: bool = True,
                        figsize: Tuple = None) -> plt.Figure:
    """Create a beautiful horizontal bar chart with gradient effect."""
    fig, ax = plt.subplots(figsize=figsize or (12, 6))

    if data is None or len(data) == 0:
        ax.text(0.5, 0.5, "No data available", ha='center', va='center',
                fontsize=14, transform=ax.transAxes, color='#9CA3AF')
        ax.set_title(title, fontweight='bold', pad=20, color=COLORS['dark'])
        ax.set_facecolor('#FAFAFA')
        return fig

    y_pos = np.arange(len(data))
    values = data.values

    # Create gradient-like effect with varying colors
    colors = plt.cm.viridis(np.linspace(0.3, 0.8, len(data)))[::-1]

    # Draw bars with rounded edges effect
    bars = ax.barh(y_pos, values, color=colors, edgecolor='white',
                   height=0.65, linewidth=2)

    # Add gradient overlay effect
    for bar, color in zip(bars, colors):
        bar.set_alpha(0.9)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data.index, fontsize=11, fontweight='medium', fontfamily=CHINESE_FONT)
    ax.set_xlabel(xlabel, fontsize=12, fontweight='medium', color='#4B5563')
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)

    # Add value labels with beautiful styling
    total = data.sum()
    max_val = max(values) if len(values) > 0 else 1
    for bar, val in zip(bars, values):
        if show_percentage and total > 0:
            pct = val / total * 100
            label = f"{int(val)} ({pct:.1f}%)"
        else:
            label = f"{int(val)}"

        text = ax.text(bar.get_width() + max_val * 0.02, bar.get_y() + bar.get_height()/2,
                       label, va='center', fontsize=10, fontweight='bold', color='#374151')
        text.set_path_effects([path_effects.withStroke(linewidth=3, foreground='white')])

    ax.set_xlim(0, max_val * 1.25)
    ax.invert_yaxis()

    # Style spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#E5E7EB')
    ax.spines['bottom'].set_color('#E5E7EB')

    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('white')

    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED DONUT CHART
# =============================================================================

def plot_donut(data: pd.Series, title: str, colors: List[str] = None,
               figsize: Tuple = None) -> plt.Figure:
    """Create a beautiful donut chart with modern styling."""
    fig, ax = plt.subplots(figsize=figsize or (10, 8))

    colors = colors or PASTEL_COLORS[:len(data)]

    # Create donut chart
    wedges, texts, autotexts = ax.pie(
        data.values,
        labels=None,
        colors=colors,
        autopct=lambda pct: f'{pct:.1f}%' if pct > 5 else '',
        startangle=90,
        pctdistance=0.75,
        wedgeprops=dict(width=0.5, edgecolor='white', linewidth=3),
        textprops={'fontsize': 12, 'fontweight': 'bold'}
    )

    # Style percentage labels
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(11)
        autotext.set_fontweight('bold')
        autotext.set_path_effects([path_effects.withStroke(linewidth=2, foreground='#00000033')])

    # Add center circle with stats
    centre_circle = plt.Circle((0, 0), 0.35, fc='white', ec='#E5E7EB', linewidth=2)
    ax.add_patch(centre_circle)

    # Add total in center
    total = int(data.sum())
    ax.text(0, 0.05, f'{total}', ha='center', va='center',
            fontsize=28, fontweight='bold', color=COLORS['dark'])
    ax.text(0, -0.15, 'responses', ha='center', va='center',
            fontsize=11, color='#6B7280')

    # Beautiful legend with Chinese font support
    legend = ax.legend(wedges, data.index,
                       title="Categories",
                       loc="center left",
                       bbox_to_anchor=(1, 0.5),
                       fontsize=10,
                       frameon=True,
                       fancybox=True,
                       shadow=True,
                       framealpha=0.95,
                       prop={'family': CHINESE_FONT})
    legend.get_title().set_fontweight('bold')
    legend.get_title().set_fontfamily(CHINESE_FONT)
    legend.get_frame().set_edgecolor('#E5E7EB')

    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)

    fig.patch.set_facecolor('white')
    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED LIKERT BAR
# =============================================================================

def plot_likert_bar(distribution: pd.Series, mean: float, title: str,
                    show_mean: bool = True, figsize: Tuple = None) -> plt.Figure:
    """Create a beautiful Likert scale visualization."""
    fig, ax = plt.subplots(figsize=figsize or (14, 4))

    total = distribution.sum()
    percentages = distribution / total * 100 if total > 0 else distribution

    # Create stacked bar with beautiful colors
    left = 0
    bars = []
    for i, (rating, pct) in enumerate(percentages.items()):
        bar = ax.barh(0, pct, left=left, color=LIKERT_COLORS_POLISHED[i],
                      edgecolor='white', height=0.6, linewidth=2)
        bars.append(bar)

        # Add percentage label
        if pct > 8:
            text = ax.text(left + pct/2, 0, f"{pct:.1f}%",
                          ha='center', va='center', fontsize=11, fontweight='bold',
                          color='white')
            text.set_path_effects([path_effects.withStroke(linewidth=2, foreground='#00000033')])
        left += pct

    # Add mean indicator with beautiful styling
    if show_mean:
        mean_pos = (mean - 1) / 4 * 100
        ax.axvline(mean_pos, color=COLORS['dark'], linestyle='--', linewidth=2.5, alpha=0.8)

        # Mean label with background
        bbox_props = dict(boxstyle="round,pad=0.4", facecolor='white',
                         edgecolor=COLORS['dark'], linewidth=2, alpha=0.95)
        ax.text(mean_pos, 0.45, f"Mean: {mean:.2f}", ha='center', fontsize=12,
                fontweight='bold', color=COLORS['dark'], bbox=bbox_props)

    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, 0.9)
    ax.set_yticks([])
    ax.set_xlabel("Percentage (%)", fontsize=12, fontweight='medium', color='#4B5563')
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)

    # Legend with beautiful styling
    legend_labels = [LIKERT_5_LABELS[i] for i in range(1, 6)]
    legend_patches = [mpatches.Patch(color=LIKERT_COLORS_POLISHED[i],
                                     label=legend_labels[i], ec='white', linewidth=1)
                      for i in range(5)]
    legend = ax.legend(handles=legend_patches, loc='upper center',
                       bbox_to_anchor=(0.5, -0.15), ncol=5, fontsize=9,
                       frameon=True, fancybox=True, framealpha=0.95,
                       prop={'family': CHINESE_FONT})
    legend.get_frame().set_edgecolor('#E5E7EB')

    # Style spines
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('white')

    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED MATRIX HEATMAP
# =============================================================================

def plot_matrix_heatmap(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """Create a beautiful ranked bar chart for matrix data."""
    fig, ax = plt.subplots(figsize=figsize or (14, 10))

    data_sorted = data.sort_values('mean', ascending=True)
    y_pos = np.arange(len(data_sorted))
    means = data_sorted['mean'].values

    # Create beautiful gradient colors based on score
    norm_scores = (means - 1) / 4  # Normalize to 0-1
    colors = plt.cm.RdYlGn(norm_scores)

    # Draw bars with shadow effect
    bars = ax.barh(y_pos, means, color=colors, edgecolor='white',
                   height=0.7, linewidth=2)

    # Add glow effect
    for bar in bars:
        bar.set_alpha(0.9)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=11, fontweight='medium', fontfamily=CHINESE_FONT)
    ax.set_xlabel("Mean Interest Score (1-5)", fontsize=12, fontweight='medium', color='#4B5563')
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)
    ax.set_xlim(0, 5.5)

    # Add value labels with beautiful styling
    for bar, mean_val, n in zip(bars, means, data_sorted['n']):
        # Score badge
        badge_color = LIKERT_COLORS_POLISHED[min(int(mean_val)-1, 4)]
        bbox_props = dict(boxstyle="round,pad=0.3", facecolor=badge_color,
                         edgecolor='white', linewidth=1.5, alpha=0.9)
        text = ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                       f"{mean_val:.2f}", va='center', fontsize=10,
                       fontweight='bold', color='white', bbox=bbox_props)

    # Add reference line
    ax.axvline(3, color='#9CA3AF', linestyle='--', alpha=0.5, linewidth=1.5)
    ax.text(3.05, len(data_sorted) - 0.5, 'Neutral', fontsize=9, color='#9CA3AF', style='italic')

    # Style spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#E5E7EB')
    ax.spines['bottom'].set_color('#E5E7EB')

    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('white')

    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED STACKED BAR FOR MATRIX
# =============================================================================

def plot_matrix_stacked(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """Create beautiful stacked bars showing full distribution."""
    fig, ax = plt.subplots(figsize=figsize or (16, 10))

    data_sorted = data.sort_values('mean', ascending=True)
    y_pos = np.arange(len(data_sorted))
    bar_height = 0.65

    for idx, row in data_sorted.iterrows():
        total = sum(row[f'dist_{r}'] for r in range(1, 6))
        if total == 0:
            continue

        left = 0
        i = data_sorted.index.get_loc(idx)
        for rating in range(1, 6):
            pct = row[f'dist_{rating}'] / total * 100
            bar = ax.barh(i, pct, left=left, color=LIKERT_COLORS_POLISHED[rating-1],
                         edgecolor='white', height=bar_height, linewidth=1.5)
            left += pct

    # Add mean scores with beautiful badges
    for i, (_, row) in enumerate(data_sorted.iterrows()):
        mean_val = row['mean']
        badge_color = LIKERT_COLORS_POLISHED[min(int(mean_val)-1, 4)]
        bbox_props = dict(boxstyle="round,pad=0.3", facecolor=badge_color,
                         edgecolor='white', linewidth=1.5, alpha=0.9)
        ax.text(103, i, f"x̄={row['mean']:.2f}", va='center', fontsize=10,
                fontweight='bold', color='white', bbox=bbox_props)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=11, fontweight='medium', fontfamily=CHINESE_FONT)
    ax.set_xlabel("Percentage (%)", fontsize=12, fontweight='medium', color='#4B5563')
    ax.set_xlim(0, 118)
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)

    # Legend
    legend_labels = ["Not Interested", "Slightly Uninterested",
                     "Neutral", "Interested", "Very Interested"]
    legend_patches = [mpatches.Patch(color=LIKERT_COLORS_POLISHED[i],
                                     label=legend_labels[i], ec='white', linewidth=1)
                      for i in range(5)]
    legend = ax.legend(handles=legend_patches, loc='upper center',
                       bbox_to_anchor=(0.5, -0.06), ncol=5, fontsize=9,
                       frameon=True, fancybox=True, framealpha=0.95,
                       prop={'family': CHINESE_FONT})
    legend.get_frame().set_edgecolor('#E5E7EB')

    # Style spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#E5E7EB')
    ax.spines['bottom'].set_color('#E5E7EB')

    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('white')

    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED MULTIPLE CHOICE BAR
# =============================================================================

def plot_multiple_choice(data: pd.DataFrame, title: str,
                         figsize: Tuple = None) -> plt.Figure:
    """Create beautiful horizontal bars for multiple choice."""
    fig, ax = plt.subplots(figsize=figsize or (12, 7))

    data_sorted = data.sort_values('percentage', ascending=True)
    y_pos = np.arange(len(data_sorted))

    # Beautiful gradient colors
    max_pct = data_sorted['percentage'].max()
    colors = plt.cm.Blues(data_sorted['percentage'] / max_pct * 0.6 + 0.4)

    bars = ax.barh(y_pos, data_sorted['percentage'], color=colors,
                   edgecolor='white', height=0.65, linewidth=2)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['option'], fontsize=11, fontweight='medium', fontfamily=CHINESE_FONT)
    ax.set_xlabel("Selection Rate (%)", fontsize=12, fontweight='medium', color='#4B5563')
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20, color=COLORS['dark'], fontfamily=CHINESE_FONT)

    # Add labels with beautiful styling
    for bar, pct, count in zip(bars, data_sorted['percentage'], data_sorted['count']):
        # Percentage badge
        bbox_props = dict(boxstyle="round,pad=0.3", facecolor=COLORS['primary'],
                         edgecolor='white', linewidth=1.5, alpha=0.9)
        ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height()/2,
                f"{pct:.1f}%", va='center', fontsize=10,
                fontweight='bold', color='white', bbox=bbox_props)

    ax.set_xlim(0, max_pct * 1.3)

    # Style spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#E5E7EB')
    ax.spines['bottom'].set_color('#E5E7EB')

    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('white')

    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED DEMOGRAPHICS GRID
# =============================================================================

def plot_demographics_grid(demo_data: Dict[str, pd.Series],
                           figsize: Tuple = None) -> plt.Figure:
    """Create beautiful grid of demographic charts."""
    fig, axes = plt.subplots(2, 2, figsize=figsize or (14, 12))
    axes = axes.flatten()

    titles = {
        'gender': 'Gender Distribution',
        'age': 'Age Distribution',
        'education': 'Education Level',
        'hk_travel_frequency': 'HK Travel Frequency'
    }

    color_sets = [
        ['#6366F1', '#EC4899'],
        PASTEL_COLORS[:6],
        ['#10B981', '#3B82F6', '#8B5CF6'],
        PASTEL_COLORS[:4],
    ]

    for i, (key, data) in enumerate(demo_data.items()):
        ax = axes[i]
        colors = color_sets[i][:len(data)]

        wedges, texts, autotexts = ax.pie(
            data.values,
            labels=None,
            colors=colors,
            autopct=lambda pct: f'{pct:.1f}%' if pct > 5 else '',
            startangle=90,
            pctdistance=0.75,
            wedgeprops=dict(width=0.5, edgecolor='white', linewidth=3),
            textprops={'fontsize': 10, 'fontweight': 'bold', 'color': 'white'}
        )

        for autotext in autotexts:
            autotext.set_path_effects([path_effects.withStroke(linewidth=2, foreground='#00000033')])

        # Center circle
        centre_circle = plt.Circle((0, 0), 0.35, fc='white', ec='#E5E7EB', linewidth=1.5)
        ax.add_patch(centre_circle)

        legend = ax.legend(wedges, data.index, loc='upper center',
                          bbox_to_anchor=(0.5, -0.05), ncol=2, fontsize=9,
                          frameon=True, fancybox=True, framealpha=0.95,
                          prop={'family': CHINESE_FONT})
        legend.get_frame().set_edgecolor('#E5E7EB')

        ax.set_title(titles.get(key, key), fontweight='bold', fontsize=13, color=COLORS['dark'],
                    fontfamily=CHINESE_FONT)

    fig.suptitle("Respondent Demographics Overview", fontsize=18,
                 fontweight='bold', y=1.02, color=COLORS['dark'])

    fig.patch.set_facecolor('white')
    plt.tight_layout()
    return fig


# =============================================================================
# POLISHED SUMMARY TABLE
# =============================================================================

def plot_summary_table(stats: Dict, title: str,
                       figsize: Tuple = None) -> plt.Figure:
    """Create beautiful summary statistics card."""
    fig, ax = plt.subplots(figsize=figsize or (10, 5))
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
    table.set_fontsize(12)
    table.scale(1.3, 2.0)

    # Style header with gradient-like effect
    for i in range(2):
        cell = table[(0, i)]
        cell.set_facecolor(COLORS['primary'])
        cell.set_text_props(color='white', fontweight='bold')
        cell.set_edgecolor('white')

    # Style data rows with alternating colors
    for i in range(1, len(table_data) + 1):
        for j in range(2):
            cell = table[(i, j)]
            cell.set_facecolor('#F9FAFB' if i % 2 == 0 else 'white')
            cell.set_edgecolor('#E5E7EB')

    ax.set_title(title, fontweight='bold', pad=30, fontsize=16, color=COLORS['dark'])

    fig.patch.set_facecolor('white')
    plt.tight_layout()
    return fig


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def save_figure(fig: plt.Figure, filename: str, output_dir: str = "output",
                dpi: int = 150, format: str = "png"):
    """Save figure to file with high quality."""
    import os
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.{format}")
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', facecolor='white',
                edgecolor='none', pad_inches=0.2)
    plt.close(fig)
    print(f"Saved: {filepath}")
    return filepath


def create_title(question_key: str, use_chinese: bool = False) -> str:
    """Generate chart title from question configuration."""
    q_config = QUESTIONS.get(question_key, {})
    if use_chinese:
        return q_config.get('label_cn', question_key)
    return q_config.get('label', question_key)
