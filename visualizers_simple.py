#!/usr/bin/env python3
"""
简易版可视化模块 - 所有图表使用直方图显示分布
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import pandas as pd
from typing import Dict, Tuple


def find_chinese_font():
    """查找支持中文的字体"""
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
print(f"使用字体: {CHINESE_FONT}")

# 配色方案
COLORS = {
    'primary': '#4F46E5',
    'bars': '#5B8FF9',
    'mean_line': '#E8684A',
    'text': '#333333',
    'text_secondary': '#666666',
    'grid': '#E5E7EB',
}

# 配置matplotlib
plt.rcParams['font.sans-serif'] = [CHINESE_FONT, 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 150


def plot_distribution_bar(data: pd.Series, title: str, xlabel: str = "选项",
                          ylabel: str = "人数", show_mean: bool = False,
                          mean_value: float = None, figsize: Tuple = (10, 6)) -> plt.Figure:
    """
    绘制分布直方图

    Args:
        data: Series，index为选项，values为人数
        title: 图表标题
        xlabel: X轴标签
        ylabel: Y轴标签
        show_mean: 是否显示均值线
        mean_value: 均值（用于Likert量表题）
        figsize: 图表尺寸
    """
    fig, ax = plt.subplots(figsize=figsize)

    if data is None or len(data) == 0:
        ax.text(0.5, 0.5, "无数据", ha='center', va='center',
                fontsize=14, transform=ax.transAxes, fontfamily=CHINESE_FONT)
        return fig

    x_pos = np.arange(len(data))
    values = data.values
    labels = [str(label) for label in data.index]
    total = sum(values)

    # 绘制柱状图
    bars = ax.bar(x_pos, values, color=COLORS['bars'], edgecolor='white',
                  linewidth=1, width=0.6, zorder=3)

    # 在柱子上方添加数值和百分比
    for bar, val in zip(bars, values):
        pct = val / total * 100 if total > 0 else 0
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(values)*0.02,
                f'{int(val)}\n({pct:.1f}%)', ha='center', va='bottom',
                fontsize=9, fontfamily=CHINESE_FONT, color=COLORS['text'])

    # 如果显示均值线（用于Likert量表）
    if show_mean and mean_value is not None:
        # 均值位置（0-indexed）
        mean_pos = mean_value - 1  # 因为Likert是1-5，x_pos是0-4
        ax.axvline(mean_pos, color=COLORS['mean_line'], linestyle='--',
                   linewidth=2, zorder=4, label=f'均值: {mean_value:.2f}')
        ax.legend(loc='upper right', fontsize=10, prop={'family': CHINESE_FONT})

    # 设置X轴标签
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels, fontsize=10, fontfamily=CHINESE_FONT,
                       rotation=0 if len(labels) <= 6 else 15, ha='center' if len(labels) <= 6 else 'right')

    # 标题和轴标签
    ax.set_title(title, fontsize=14, fontweight='bold', fontfamily=CHINESE_FONT,
                 pad=15, color=COLORS['text'])
    ax.set_xlabel(xlabel, fontsize=11, fontfamily=CHINESE_FONT, color=COLORS['text_secondary'])
    ax.set_ylabel(ylabel, fontsize=11, fontfamily=CHINESE_FONT, color=COLORS['text_secondary'])

    # 样式
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(COLORS['grid'])
    ax.spines['bottom'].set_color(COLORS['grid'])
    ax.yaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['grid'], zorder=1)
    ax.set_axisbelow(True)

    # 调整Y轴上限
    ax.set_ylim(0, max(values) * 1.2)

    plt.tight_layout()
    return fig


def plot_multiple_choice_bar(data: pd.DataFrame, title: str,
                             figsize: Tuple = (10, 6)) -> plt.Figure:
    """
    绘制多选题分布直方图

    Args:
        data: DataFrame with 'option' and 'count'/'percentage' columns
        title: 图表标题
    """
    fig, ax = plt.subplots(figsize=figsize)

    # 按选择人数排序
    data_sorted = data.sort_values('count', ascending=True)

    y_pos = np.arange(len(data_sorted))
    counts = data_sorted['count'].values
    labels = data_sorted['option'].values
    total_respondents = 200  # 总受访者数

    # 绘制水平柱状图
    bars = ax.barh(y_pos, counts, color=COLORS['bars'], edgecolor='white',
                   height=0.6, linewidth=1, zorder=3)

    # 添加数值标签
    for bar, count in zip(bars, counts):
        pct = count / total_respondents * 100
        ax.text(bar.get_width() + max(counts)*0.02, bar.get_y() + bar.get_height()/2,
                f'{int(count)} ({pct:.1f}%)', va='center', ha='left',
                fontsize=9, fontfamily=CHINESE_FONT, color=COLORS['text'])

    # 设置Y轴标签
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=10, fontfamily=CHINESE_FONT)

    # 标题和轴标签
    ax.set_title(title, fontsize=14, fontweight='bold', fontfamily=CHINESE_FONT,
                 pad=15, color=COLORS['text'])
    ax.set_xlabel("选择人数", fontsize=11, fontfamily=CHINESE_FONT, color=COLORS['text_secondary'])

    # 样式
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(COLORS['grid'])
    ax.spines['bottom'].set_color(COLORS['grid'])
    ax.xaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['grid'], zorder=1)
    ax.set_axisbelow(True)
    ax.set_xlim(0, max(counts) * 1.25)

    plt.tight_layout()
    return fig


def plot_likert_distribution(distribution: pd.Series, mean: float, title: str,
                             figsize: Tuple = (10, 5)) -> plt.Figure:
    """
    绘制Likert量表分布直方图，显示均值

    Args:
        distribution: Series，index为1-5分，values为人数
        mean: 均值
        title: 图表标题
    """
    # Likert标签
    likert_labels = {
        1: '1分\n完全没兴趣',
        2: '2分\n不太感兴趣',
        3: '3分\n一般',
        4: '4分\n感兴趣',
        5: '5分\n非常感兴趣'
    }

    # 创建带标签的Series
    labeled_dist = pd.Series(
        {likert_labels[i]: distribution.get(i, 0) for i in range(1, 6)}
    )

    return plot_distribution_bar(
        labeled_dist, title,
        xlabel="评分", ylabel="人数",
        show_mean=True, mean_value=mean,
        figsize=figsize
    )


def plot_matrix_summary(data: pd.DataFrame, title: str,
                        figsize: Tuple = (12, 8)) -> plt.Figure:
    """
    绘制矩阵题汇总图（水平柱状图显示各项均值）

    Args:
        data: DataFrame with 'item' and 'mean' columns
        title: 图表标题
    """
    fig, ax = plt.subplots(figsize=figsize)

    data_sorted = data.sort_values('mean', ascending=True)

    y_pos = np.arange(len(data_sorted))
    means = data_sorted['mean'].values
    labels = data_sorted['item'].values

    # 颜色根据均值变化
    colors = []
    for m in means:
        if m >= 4.5:
            colors.append('#52C41A')  # 绿色
        elif m >= 4.0:
            colors.append('#73D13D')
        elif m >= 3.5:
            colors.append('#FAAD14')  # 黄色
        else:
            colors.append('#FF7A45')  # 橙色

    # 绘制水平柱状图
    bars = ax.barh(y_pos, means, color=colors, edgecolor='white',
                   height=0.6, linewidth=1, zorder=3)

    # 添加均值标签
    for bar, mean_val in zip(bars, means):
        ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height()/2,
                f'{mean_val:.2f}', va='center', ha='left',
                fontsize=10, fontweight='bold', fontfamily=CHINESE_FONT,
                color=COLORS['text'])

    # 设置Y轴标签
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=10, fontfamily=CHINESE_FONT)

    # 标题和轴标签
    ax.set_title(title, fontsize=14, fontweight='bold', fontfamily=CHINESE_FONT,
                 pad=15, color=COLORS['text'])
    ax.set_xlabel("平均分 (1-5分)", fontsize=11, fontfamily=CHINESE_FONT,
                  color=COLORS['text_secondary'])

    # 参考线
    ax.axvline(3, color=COLORS['grid'], linestyle='--', linewidth=1, zorder=1)
    ax.axvline(4, color=COLORS['grid'], linestyle='--', linewidth=1, zorder=1)
    ax.text(3, len(data_sorted), '一般', fontsize=8, ha='center',
            color=COLORS['text_secondary'], fontfamily=CHINESE_FONT)
    ax.text(4, len(data_sorted), '感兴趣', fontsize=8, ha='center',
            color=COLORS['text_secondary'], fontfamily=CHINESE_FONT)

    # 样式
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(COLORS['grid'])
    ax.spines['bottom'].set_color(COLORS['grid'])
    ax.xaxis.grid(True, linestyle='-', alpha=0.3, color=COLORS['grid'], zorder=1)
    ax.set_axisbelow(True)
    ax.set_xlim(0, 5.5)

    plt.tight_layout()
    return fig


def save_figure(fig: plt.Figure, filename: str, output_dir: str = "output_simple"):
    """保存图表"""
    import os
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.png")
    fig.savefig(filepath, dpi=150, bbox_inches='tight', facecolor='white',
                edgecolor='none', pad_inches=0.1)
    plt.close(fig)
    print(f"已保存: {filepath}")
    return filepath
