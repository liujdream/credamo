#!/usr/bin/env python3
"""
Premium visualization module for survey analysis.
Professional-grade charts with stunning aesthetics and data storytelling.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.font_manager as fm
import matplotlib.patheffects as path_effects
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.collections import PatchCollection
import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Tuple
from config import (LIKERT_5_LABELS, QUESTIONS)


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

# Premium color palette - carefully curated for data viz
COLORS = {
    # Primary brand colors
    'primary': '#4F46E5',       # Indigo 600
    'primary_light': '#818CF8', # Indigo 400
    'primary_dark': '#3730A3',  # Indigo 800

    # Accent colors
    'accent': '#F59E0B',        # Amber 500
    'accent_light': '#FCD34D',  # Amber 300

    # Semantic colors
    'success': '#059669',       # Emerald 600
    'success_light': '#34D399', # Emerald 400
    'warning': '#D97706',       # Amber 600
    'danger': '#DC2626',        # Red 600
    'danger_light': '#F87171',  # Red 400

    # Neutrals
    'text': '#111827',          # Gray 900
    'text_secondary': '#6B7280', # Gray 500
    'text_muted': '#9CA3AF',    # Gray 400
    'background': '#FFFFFF',
    'surface': '#F9FAFB',       # Gray 50
    'border': '#E5E7EB',        # Gray 200
}

# Semantic Likert colors (red to green spectrum)
LIKERT_COLORS = ['#EF4444', '#F97316', '#EAB308', '#22C55E', '#059669']

# Beautiful gradient palettes for different chart types
CHART_PALETTES = {
    'sequential': ['#C7D2FE', '#A5B4FC', '#818CF8', '#6366F1', '#4F46E5', '#4338CA'],
    'diverging': ['#DC2626', '#F97316', '#FBBF24', '#A3E635', '#22C55E', '#059669'],
    'categorical': ['#6366F1', '#EC4899', '#14B8A6', '#F59E0B', '#8B5CF6', '#06B6D4'],
    'warm': ['#FEF3C7', '#FDE68A', '#FCD34D', '#FBBF24', '#F59E0B', '#D97706'],
    'cool': ['#CFFAFE', '#A5F3FC', '#67E8F9', '#22D3EE', '#06B6D4', '#0891B2'],
}

# Configure matplotlib for premium output
plt.rcParams['font.sans-serif'] = [CHINESE_FONT, 'Helvetica Neue', 'Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 200
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['axes.edgecolor'] = COLORS['border']
plt.rcParams['axes.labelcolor'] = COLORS['text']
plt.rcParams['text.color'] = COLORS['text']
plt.rcParams['xtick.color'] = COLORS['text_secondary']
plt.rcParams['ytick.color'] = COLORS['text_secondary']
plt.rcParams['grid.color'] = COLORS['border']
plt.rcParams['grid.alpha'] = 0.5


def add_watermark(fig, text="问卷分析报告"):
    """Add subtle watermark to figure."""
    fig.text(0.99, 0.01, text, fontsize=8, color=COLORS['text_muted'],
             ha='right', va='bottom', alpha=0.5, fontfamily=CHINESE_FONT)


# =============================================================================
# PREMIUM HORIZONTAL BAR CHART
# =============================================================================

def plot_horizontal_bar(data: pd.Series, title: str, xlabel: str = "Count",
                        color: str = None, show_percentage: bool = True,
                        figsize: Tuple = None, highlight_top: int = 0) -> plt.Figure:
    """Create a premium horizontal bar chart with visual hierarchy."""
    fig, ax = plt.subplots(figsize=figsize or (11, 6))

    if data is None or len(data) == 0:
        ax.text(0.5, 0.5, "No data available", ha='center', va='center',
                fontsize=14, transform=ax.transAxes, color=COLORS['text_muted'])
        return fig

    y_pos = np.arange(len(data))
    values = data.values
    total = data.sum()
    max_val = max(values) if len(values) > 0 else 1

    # Create color gradient based on value
    norm_vals = values / max_val
    colors = []
    for i, nv in enumerate(norm_vals):
        if highlight_top and i < highlight_top:
            colors.append(COLORS['primary'])
        else:
            # Gradient from light to dark based on value
            colors.append(plt.cm.Blues(0.4 + nv * 0.5))

    # Draw bars with rounded appearance
    bars = ax.barh(y_pos, values, color=colors, edgecolor='white',
                   height=0.7, linewidth=0, zorder=3)

    # Add subtle shadow effect
    for bar in bars:
        shadow = plt.Rectangle((bar.get_x(), bar.get_y() - 0.02),
                               bar.get_width(), bar.get_height(),
                               color='black', alpha=0.03, zorder=2)
        ax.add_patch(shadow)

    # Style y-axis labels
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data.index, fontsize=11, fontfamily=CHINESE_FONT,
                       fontweight='medium', color=COLORS['text'])

    # Add value labels
    for bar, val in zip(bars, values):
        if show_percentage and total > 0:
            pct = val / total * 100
            label = f"{int(val):,} ({pct:.1f}%)"
        else:
            label = f"{int(val):,}"

        # Position label outside or inside bar based on width
        if bar.get_width() > max_val * 0.3:
            ax.text(bar.get_width() - max_val * 0.02, bar.get_y() + bar.get_height()/2,
                   label, va='center', ha='right', fontsize=10, fontweight='bold',
                   color='white', fontfamily=CHINESE_FONT)
        else:
            ax.text(bar.get_width() + max_val * 0.02, bar.get_y() + bar.get_height()/2,
                   label, va='center', ha='left', fontsize=10, fontweight='medium',
                   color=COLORS['text_secondary'], fontfamily=CHINESE_FONT)

    ax.set_xlim(0, max_val * 1.15)
    ax.invert_yaxis()

    # Clean styling
    ax.set_xlabel(xlabel, fontsize=11, fontweight='medium', color=COLORS['text_secondary'],
                 labelpad=10)
    ax.set_title(title, fontsize=15, fontweight='bold', color=COLORS['text'],
                pad=15, fontfamily=CHINESE_FONT, loc='left')

    # Remove spines except bottom
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(COLORS['border'])
    ax.spines['bottom'].set_linewidth(0.5)

    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', colors=COLORS['text_muted'])

    # Subtle grid
    ax.xaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['border'], zorder=1)
    ax.set_axisbelow(True)

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM DONUT CHART
# =============================================================================

def plot_donut(data: pd.Series, title: str, colors: List[str] = None,
               figsize: Tuple = None) -> plt.Figure:
    """Create a premium donut chart with elegant styling."""
    fig, ax = plt.subplots(figsize=figsize or (10, 8))

    # Use categorical palette if not specified
    colors = colors or CHART_PALETTES['categorical'][:len(data)]

    # Sort data for better visual flow
    data_sorted = data.sort_values(ascending=False)

    # Create donut chart
    wedges, texts, autotexts = ax.pie(
        data_sorted.values,
        labels=None,
        colors=colors,
        autopct=lambda pct: f'{pct:.1f}%' if pct > 5 else '',
        startangle=90,
        pctdistance=0.75,
        wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2),
        textprops={'fontsize': 11, 'fontweight': 'bold', 'fontfamily': CHINESE_FONT}
    )

    # Style percentage labels
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')

    # Elegant center design
    center_circle = plt.Circle((0, 0), 0.35, fc='white', ec=COLORS['border'], linewidth=1)
    ax.add_patch(center_circle)

    # Center statistics (Chinese label)
    total = int(data.sum())
    ax.text(0, 0.08, f'{total:,}', ha='center', va='center',
            fontsize=32, fontweight='bold', color=COLORS['text'], fontfamily=CHINESE_FONT)
    ax.text(0, -0.12, '份回答', ha='center', va='center',
            fontsize=10, color=COLORS['text_muted'], fontfamily=CHINESE_FONT)

    # Premium legend with values
    legend_labels = [f'{idx} ({val:,})' for idx, val in data_sorted.items()]
    legend = ax.legend(wedges, legend_labels,
                       loc="center left",
                       bbox_to_anchor=(1.05, 0.5),
                       fontsize=10,
                       frameon=False,
                       prop={'family': CHINESE_FONT})

    for text in legend.get_texts():
        text.set_color(COLORS['text'])

    ax.set_title(title, fontsize=15, fontweight='bold', pad=20,
                color=COLORS['text'], fontfamily=CHINESE_FONT, loc='center')

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM LIKERT BAR
# =============================================================================

def plot_likert_bar(distribution: pd.Series, mean: float, title: str,
                    show_mean: bool = True, figsize: Tuple = None) -> plt.Figure:
    """Create a premium Likert scale visualization with clear storytelling."""
    fig, ax = plt.subplots(figsize=figsize or (12, 3.5))

    total = distribution.sum()
    percentages = distribution / total * 100 if total > 0 else distribution

    # Create stacked bar
    left = 0
    for i, (rating, pct) in enumerate(percentages.items()):
        bar = ax.barh(0, pct, left=left, color=LIKERT_COLORS[i],
                      height=0.5, linewidth=0, zorder=3)

        # Add percentage label for segments > 8%
        if pct > 8:
            ax.text(left + pct/2, 0, f"{pct:.0f}%",
                   ha='center', va='center', fontsize=10, fontweight='bold',
                   color='white', fontfamily=CHINESE_FONT, zorder=4)
        left += pct

    # Mean indicator with elegant marker
    if show_mean:
        mean_pos = (mean - 1) / 4 * 100

        # Diamond marker
        ax.scatter([mean_pos], [0.38], marker='v', s=150, color=COLORS['text'],
                  zorder=5, edgecolors='white', linewidth=2)

        # Mean label
        ax.text(mean_pos, 0.55, f"Mean: {mean:.2f}", ha='center', fontsize=11,
                fontweight='bold', color=COLORS['text'], fontfamily=CHINESE_FONT,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                         edgecolor=COLORS['border'], linewidth=1))

    ax.set_xlim(0, 100)
    ax.set_ylim(-0.4, 0.8)
    ax.set_yticks([])

    # X-axis styling (Chinese label)
    ax.set_xlabel("回答分布 (%)", fontsize=10,
                 color=COLORS['text_secondary'], labelpad=8, fontfamily=CHINESE_FONT)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15,
                color=COLORS['text'], fontfamily=CHINESE_FONT, loc='left')

    # Clean spines
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.tick_params(axis='x', colors=COLORS['text_muted'], length=0)

    # Compact legend below chart (Chinese labels)
    legend_labels = ['1分-完全没兴趣', '2分-不太感兴趣', '3分-一般', '4分-感兴趣', '5分-非常感兴趣']
    legend_patches = [mpatches.Patch(color=LIKERT_COLORS[i], label=legend_labels[i])
                      for i in range(5)]
    legend = ax.legend(handles=legend_patches, loc='upper center',
                       bbox_to_anchor=(0.5, -0.2), ncol=5, fontsize=8,
                       frameon=False, prop={'family': CHINESE_FONT})

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM MATRIX RANKED BAR
# =============================================================================

def plot_matrix_heatmap(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """Create a premium ranked bar chart with score indicators."""
    fig, ax = plt.subplots(figsize=figsize or (12, 9))

    data_sorted = data.sort_values('mean', ascending=True)
    y_pos = np.arange(len(data_sorted))
    means = data_sorted['mean'].values

    # Color bars by score (semantic coloring)
    colors = []
    for m in means:
        if m >= 4.5:
            colors.append(COLORS['success'])
        elif m >= 4.0:
            colors.append(COLORS['success_light'])
        elif m >= 3.5:
            colors.append(COLORS['accent'])
        elif m >= 3.0:
            colors.append(COLORS['warning'])
        else:
            colors.append(COLORS['danger_light'])

    # Draw bars
    bars = ax.barh(y_pos, means, color=colors, height=0.7, linewidth=0, zorder=3)

    # Add item labels on left
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=11, fontfamily=CHINESE_FONT,
                       fontweight='medium', color=COLORS['text'])

    # Score badges on bars
    for bar, mean_val in zip(bars, means):
        # Score text inside bar
        ax.text(bar.get_width() - 0.08, bar.get_y() + bar.get_height()/2,
               f"{mean_val:.2f}", va='center', ha='right', fontsize=11,
               fontweight='bold', color='white', fontfamily=CHINESE_FONT, zorder=4)

    ax.set_xlim(0, 5.2)
    ax.set_xlabel("平均兴趣分数", fontsize=11, color=COLORS['text_secondary'], labelpad=10, fontfamily=CHINESE_FONT)
    ax.set_title(title, fontsize=15, fontweight='bold', pad=15,
                color=COLORS['text'], fontfamily=CHINESE_FONT, loc='left')

    # Reference lines
    ax.axvline(3, color=COLORS['border'], linestyle='--', alpha=0.7, linewidth=1, zorder=1)
    ax.axvline(4, color=COLORS['border'], linestyle='--', alpha=0.7, linewidth=1, zorder=1)

    # Annotations for reference (Chinese)
    ax.text(3, len(data_sorted) + 0.3, '一般', fontsize=8, color=COLORS['text_muted'],
           ha='center', style='italic', fontfamily=CHINESE_FONT)
    ax.text(4, len(data_sorted) + 0.3, '感兴趣', fontsize=8, color=COLORS['text_muted'],
           ha='center', style='italic', fontfamily=CHINESE_FONT)

    # Clean spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(COLORS['border'])

    ax.tick_params(axis='y', length=0)
    ax.xaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['border'], zorder=1)

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM STACKED BAR FOR MATRIX
# =============================================================================

def plot_matrix_stacked(data: pd.DataFrame, title: str,
                        figsize: Tuple = None) -> plt.Figure:
    """Create premium stacked distribution bars."""
    fig, ax = plt.subplots(figsize=figsize or (14, 9))

    data_sorted = data.sort_values('mean', ascending=True)
    y_pos = np.arange(len(data_sorted))
    bar_height = 0.65

    # Draw stacked bars
    for idx, row in data_sorted.iterrows():
        total = sum(row[f'dist_{r}'] for r in range(1, 6))
        if total == 0:
            continue

        left = 0
        i = data_sorted.index.get_loc(idx)
        for rating in range(1, 6):
            pct = row[f'dist_{rating}'] / total * 100
            ax.barh(i, pct, left=left, color=LIKERT_COLORS[rating-1],
                   height=bar_height, linewidth=0, zorder=3)
            left += pct

    # Mean score badges
    for i, (_, row) in enumerate(data_sorted.iterrows()):
        mean_val = row['mean']
        # Color based on score
        if mean_val >= 4.0:
            badge_color = COLORS['success']
        elif mean_val >= 3.5:
            badge_color = COLORS['accent']
        else:
            badge_color = COLORS['text_secondary']

        ax.text(102, i, f"{mean_val:.2f}", va='center', fontsize=10,
                fontweight='bold', color=badge_color, fontfamily=CHINESE_FONT)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['item'], fontsize=10, fontfamily=CHINESE_FONT,
                       color=COLORS['text'])
    ax.set_xlabel("回答分布 (%)", fontsize=11,
                 color=COLORS['text_secondary'], labelpad=10, fontfamily=CHINESE_FONT)
    ax.set_xlim(0, 110)
    ax.set_title(title, fontsize=15, fontweight='bold', pad=15,
                color=COLORS['text'], fontfamily=CHINESE_FONT, loc='left')

    # Legend (Chinese labels)
    legend_labels = ['完全没兴趣', '不太感兴趣', '一般', '感兴趣', '非常感兴趣']
    legend_patches = [mpatches.Patch(color=LIKERT_COLORS[i], label=legend_labels[i])
                      for i in range(5)]
    ax.legend(handles=legend_patches, loc='upper center',
              bbox_to_anchor=(0.5, -0.08), ncol=5, fontsize=9,
              frameon=False, prop={'family': CHINESE_FONT})

    # Clean spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(COLORS['border'])

    ax.tick_params(axis='y', length=0)

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM MULTIPLE CHOICE BAR
# =============================================================================

def plot_multiple_choice(data: pd.DataFrame, title: str,
                         figsize: Tuple = None) -> plt.Figure:
    """Create premium multiple choice visualization."""
    fig, ax = plt.subplots(figsize=figsize or (11, 7))

    data_sorted = data.sort_values('percentage', ascending=True)
    y_pos = np.arange(len(data_sorted))

    max_pct = data_sorted['percentage'].max()

    # Color intensity based on percentage
    colors = []
    for pct in data_sorted['percentage']:
        intensity = 0.4 + (pct / max_pct) * 0.5
        colors.append(plt.cm.Blues(intensity))

    # Draw bars
    bars = ax.barh(y_pos, data_sorted['percentage'], color=colors,
                   height=0.65, linewidth=0, zorder=3)

    # Style labels
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted['option'], fontsize=11, fontfamily=CHINESE_FONT,
                       fontweight='medium', color=COLORS['text'])

    # Value labels
    for bar, pct, count in zip(bars, data_sorted['percentage'], data_sorted['count']):
        label = f"{pct:.1f}% (n={int(count)})"

        if bar.get_width() > max_pct * 0.4:
            ax.text(bar.get_width() - 1, bar.get_y() + bar.get_height()/2,
                   label, va='center', ha='right', fontsize=10,
                   fontweight='bold', color='white', fontfamily=CHINESE_FONT)
        else:
            ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                   label, va='center', ha='left', fontsize=10,
                   fontweight='medium', color=COLORS['text_secondary'], fontfamily=CHINESE_FONT)

    ax.set_xlim(0, max_pct * 1.2)
    ax.set_xlabel("选择率 (%)", fontsize=11, color=COLORS['text_secondary'], labelpad=10, fontfamily=CHINESE_FONT)
    ax.set_title(title, fontsize=15, fontweight='bold', pad=15,
                color=COLORS['text'], fontfamily=CHINESE_FONT, loc='left')

    # Clean spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(COLORS['border'])

    ax.tick_params(axis='y', length=0)
    ax.xaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['border'], zorder=1)

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM DEMOGRAPHICS GRID
# =============================================================================

def plot_demographics_grid(demo_data: Dict[str, pd.Series],
                           figsize: Tuple = None) -> plt.Figure:
    """Create premium demographic overview with mini donuts."""
    fig, axes = plt.subplots(2, 2, figsize=figsize or (12, 10))
    axes = axes.flatten()

    titles = {
        'gender': '性别',
        'age': '年龄段',
        'education': '学历',
        'hk_travel_frequency': '每年赴港次数'
    }

    color_sets = [
        [COLORS['primary'], COLORS['accent']],
        CHART_PALETTES['categorical'][:6],
        [COLORS['success'], COLORS['primary'], COLORS['accent']],
        CHART_PALETTES['cool'][:4],
    ]

    for i, (key, data) in enumerate(demo_data.items()):
        ax = axes[i]
        colors = color_sets[i][:len(data)]

        # Create donut
        wedges, texts, autotexts = ax.pie(
            data.values,
            labels=None,
            colors=colors,
            autopct=lambda pct: f'{pct:.0f}%' if pct > 8 else '',
            startangle=90,
            pctdistance=0.75,
            wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2),
            textprops={'fontsize': 10, 'fontweight': 'bold', 'color': 'white',
                      'fontfamily': CHINESE_FONT}
        )

        # Center
        center = plt.Circle((0, 0), 0.35, fc='white')
        ax.add_patch(center)

        # Center label - show top category
        top_idx = data.idxmax()
        top_pct = data.max() / data.sum() * 100
        ax.text(0, 0, f'{top_pct:.0f}%', ha='center', va='center',
               fontsize=18, fontweight='bold', color=COLORS['text'], fontfamily=CHINESE_FONT)

        # Legend
        legend = ax.legend(wedges, data.index, loc='upper center',
                          bbox_to_anchor=(0.5, -0.02), ncol=2, fontsize=8,
                          frameon=False, prop={'family': CHINESE_FONT})

        ax.set_title(titles.get(key, key), fontweight='bold', fontsize=12,
                    color=COLORS['text'], pad=10, fontfamily=CHINESE_FONT)

    fig.suptitle("受访者人口统计", fontsize=16, fontweight='bold',
                y=0.98, color=COLORS['text'], fontfamily=CHINESE_FONT)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    add_watermark(fig)
    return fig


# =============================================================================
# PREMIUM SUMMARY TABLE
# =============================================================================

def plot_summary_table(stats: Dict, title: str,
                       figsize: Tuple = None) -> plt.Figure:
    """Create premium summary statistics card."""
    fig, ax = plt.subplots(figsize=figsize or (9, 5))
    ax.axis('off')

    # Prepare data
    table_data = []
    for key, value in stats.items():
        if value is not None:
            label = key.replace('_', ' ').title()
            if isinstance(value, float):
                table_data.append([label, f"{value:.2f}"])
            else:
                table_data.append([label, f"{value:,}" if isinstance(value, int) else str(value)])

    # Create table (Chinese headers)
    table = ax.table(
        cellText=table_data,
        colLabels=['指标', '数值'],
        loc='center',
        cellLoc='left',
        colWidths=[0.55, 0.35]
    )

    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 2.0)

    # Style header
    for i in range(2):
        cell = table[(0, i)]
        cell.set_facecolor(COLORS['primary'])
        cell.set_text_props(color='white', fontweight='bold', fontfamily=CHINESE_FONT)
        cell.set_edgecolor('white')

    # Style data rows
    for i in range(1, len(table_data) + 1):
        for j in range(2):
            cell = table[(i, j)]
            cell.set_facecolor(COLORS['surface'] if i % 2 == 0 else 'white')
            cell.set_edgecolor(COLORS['border'])
            cell.set_text_props(fontfamily=CHINESE_FONT)

    ax.set_title(title, fontweight='bold', pad=25, fontsize=15,
                color=COLORS['text'], fontfamily=CHINESE_FONT)

    plt.tight_layout()
    add_watermark(fig)
    return fig


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def save_figure(fig: plt.Figure, filename: str, output_dir: str = "output_premium",
                dpi: int = 200, format: str = "png"):
    """Save figure with premium quality."""
    import os
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.{format}")
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', facecolor='white',
                edgecolor='none', pad_inches=0.15)
    plt.close(fig)
    print(f"Saved: {filepath}")
    return filepath


def create_title(question_key: str, use_chinese: bool = False) -> str:
    """Generate chart title from question configuration."""
    q_config = QUESTIONS.get(question_key, {})
    if use_chinese:
        return q_config.get('label_cn', question_key)
    return q_config.get('label', question_key)
