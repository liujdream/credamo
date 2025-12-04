#!/usr/bin/env python3
"""
简易版问卷分析脚本
所有问题使用直方图显示分布，全部使用中文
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
)
from visualizers_simple import (
    plot_distribution_bar,
    plot_multiple_choice_bar,
    plot_likert_distribution,
    plot_matrix_summary,
    save_figure,
)

OUTPUT_DIR = "output_simple"


def analyze_demographics(df: pd.DataFrame, output_dir: str):
    """分析人口统计数据"""
    print("\n[人口统计]")

    # 性别
    gender_data = get_single_choice_data(df, "gender")
    fig = plot_distribution_bar(gender_data, "请选择你的性别", xlabel="性别", ylabel="人数")
    save_figure(fig, "01_性别分布", output_dir)

    # 年龄
    age_data = get_single_choice_data(df, "age")
    fig = plot_distribution_bar(age_data, "请选择你的年龄段", xlabel="年龄段", ylabel="人数")
    save_figure(fig, "02_年龄分布", output_dir)

    # 学历
    edu_data = get_single_choice_data(df, "education")
    fig = plot_distribution_bar(edu_data, "请选择您的最高学历", xlabel="学历", ylabel="人数")
    save_figure(fig, "03_学历分布", output_dir)

    # 赴港次数
    freq_data = get_single_choice_data(df, "hk_travel_frequency")
    fig = plot_distribution_bar(freq_data, "您平均每年到香港旅游的次数", xlabel="次数", ylabel="人数")
    save_figure(fig, "04_赴港频率分布", output_dir)


def analyze_awareness(df: pd.DataFrame, output_dir: str):
    """分析目的地认知"""
    print("\n[目的地认知]")

    # 是否听说过吉澳
    awareness_data = get_single_choice_data(df, "awareness")
    fig = plot_distribution_bar(awareness_data, "您是否听说过吉澳（Kat O）？",
                                xlabel="回答", ylabel="人数")
    save_figure(fig, "05_吉澳认知度", output_dir)

    # 了解渠道
    channels_data = get_multiple_choice_data(df, "info_channels")
    fig = plot_multiple_choice_bar(channels_data, "若您听说过吉澳，是通过哪些渠道了解的？")
    save_figure(fig, "06_了解渠道", output_dir)


def analyze_activity_interests(df: pd.DataFrame, output_dir: str):
    """分析活动兴趣偏好"""
    print("\n[活动兴趣偏好]")

    # 美食嘉年华参与意愿
    food_data = get_likert_data(df, "food_carnival_interest")
    fig = plot_likert_distribution(food_data['distribution'], food_data['mean'],
                                   "乡村美食嘉年华参与意愿")
    save_figure(fig, "07_美食嘉年华意愿", output_dir)

    # 创意文化互动活动参与意愿
    cultural_data = get_likert_data(df, "cultural_activity_interest")
    fig = plot_likert_distribution(cultural_data['distribution'], cultural_data['mean'],
                                   "创意文化互动活动参与意愿")
    save_figure(fig, "08_文化活动意愿", output_dir)

    # 活动持续时间偏好
    duration_data = get_single_choice_data(df, "activity_duration")
    fig = plot_distribution_bar(duration_data, "文化+美食活动的理想持续时间",
                                xlabel="时长", ylabel="人数")
    save_figure(fig, "09_活动时长偏好", output_dir)

    # 沉浸式体验活动（矩阵题汇总）
    matrix_data = get_matrix_likert_data(df, "immersive_experiences")
    fig = plot_matrix_summary(matrix_data, "沉浸式体验活动兴趣排名")
    save_figure(fig, "10_沉浸式体验兴趣汇总", output_dir)

    # 沉浸式体验活动（每项分布）
    for idx, row in matrix_data.iterrows():
        item_name = row['item']
        dist = pd.Series({
            1: row['dist_1'],
            2: row['dist_2'],
            3: row['dist_3'],
            4: row['dist_4'],
            5: row['dist_5']
        })
        fig = plot_likert_distribution(dist, row['mean'], f"沉浸式体验: {item_name}")
        # 文件名用序号，移除特殊字符
        safe_name = item_name[:10].replace("/", "_").replace(" ", "")
        save_figure(fig, f"10_{idx+1}_沉浸式_{safe_name}", output_dir)

    # 跳岛行程兴趣
    island_data = get_likert_data(df, "island_hopping_interest")
    fig = plot_likert_distribution(island_data['distribution'], island_data['mean'],
                                   "跳岛行程兴趣")
    save_figure(fig, "11_跳岛行程意愿", output_dir)


def analyze_focus_issues(df: pd.DataFrame, output_dir: str):
    """分析关注重点"""
    print("\n[关注重点]")

    # 旅游活动重视方面
    priorities_data = get_multiple_choice_data(df, "tourism_priorities")
    fig = plot_multiple_choice_bar(priorities_data, "选择旅游活动时，您最重视哪些方面？")
    save_figure(fig, "12_旅游重视方面", output_dir)

    # 主要疑虑
    concerns_data = get_multiple_choice_data(df, "concerns")
    fig = plot_multiple_choice_bar(concerns_data, "对于前往吉澳参与相关活动，您最大的疑虑是什么？")
    save_figure(fig, "13_主要疑虑", output_dir)

    # 付费意愿
    pay_data = get_single_choice_data(df, "willingness_to_pay")
    fig = plot_distribution_bar(pay_data, "您是否愿意为导赏服务或餐饮体验支付费用？",
                                xlabel="金额", ylabel="人数")
    save_figure(fig, "14_付费意愿", output_dir)


def analyze_pretrip_needs(df: pd.DataFrame, output_dir: str):
    """分析行前准备需求"""
    print("\n[行前准备需求]")

    # 行前指南内容需求
    guide_data = get_multiple_choice_data(df, "guide_content")
    fig = plot_multiple_choice_bar(guide_data, "行前指南最想看到哪些内容？")
    save_figure(fig, "15_行前指南需求", output_dir)


def main():
    """运行简易版分析"""
    print("=" * 50)
    print("简易版问卷分析报告")
    print(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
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

    print("\n" + "=" * 50)
    print(f"完成! 图表已保存至: {output_dir}")
    print("=" * 50)


if __name__ == "__main__":
    main()
