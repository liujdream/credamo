#!/usr/bin/env python3
"""
Premium analysis script for Kat O Sustainable Tourism Survey
Generates stunning, professional-grade visualizations.
"""

import os
import pandas as pd
from datetime import datetime

from config import QUESTIONS
from data_loader import (
    load_survey_data,
    get_single_choice_data,
    get_multiple_choice_data,
    get_likert_data,
    get_matrix_likert_data,
    get_open_ended_data,
    get_demographics_summary,
    check_data_quality,
)
from visualizers_premium import (
    plot_horizontal_bar,
    plot_donut,
    plot_likert_bar,
    plot_matrix_heatmap,
    plot_matrix_stacked,
    plot_multiple_choice,
    plot_demographics_grid,
    plot_summary_table,
    save_figure,
    create_title,
)

OUTPUT_DIR = "output_premium"


def analyze_demographics(df: pd.DataFrame, output_dir: str):
    """Analyze demographics."""
    print("\n[Demographics]")
    demo_data = get_demographics_summary(df)

    fig = plot_demographics_grid(demo_data)
    save_figure(fig, "01_demographics_overview", output_dir)

    for i, (key, data) in enumerate(demo_data.items()):
        fig = plot_donut(data, create_title(key))
        save_figure(fig, f"01_{chr(97+i)}_{key}", output_dir)


def analyze_awareness(df: pd.DataFrame, output_dir: str):
    """Analyze awareness."""
    print("\n[Awareness]")

    awareness_data = get_single_choice_data(df, "awareness")
    fig = plot_donut(awareness_data, "Awareness of Kat O (吉澳)")
    save_figure(fig, "02_awareness_level", output_dir)

    channels_data = get_multiple_choice_data(df, "info_channels")
    fig = plot_multiple_choice(channels_data, "How Did You Learn About Kat O?")
    save_figure(fig, "02_info_channels", output_dir)


def analyze_activity_interests(df: pd.DataFrame, output_dir: str):
    """Analyze activity interests."""
    print("\n[Activity Interests]")

    food_data = get_likert_data(df, "food_carnival_interest")
    fig = plot_likert_bar(food_data['distribution'], food_data['mean'],
                          "Interest in Village Food Carnival")
    save_figure(fig, "03_food_carnival_interest", output_dir)

    cultural_data = get_likert_data(df, "cultural_activity_interest")
    fig = plot_likert_bar(cultural_data['distribution'], cultural_data['mean'],
                          "Interest in Cultural Interactive Activities")
    save_figure(fig, "03_cultural_activity_interest", output_dir)

    duration_data = get_single_choice_data(df, "activity_duration")
    fig = plot_horizontal_bar(duration_data, "Preferred Duration for Culture+Food Activities")
    save_figure(fig, "03_activity_duration", output_dir)

    matrix_data = get_matrix_likert_data(df, "immersive_experiences")
    fig = plot_matrix_heatmap(matrix_data, "Interest in Immersive Experiences")
    save_figure(fig, "03_immersive_experiences_ranked", output_dir)

    fig = plot_matrix_stacked(matrix_data, "Immersive Experiences - Distribution")
    save_figure(fig, "03_immersive_experiences_distribution", output_dir)

    island_data = get_likert_data(df, "island_hopping_interest")
    fig = plot_likert_bar(island_data['distribution'], island_data['mean'],
                          "Interest in Multi-island Trip")
    save_figure(fig, "03_island_hopping_interest", output_dir)


def analyze_focus_issues(df: pd.DataFrame, output_dir: str):
    """Analyze priorities and concerns."""
    print("\n[Priorities & Concerns]")

    priorities_data = get_multiple_choice_data(df, "tourism_priorities")
    fig = plot_multiple_choice(priorities_data, "What Do You Value Most in Tourism Activities?")
    save_figure(fig, "04_tourism_priorities", output_dir)

    concerns_data = get_multiple_choice_data(df, "concerns")
    fig = plot_multiple_choice(concerns_data, "Main Concerns About Visiting Kat O")
    save_figure(fig, "04_concerns", output_dir)

    pay_data = get_single_choice_data(df, "willingness_to_pay")
    fig = plot_horizontal_bar(pay_data, "Willingness to Pay for Guide/Dining Services")
    save_figure(fig, "04_willingness_to_pay", output_dir)


def analyze_pretrip_needs(df: pd.DataFrame, output_dir: str):
    """Analyze pre-trip needs."""
    print("\n[Pre-trip Needs]")

    guide_data = get_multiple_choice_data(df, "guide_content")
    fig = plot_multiple_choice(guide_data, "What Content Would You Want in a Travel Guide?")
    save_figure(fig, "05_guide_content", output_dir)


def generate_summary_report(df: pd.DataFrame, output_dir: str):
    """Generate summary."""
    print("\n[Summary]")

    quality = check_data_quality(df)
    fig = plot_summary_table(quality, "Survey Data Quality Summary")
    save_figure(fig, "00_data_quality_summary", output_dir)


def main():
    """Run premium analysis."""
    print("=" * 50)
    print("PREMIUM SURVEY ANALYSIS")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    data_path = os.path.join(os.path.dirname(__file__), "answers.xlsx")
    output_dir = os.path.join(os.path.dirname(__file__), OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)

    df = load_survey_data(data_path)

    analyze_demographics(df, output_dir)
    analyze_awareness(df, output_dir)
    analyze_activity_interests(df, output_dir)
    analyze_focus_issues(df, output_dir)
    analyze_pretrip_needs(df, output_dir)
    generate_summary_report(df, output_dir)

    print("\n" + "=" * 50)
    print(f"COMPLETE! Charts saved to: {output_dir}")
    print("=" * 50)


if __name__ == "__main__":
    main()
