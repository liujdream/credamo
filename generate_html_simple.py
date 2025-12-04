#!/usr/bin/env python3
"""
简易版HTML报告生成器
"""

import os
import base64
from datetime import datetime


def image_to_base64(image_path: str) -> str:
    """将图片转换为base64编码"""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_html_report():
    """生成简易版HTML报告"""

    output_dir = "output_simple"

    # 定义报告结构（中文标题）
    sections = [
        {
            "title": "一、人口统计",
            "charts": [
                ("01_性别分布.png", "性别分布"),
                ("02_年龄分布.png", "年龄分布"),
                ("03_学历分布.png", "学历分布"),
                ("04_赴港频率分布.png", "赴港频率分布"),
            ]
        },
        {
            "title": "二、目的地认知",
            "charts": [
                ("05_吉澳认知度.png", "吉澳认知度"),
                ("06_了解渠道.png", "了解渠道"),
            ]
        },
        {
            "title": "三、活动兴趣偏好",
            "charts": [
                ("07_美食嘉年华意愿.png", "美食嘉年华参与意愿"),
                ("08_文化活动意愿.png", "文化互动活动参与意愿"),
                ("09_活动时长偏好.png", "活动时长偏好"),
                ("10_沉浸式体验兴趣汇总.png", "沉浸式体验活动兴趣排名"),
                ("10_1_沉浸式_农耕体验.png", "沉浸式体验: 农耕体验"),
                ("10_2_沉浸式_客家民俗服饰试穿与古.png", "沉浸式体验: 客家民俗服饰试穿与古村打卡"),
                ("10_3_沉浸式_乡村客家美食体验.png", "沉浸式体验: 乡村客家美食体验"),
                ("10_4_沉浸式_客家元素跳岛快艇体验.png", "沉浸式体验: 客家元素跳岛快艇体验"),
                ("10_5_沉浸式_传统手工艺体验（如客.png", "沉浸式体验: 传统手工艺体验"),
                ("10_6_沉浸式_生态导赏与自然探索.png", "沉浸式体验: 生态导赏与自然探索"),
                ("10_7_沉浸式_乡村音乐_戏剧演.png", "沉浸式体验: 乡村音乐/戏剧演绎/说唱故事"),
                ("10_8_沉浸式_客家文化深度体验.png", "沉浸式体验: 客家文化深度体验"),
                ("10_9_沉浸式_露营_星空观赏与.png", "沉浸式体验: 露营/星空观赏与夜间生态活动"),
                ("11_跳岛行程意愿.png", "跳岛行程兴趣"),
            ]
        },
        {
            "title": "四、关注重点",
            "charts": [
                ("12_旅游重视方面.png", "旅游活动重视方面"),
                ("13_主要疑虑.png", "主要疑虑"),
                ("14_付费意愿.png", "付费意愿"),
            ]
        },
        {
            "title": "五、行前准备需求",
            "charts": [
                ("15_行前指南需求.png", "行前指南内容需求"),
            ]
        },
    ]

    # 生成HTML内容
    html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>吉澳可持续旅游问卷分析报告</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
            background-color: #f5f5f5;
            color: #333;
            line-height: 1.6;
        }}

        .container {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
        }}

        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
            margin-bottom: 30px;
            border-radius: 10px;
        }}

        header h1 {{
            font-size: 28px;
            margin-bottom: 10px;
        }}

        header p {{
            font-size: 14px;
            opacity: 0.9;
        }}

        .section {{
            background: white;
            border-radius: 10px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        }}

        .section h2 {{
            font-size: 20px;
            color: #4F46E5;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #E5E7EB;
        }}

        .chart-container {{
            margin-bottom: 30px;
        }}

        .chart-container:last-child {{
            margin-bottom: 0;
        }}

        .chart-title {{
            font-size: 14px;
            color: #666;
            margin-bottom: 10px;
        }}

        .chart-image {{
            width: 100%;
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            border: 1px solid #E5E7EB;
        }}

        footer {{
            text-align: center;
            padding: 20px;
            color: #999;
            font-size: 12px;
        }}

        /* 目录导航 */
        .toc {{
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 25px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        }}

        .toc h3 {{
            font-size: 16px;
            margin-bottom: 15px;
            color: #333;
        }}

        .toc ul {{
            list-style: none;
        }}

        .toc li {{
            margin-bottom: 8px;
        }}

        .toc a {{
            color: #4F46E5;
            text-decoration: none;
        }}

        .toc a:hover {{
            text-decoration: underline;
        }}

        /* 响应式 */
        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
            }}

            header {{
                padding: 30px 15px;
            }}

            header h1 {{
                font-size: 22px;
            }}

            .section {{
                padding: 15px;
            }}

            .section h2 {{
                font-size: 18px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>吉澳可持续旅游问卷分析报告</h1>
            <p>生成时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M')}</p>
            <p>有效问卷: 200份</p>
        </header>

        <div class="toc">
            <h3>目录</h3>
            <ul>
'''

    # 添加目录
    for i, section in enumerate(sections):
        html_content += f'                <li><a href="#section-{i+1}">{section["title"]}</a></li>\n'

    html_content += '''            </ul>
        </div>
'''

    # 添加各部分内容
    for i, section in enumerate(sections):
        html_content += f'''
        <div class="section" id="section-{i+1}">
            <h2>{section["title"]}</h2>
'''
        for chart_file, chart_title in section["charts"]:
            chart_path = os.path.join(output_dir, chart_file)
            if os.path.exists(chart_path):
                img_base64 = image_to_base64(chart_path)
                html_content += f'''
            <div class="chart-container">
                <p class="chart-title">{chart_title}</p>
                <img src="data:image/png;base64,{img_base64}" alt="{chart_title}" class="chart-image">
            </div>
'''
        html_content += '        </div>\n'

    html_content += '''
        <footer>
            <p>问卷分析报告 - 吉澳可持续旅游研究</p>
        </footer>
    </div>
</body>
</html>
'''

    # 保存HTML文件
    output_path = "survey_report_simple.html"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    file_size = os.path.getsize(output_path) / 1024 / 1024
    print(f"简易版报告已生成: {output_path}")
    print(f"文件大小: {file_size:.2f} MB")


if __name__ == "__main__":
    generate_html_report()
