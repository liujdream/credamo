#!/usr/bin/env python3
"""
Generate an interactive HTML report for the survey analysis.
Creates a single portable HTML file with embedded images and interactive tabs.
"""

import base64
import os
from pathlib import Path

# Configuration
OUTPUT_DIR = Path(__file__).parent / "output"
REPORT_FILE = Path(__file__).parent / "survey_report.html"


def image_to_base64(image_path: str) -> str:
    """Convert image to base64 string for embedding in HTML."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_html_report():
    """Generate the complete HTML report."""

    # Define sections and their charts
    sections = {
        "summary": {
            "title": "Summary",
            "icon": "📊",
            "charts": [
                ("00_data_quality_summary.png", "Data Quality Overview"),
            ],
            "insights": """
                <div class="insight-box">
                    <h4>Key Findings</h4>
                    <ul>
                        <li><strong>200</strong> valid survey responses analyzed</li>
                        <li><strong>96.6%</strong> average completion rate</li>
                        <li><strong>5.2 minutes</strong> average response time</li>
                    </ul>
                </div>
                <div class="insight-box highlight">
                    <h4>Top 3 Most Interesting Activities</h4>
                    <ol>
                        <li>Village Hakka Food Experience <span class="score">4.72/5</span></li>
                        <li>Hakka Costume & Village Check-in <span class="score">4.41/5</span></li>
                        <li>Eco-tour & Nature Exploration <span class="score">4.39/5</span></li>
                    </ol>
                </div>
                <div class="insight-box warning">
                    <h4>Top Concern</h4>
                    <p>Over-commercialization <span class="score">56.0%</span></p>
                </div>
                <div class="insight-box success">
                    <h4>Top Priority</h4>
                    <p>Authentic Experience <span class="score">80.0%</span></p>
                </div>
            """
        },
        "demographics": {
            "title": "Demographics",
            "icon": "👥",
            "charts": [
                ("01_demographics_overview.png", "Demographics Overview"),
                ("01_a_gender.png", "Gender Distribution"),
                ("01_b_age.png", "Age Distribution"),
                ("01_c_education.png", "Education Level"),
                ("01_d_hk_travel_frequency.png", "HK Travel Frequency"),
            ],
            "insights": """
                <div class="insight-box">
                    <h4>Respondent Profile</h4>
                    <table class="data-table">
                        <tr><th>Metric</th><th>Value</th></tr>
                        <tr><td>Gender (Female)</td><td>58.0%</td></tr>
                        <tr><td>Age (25-34)</td><td>46.5%</td></tr>
                        <tr><td>Education (College+)</td><td>76.5%</td></tr>
                        <tr><td>HK Travel (1x/year)</td><td>61.0%</td></tr>
                    </table>
                </div>
            """
        },
        "awareness": {
            "title": "Destination Awareness",
            "icon": "🔍",
            "charts": [
                ("02_awareness_level.png", "Awareness of Kat O"),
                ("02_info_channels.png", "Information Channels"),
            ],
            "insights": """
                <div class="insight-box">
                    <h4>Awareness Levels</h4>
                    <table class="data-table">
                        <tr><th>Level</th><th>Percentage</th></tr>
                        <tr><td>听说过但不太了解 (Heard but don't know much)</td><td>63.5%</td></tr>
                        <tr><td>听说过并大致了解 (Heard and roughly understand)</td><td>20.5%</td></tr>
                        <tr><td>没听说过 (Never heard)</td><td>16.0%</td></tr>
                    </table>
                </div>
                <div class="insight-box highlight">
                    <h4>Top Information Channels</h4>
                    <ol>
                        <li>Social Media <span class="score">77.0%</span></li>
                        <li>Travel Websites <span class="score">70.0%</span></li>
                        <li>TV/News <span class="score">25.0%</span></li>
                    </ol>
                </div>
            """
        },
        "interests": {
            "title": "Activity Interests",
            "icon": "⭐",
            "charts": [
                ("03_food_carnival_interest.png", "Food Carnival Interest"),
                ("03_cultural_activity_interest.png", "Cultural Activity Interest"),
                ("03_activity_duration.png", "Preferred Activity Duration"),
                ("03_immersive_experiences_ranked.png", "Immersive Experiences (Ranked)"),
                ("03_immersive_experiences_distribution.png", "Immersive Experiences (Distribution)"),
                ("03_island_hopping_interest.png", "Island Hopping Interest"),
            ],
            "insights": """
                <div class="insight-box highlight">
                    <h4>Interest Scores (1-5 Scale)</h4>
                    <table class="data-table">
                        <tr><th>Activity</th><th>Mean Score</th></tr>
                        <tr><td>Food Carnival</td><td>4.35</td></tr>
                        <tr><td>Cultural Activities</td><td>4.46</td></tr>
                        <tr><td>Island Hopping</td><td>4.45</td></tr>
                    </table>
                </div>
                <div class="insight-box">
                    <h4>Preferred Duration</h4>
                    <table class="data-table">
                        <tr><th>Duration</th><th>Percentage</th></tr>
                        <tr><td>3 Days</td><td>40.5%</td></tr>
                        <tr><td>5 Days</td><td>35.5%</td></tr>
                        <tr><td>5+ Days</td><td>13.0%</td></tr>
                    </table>
                </div>
            """
        },
        "focus": {
            "title": "Priorities & Concerns",
            "icon": "⚠️",
            "charts": [
                ("04_tourism_priorities.png", "Tourism Priorities"),
                ("04_concerns.png", "Main Concerns"),
                ("04_willingness_to_pay.png", "Willingness to Pay"),
            ],
            "insights": """
                <div class="insight-box success">
                    <h4>Top Priorities</h4>
                    <ol>
                        <li>Authentic Experience <span class="score">80.0%</span></li>
                        <li>Comfortable Environment <span class="score">80.0%</span></li>
                        <li>Convenient Transport <span class="score">75.5%</span></li>
                    </ol>
                </div>
                <div class="insight-box warning">
                    <h4>Main Concerns</h4>
                    <ol>
                        <li>Over-commercialization <span class="score">56.0%</span></li>
                        <li>Inconvenient Transport <span class="score">53.5%</span></li>
                        <li>Unclear Information <span class="score">46.5%</span></li>
                    </ol>
                </div>
                <div class="insight-box">
                    <h4>Willingness to Pay</h4>
                    <table class="data-table">
                        <tr><th>Range (HKD)</th><th>Percentage</th></tr>
                        <tr><td>100-300</td><td>60.0%</td></tr>
                        <tr><td>300+</td><td>20.0%</td></tr>
                        <tr><td>&lt;100</td><td>18.5%</td></tr>
                    </table>
                </div>
            """
        },
        "pretrip": {
            "title": "Pre-trip Needs",
            "icon": "📋",
            "charts": [
                ("05_guide_content.png", "Desired Guide Content"),
            ],
            "insights": """
                <div class="insight-box highlight">
                    <h4>Most Wanted Guide Content</h4>
                    <ol>
                        <li>Food Recommendations <span class="score">93.5%</span></li>
                        <li>Route Planning <span class="score">78.5%</span></li>
                        <li>Cultural History <span class="score">73.0%</span></li>
                        <li>Local Etiquette <span class="score">64.0%</span></li>
                        <li>Safety Tips <span class="score">52.5%</span></li>
                    </ol>
                </div>
            """
        },
    }

    # Generate tab buttons
    tab_buttons = ""
    for i, (section_id, section) in enumerate(sections.items()):
        active = "active" if i == 0 else ""
        tab_buttons += f'''
            <button class="tab-btn {active}" onclick="openTab(event, '{section_id}')">
                <span class="tab-icon">{section["icon"]}</span>
                <span class="tab-text">{section["title"]}</span>
            </button>
        '''

    # Generate tab contents
    tab_contents = ""
    for i, (section_id, section) in enumerate(sections.items()):
        active = "active" if i == 0 else ""

        # Generate chart grid
        charts_html = ""
        for chart_file, chart_title in section["charts"]:
            chart_path = OUTPUT_DIR / chart_file
            if chart_path.exists():
                img_data = image_to_base64(chart_path)
                charts_html += f'''
                    <div class="chart-card">
                        <h4>{chart_title}</h4>
                        <img src="data:image/png;base64,{img_data}" alt="{chart_title}"
                             onclick="openModal(this.src, '{chart_title}')">
                    </div>
                '''

        tab_contents += f'''
            <div id="{section_id}" class="tab-content {active}">
                <h2>{section["icon"]} {section["title"]}</h2>
                <div class="section-layout">
                    <div class="insights-panel">
                        {section["insights"]}
                    </div>
                    <div class="charts-grid">
                        {charts_html}
                    </div>
                </div>
            </div>
        '''

    # Generate complete HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kat O Sustainable Tourism Survey Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'PingFang SC', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #2E86AB 0%, #1a5276 100%);
            color: white;
            padding: 30px 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.2em;
            margin-bottom: 10px;
        }}

        .header p {{
            opacity: 0.9;
            font-size: 1.1em;
        }}

        .tabs {{
            display: flex;
            background: #f8f9fa;
            border-bottom: 2px solid #e9ecef;
            overflow-x: auto;
            padding: 0 20px;
        }}

        .tab-btn {{
            padding: 15px 25px;
            border: none;
            background: transparent;
            cursor: pointer;
            font-size: 14px;
            color: #666;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: all 0.3s;
            border-bottom: 3px solid transparent;
            white-space: nowrap;
        }}

        .tab-btn:hover {{
            background: #e9ecef;
            color: #333;
        }}

        .tab-btn.active {{
            color: #2E86AB;
            border-bottom-color: #2E86AB;
            background: white;
        }}

        .tab-icon {{
            font-size: 1.2em;
        }}

        .tab-content {{
            display: none;
            padding: 30px;
            animation: fadeIn 0.3s;
        }}

        .tab-content.active {{
            display: block;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        .tab-content h2 {{
            color: #2E86AB;
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 2px solid #e9ecef;
        }}

        .section-layout {{
            display: grid;
            grid-template-columns: 300px 1fr;
            gap: 30px;
        }}

        @media (max-width: 1000px) {{
            .section-layout {{
                grid-template-columns: 1fr;
            }}
        }}

        .insights-panel {{
            display: flex;
            flex-direction: column;
            gap: 15px;
        }}

        .insight-box {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #2E86AB;
        }}

        .insight-box.highlight {{
            border-left-color: #F18F01;
            background: #fff9f0;
        }}

        .insight-box.warning {{
            border-left-color: #e74c3c;
            background: #fdf2f2;
        }}

        .insight-box.success {{
            border-left-color: #27ae60;
            background: #f0fdf4;
        }}

        .insight-box h4 {{
            color: #333;
            margin-bottom: 12px;
            font-size: 1em;
        }}

        .insight-box ol, .insight-box ul {{
            padding-left: 20px;
        }}

        .insight-box li {{
            margin: 8px 0;
            color: #555;
        }}

        .score {{
            background: #2E86AB;
            color: white;
            padding: 2px 8px;
            border-radius: 10px;
            font-size: 0.85em;
            font-weight: bold;
        }}

        .data-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.9em;
        }}

        .data-table th, .data-table td {{
            padding: 8px 12px;
            text-align: left;
            border-bottom: 1px solid #e9ecef;
        }}

        .data-table th {{
            background: #f1f3f4;
            font-weight: 600;
        }}

        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(450px, 1fr));
            gap: 25px;
        }}

        .chart-card {{
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
            transition: transform 0.3s, box-shadow 0.3s;
        }}

        .chart-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }}

        .chart-card h4 {{
            color: #333;
            margin-bottom: 15px;
            font-size: 1em;
            text-align: center;
        }}

        .chart-card img {{
            width: 100%;
            height: auto;
            border-radius: 8px;
            cursor: pointer;
            transition: opacity 0.3s;
        }}

        .chart-card img:hover {{
            opacity: 0.9;
        }}

        /* Modal for enlarged images */
        .modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.9);
            animation: fadeIn 0.3s;
        }}

        .modal-content {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            max-width: 95%;
            max-height: 90%;
        }}

        .modal-content img {{
            max-width: 100%;
            max-height: 85vh;
            border-radius: 8px;
        }}

        .modal-title {{
            color: white;
            text-align: center;
            margin-top: 15px;
            font-size: 1.2em;
        }}

        .modal-close {{
            position: absolute;
            top: 20px;
            right: 30px;
            color: white;
            font-size: 40px;
            cursor: pointer;
            transition: color 0.3s;
        }}

        .modal-close:hover {{
            color: #e74c3c;
        }}

        .footer {{
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
            color: #666;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏝️ Kat O Sustainable Tourism Survey</h1>
            <p>Survey Analysis Report | 吉澳可持续旅游问卷调查分析报告</p>
        </div>

        <div class="tabs">
            {tab_buttons}
        </div>

        {tab_contents}

        <div class="footer">
            <p>Generated from 200 survey responses | Analysis powered by Python + Matplotlib</p>
        </div>
    </div>

    <!-- Modal for enlarged images -->
    <div id="imageModal" class="modal" onclick="closeModal()">
        <span class="modal-close">&times;</span>
        <div class="modal-content">
            <img id="modalImg" src="" alt="">
            <p id="modalTitle" class="modal-title"></p>
        </div>
    </div>

    <script>
        function openTab(evt, tabName) {{
            // Hide all tab contents
            const contents = document.querySelectorAll('.tab-content');
            contents.forEach(c => c.classList.remove('active'));

            // Remove active from all buttons
            const buttons = document.querySelectorAll('.tab-btn');
            buttons.forEach(b => b.classList.remove('active'));

            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            evt.currentTarget.classList.add('active');
        }}

        function openModal(src, title) {{
            const modal = document.getElementById('imageModal');
            const img = document.getElementById('modalImg');
            const titleEl = document.getElementById('modalTitle');

            modal.style.display = 'block';
            img.src = src;
            titleEl.textContent = title;

            document.body.style.overflow = 'hidden';
        }}

        function closeModal() {{
            document.getElementById('imageModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }}

        // Close modal on Escape key
        document.addEventListener('keydown', function(e) {{
            if (e.key === 'Escape') closeModal();
        }});
    </script>
</body>
</html>
'''

    # Write HTML file
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"HTML report generated: {REPORT_FILE}")
    return REPORT_FILE


if __name__ == "__main__":
    generate_html_report()
