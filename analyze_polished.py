#!/usr/bin/env python3
"""
Polished analysis script for Kat O Sustainable Tourism Survey
Generates beautiful, modern visualizations with enhanced styling.

Usage:
    python analyze_polished.py

Output:
    - Polished charts saved to ./output_polished/ directory
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

from config import QUESTIONS, OUTPUT_DIR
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
from visualizers_polished import (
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

# Override output directory for polished charts
POLISHED_OUTPUT_DIR = "output_polished"


# =============================================================================
# MAIN ANALYSIS FUNCTIONS
# =============================================================================

def analyze_demographics(df: pd.DataFrame, output_dir: str):
    """Analyze and visualize demographic data."""
    print("\n" + "="*60)
    print("SECTION: DEMOGRAPHICS")
    print("="*60)

    demo_data = get_demographics_summary(df)

    # Print summary
    for key, data in demo_data.items():
        print(f"\n{QUESTIONS[key]['label']}:")
        for idx, val in data.items():
            print(f"  {idx}: {val} ({val/data.sum()*100:.1f}%)")

    # Create combined grid visualization
    fig = plot_demographics_grid(demo_data)
    save_figure(fig, "01_demographics_overview", output_dir)

    # Individual charts for each demographic
    for i, (key, data) in enumerate(demo_data.items()):
        fig = plot_donut(data, create_title(key))
        save_figure(fig, f"01_{chr(97+i)}_{key}", output_dir)


def analyze_awareness(df: pd.DataFrame, output_dir: str):
    """Analyze destination awareness questions."""
    print("\n" + "="*60)
    print("SECTION: DESTINATION AWARENESS")
    print("="*60)

    # Q1: Awareness level
    awareness_data = get_single_choice_data(df, "awareness")
    print(f"\nAwareness of Kat O:")
    for idx, val in awareness_data.items():
        print(f"  {idx}: {val} ({val/awareness_data.sum()*100:.1f}%)")

    fig = plot_donut(awareness_data, "Awareness of Kat O (吉澳)")
    save_figure(fig, "02_awareness_level", output_dir)

    # Q2: Information channels
    channels_data = get_multiple_choice_data(df, "info_channels")
    print(f"\nInformation Channels:")
    for _, row in channels_data.iterrows():
        print(f"  {row['option']}: {row['count']} ({row['percentage']:.1f}%)")

    fig = plot_multiple_choice(channels_data, "How Did You Learn About Kat O?")
    save_figure(fig, "02_info_channels", output_dir)


def analyze_activity_interests(df: pd.DataFrame, output_dir: str):
    """Analyze activity interest preferences."""
    print("\n" + "="*60)
    print("SECTION: ACTIVITY INTEREST PREFERENCES")
    print("="*60)

    # Q1: Food carnival interest
    food_data = get_likert_data(df, "food_carnival_interest")
    print(f"\nFood Carnival Interest: Mean={food_data['mean']:.2f}, Median={food_data['median']:.1f}")
    fig = plot_likert_bar(food_data['distribution'], food_data['mean'],
                          "Interest in Village Food Carnival")
    save_figure(fig, "03_food_carnival_interest", output_dir)

    # Q2: Cultural activity interest
    cultural_data = get_likert_data(df, "cultural_activity_interest")
    print(f"Cultural Activity Interest: Mean={cultural_data['mean']:.2f}, Median={cultural_data['median']:.1f}")
    fig = plot_likert_bar(cultural_data['distribution'], cultural_data['mean'],
                          "Interest in Cultural Interactive Activities")
    save_figure(fig, "03_cultural_activity_interest", output_dir)

    # Q3: Activity duration preference
    duration_data = get_single_choice_data(df, "activity_duration")
    print(f"\nPreferred Activity Duration:")
    for idx, val in duration_data.items():
        print(f"  {idx}: {val} ({val/duration_data.sum()*100:.1f}%)")
    fig = plot_horizontal_bar(duration_data, "Preferred Duration for Culture+Food Activities")
    save_figure(fig, "03_activity_duration", output_dir)

    # Q4: Immersive experiences matrix
    matrix_data = get_matrix_likert_data(df, "immersive_experiences")
    print(f"\nImmersive Experience Interest Rankings:")
    matrix_sorted = matrix_data.sort_values('mean', ascending=False)
    for _, row in matrix_sorted.iterrows():
        print(f"  {row['item']}: {row['mean']:.2f}")

    fig = plot_matrix_heatmap(matrix_data, "Interest in Immersive Experiences (Ranked by Mean Score)")
    save_figure(fig, "03_immersive_experiences_ranked", output_dir)

    fig = plot_matrix_stacked(matrix_data, "Immersive Experiences - Full Distribution")
    save_figure(fig, "03_immersive_experiences_distribution", output_dir)

    # Q5: Island hopping interest
    island_data = get_likert_data(df, "island_hopping_interest")
    print(f"\nIsland Hopping Interest: Mean={island_data['mean']:.2f}, Median={island_data['median']:.1f}")
    fig = plot_likert_bar(island_data['distribution'], island_data['mean'],
                          "Interest in Multi-island Trip (Kat O + Kuk Po + Lai Chi Wo)")
    save_figure(fig, "03_island_hopping_interest", output_dir)


def analyze_focus_issues(df: pd.DataFrame, output_dir: str):
    """Analyze activity focus issues (priorities and concerns)."""
    print("\n" + "="*60)
    print("SECTION: FOCUS ISSUES (PRIORITIES & CONCERNS)")
    print("="*60)

    # Q1: Tourism priorities
    priorities_data = get_multiple_choice_data(df, "tourism_priorities")
    print(f"\nTourism Priorities:")
    priorities_sorted = priorities_data.sort_values('percentage', ascending=False)
    for _, row in priorities_sorted.iterrows():
        print(f"  {row['option']}: {row['percentage']:.1f}%")

    fig = plot_multiple_choice(priorities_data, "What Do You Value Most When Choosing Tourism Activities?")
    save_figure(fig, "04_tourism_priorities", output_dir)

    # Q2: Concerns
    concerns_data = get_multiple_choice_data(df, "concerns")
    print(f"\nMain Concerns:")
    concerns_sorted = concerns_data.sort_values('percentage', ascending=False)
    for _, row in concerns_sorted.iterrows():
        print(f"  {row['option']}: {row['percentage']:.1f}%")

    fig = plot_multiple_choice(concerns_data, "Main Concerns About Visiting Kat O")
    save_figure(fig, "04_concerns", output_dir)

    # Q3: Willingness to pay
    pay_data = get_single_choice_data(df, "willingness_to_pay")
    print(f"\nWillingness to Pay:")
    for idx, val in pay_data.items():
        print(f"  {idx}: {val} ({val/pay_data.sum()*100:.1f}%)")

    fig = plot_horizontal_bar(pay_data, "Willingness to Pay for Guide/Dining Services")
    save_figure(fig, "04_willingness_to_pay", output_dir)


def analyze_pretrip_needs(df: pd.DataFrame, output_dir: str):
    """Analyze pre-trip preparation needs."""
    print("\n" + "="*60)
    print("SECTION: PRE-TRIP PREPARATION NEEDS")
    print("="*60)

    # Q1: Guide content preferences
    guide_data = get_multiple_choice_data(df, "guide_content")
    print(f"\nDesired Guide Content:")
    guide_sorted = guide_data.sort_values('percentage', ascending=False)
    for _, row in guide_sorted.iterrows():
        print(f"  {row['option']}: {row['percentage']:.1f}%")

    fig = plot_multiple_choice(guide_data, "What Content Would You Want in a Travel Guide?")
    save_figure(fig, "05_guide_content", output_dir)

    # Q2: Open-ended suggestions
    suggestions = get_open_ended_data(df, "open_suggestions")
    print(f"\nOpen-ended Suggestions ({len(suggestions)} responses):")
    if suggestions:
        for i, s in enumerate(suggestions[:5]):
            print(f"  {i+1}. {s[:100]}..." if len(s) > 100 else f"  {i+1}. {s}")
        if len(suggestions) > 5:
            print(f"  ... and {len(suggestions)-5} more responses")


def generate_summary_report(df: pd.DataFrame, output_dir: str):
    """Generate overall summary statistics."""
    print("\n" + "="*60)
    print("SUMMARY REPORT")
    print("="*60)

    quality = check_data_quality(df)
    print(f"\nData Quality:")
    print(f"  Total Responses: {quality['total_responses']}")
    print(f"  Avg Completion Rate: {quality['avg_completion_rate']:.1f}%")
    if quality['response_time_mean']:
        print(f"  Avg Response Time: {quality['response_time_mean']/60:.1f} minutes")

    fig = plot_summary_table(quality, "Survey Data Quality Summary")
    save_figure(fig, "00_data_quality_summary", output_dir)

    # Key insights summary
    print("\n" + "-"*40)
    print("KEY INSIGHTS:")
    print("-"*40)

    # Top interest activities
    matrix_data = get_matrix_likert_data(df, "immersive_experiences")
    top_activities = matrix_data.nlargest(3, 'mean')
    print("\nTop 3 Most Interesting Activities:")
    for i, (_, row) in enumerate(top_activities.iterrows()):
        print(f"  {i+1}. {row['item']} (Score: {row['mean']:.2f})")

    # Main concerns
    concerns_data = get_multiple_choice_data(df, "concerns")
    top_concern = concerns_data.nlargest(1, 'percentage').iloc[0]
    print(f"\nTop Concern: {top_concern['option']} ({top_concern['percentage']:.1f}%)")

    # Top priority
    priorities_data = get_multiple_choice_data(df, "tourism_priorities")
    top_priority = priorities_data.nlargest(1, 'percentage').iloc[0]
    print(f"Top Priority: {top_priority['option']} ({top_priority['percentage']:.1f}%)")


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    """Run complete survey analysis with polished visualizations."""
    print("="*60)
    print("KAT O SUSTAINABLE TOURISM SURVEY - POLISHED ANALYSIS")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)

    # Setup
    data_path = os.path.join(os.path.dirname(__file__), "answers.xlsx")
    output_dir = os.path.join(os.path.dirname(__file__), POLISHED_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)

    # Load data
    df = load_survey_data(data_path)

    # Run all analyses
    analyze_demographics(df, output_dir)
    analyze_awareness(df, output_dir)
    analyze_activity_interests(df, output_dir)
    analyze_focus_issues(df, output_dir)
    analyze_pretrip_needs(df, output_dir)
    generate_summary_report(df, output_dir)

    print("\n" + "="*60)
    print(f"POLISHED ANALYSIS COMPLETE!")
    print(f"Charts saved to: {output_dir}")
    print("="*60)


if __name__ == "__main__":
    main()
