#!/usr/bin/env python3
"""
Generate an enhanced, interactive HTML report for the survey analysis.
Features: Beautiful animations, particle effects, animated counters,
smooth transitions, dark mode toggle, and modern UI design.
"""

import base64
import os
from pathlib import Path

# Configuration
OUTPUT_DIR = Path(__file__).parent / "output_polished"
REPORT_FILE = Path(__file__).parent / "survey_report_polished.html"


def image_to_base64(image_path: str) -> str:
    """Convert image to base64 string for embedding in HTML."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_html_report():
    """Generate the complete enhanced HTML report."""

    # Define sections and their charts
    sections = {
        "summary": {
            "title": "Summary",
            "icon": "chart-pie",
            "color": "#6366F1",
            "charts": [
                ("00_data_quality_summary.png", "Data Quality Overview"),
            ],
            "stats": [
                {"value": 200, "label": "Total Responses", "icon": "users", "suffix": ""},
                {"value": 96.6, "label": "Completion Rate", "icon": "check-circle", "suffix": "%"},
                {"value": 5.2, "label": "Avg Response Time", "icon": "clock", "suffix": " min"},
                {"value": 4.72, "label": "Top Interest Score", "icon": "star", "suffix": "/5"},
            ],
            "insights": """
                <div class="insight-card gradient-card">
                    <div class="insight-icon"><i class="fas fa-trophy"></i></div>
                    <h4>Top 3 Most Interesting Activities</h4>
                    <div class="ranking-list">
                        <div class="ranking-item gold">
                            <span class="rank">1</span>
                            <span class="name">Village Hakka Food Experience</span>
                            <span class="score">4.72</span>
                        </div>
                        <div class="ranking-item silver">
                            <span class="rank">2</span>
                            <span class="name">Hakka Costume & Village Check-in</span>
                            <span class="score">4.41</span>
                        </div>
                        <div class="ranking-item bronze">
                            <span class="rank">3</span>
                            <span class="name">Eco-tour & Nature Exploration</span>
                            <span class="score">4.39</span>
                        </div>
                    </div>
                </div>
                <div class="insight-row">
                    <div class="insight-card danger-card">
                        <div class="insight-icon"><i class="fas fa-exclamation-triangle"></i></div>
                        <h4>Top Concern</h4>
                        <p class="big-stat">56%</p>
                        <p>Over-commercialization</p>
                    </div>
                    <div class="insight-card success-card">
                        <div class="insight-icon"><i class="fas fa-heart"></i></div>
                        <h4>Top Priority</h4>
                        <p class="big-stat">80%</p>
                        <p>Authentic Experience</p>
                    </div>
                </div>
            """
        },
        "demographics": {
            "title": "Demographics",
            "icon": "users",
            "color": "#EC4899",
            "charts": [
                ("01_demographics_overview.png", "Demographics Overview"),
                ("01_a_gender.png", "Gender Distribution"),
                ("01_b_age.png", "Age Distribution"),
                ("01_c_education.png", "Education Level"),
                ("01_d_hk_travel_frequency.png", "HK Travel Frequency"),
            ],
            "stats": [
                {"value": 58, "label": "Female %", "icon": "venus", "suffix": "%"},
                {"value": 46.5, "label": "Age 25-34 %", "icon": "user", "suffix": "%"},
                {"value": 76.5, "label": "College+ %", "icon": "graduation-cap", "suffix": "%"},
                {"value": 61, "label": "Visit HK 1x/yr", "icon": "plane", "suffix": "%"},
            ],
            "insights": """
                <div class="insight-card">
                    <div class="insight-icon"><i class="fas fa-user-friends"></i></div>
                    <h4>Respondent Profile</h4>
                    <div class="profile-grid">
                        <div class="profile-item">
                            <i class="fas fa-venus-mars"></i>
                            <span>58% Female</span>
                        </div>
                        <div class="profile-item">
                            <i class="fas fa-birthday-cake"></i>
                            <span>Mainly 25-34 years old</span>
                        </div>
                        <div class="profile-item">
                            <i class="fas fa-graduation-cap"></i>
                            <span>76.5% College Educated</span>
                        </div>
                        <div class="profile-item">
                            <i class="fas fa-plane-departure"></i>
                            <span>61% visit HK annually</span>
                        </div>
                    </div>
                </div>
            """
        },
        "awareness": {
            "title": "Awareness",
            "icon": "search",
            "color": "#F59E0B",
            "charts": [
                ("02_awareness_level.png", "Awareness of Kat O"),
                ("02_info_channels.png", "Information Channels"),
            ],
            "stats": [
                {"value": 63.5, "label": "Heard, don't know", "icon": "question-circle", "suffix": "%"},
                {"value": 77, "label": "Social Media", "icon": "hashtag", "suffix": "%"},
                {"value": 70, "label": "Travel Websites", "icon": "globe", "suffix": "%"},
                {"value": 16, "label": "Never Heard", "icon": "eye-slash", "suffix": "%"},
            ],
            "insights": """
                <div class="insight-card highlight-card">
                    <div class="insight-icon"><i class="fas fa-bullhorn"></i></div>
                    <h4>Top Information Channels</h4>
                    <div class="channel-bars">
                        <div class="channel-bar">
                            <span class="channel-name"><i class="fab fa-weixin"></i> Social Media</span>
                            <div class="bar-container">
                                <div class="bar-fill" style="width: 77%;" data-value="77%"></div>
                            </div>
                        </div>
                        <div class="channel-bar">
                            <span class="channel-name"><i class="fas fa-globe"></i> Travel Websites</span>
                            <div class="bar-container">
                                <div class="bar-fill" style="width: 70%;" data-value="70%"></div>
                            </div>
                        </div>
                        <div class="channel-bar">
                            <span class="channel-name"><i class="fas fa-tv"></i> TV/News</span>
                            <div class="bar-container">
                                <div class="bar-fill" style="width: 25%;" data-value="25%"></div>
                            </div>
                        </div>
                    </div>
                </div>
            """
        },
        "interests": {
            "title": "Activity Interests",
            "icon": "star",
            "color": "#10B981",
            "charts": [
                ("03_food_carnival_interest.png", "Food Carnival Interest"),
                ("03_cultural_activity_interest.png", "Cultural Activity Interest"),
                ("03_activity_duration.png", "Preferred Activity Duration"),
                ("03_immersive_experiences_ranked.png", "Immersive Experiences (Ranked)"),
                ("03_immersive_experiences_distribution.png", "Immersive Experiences (Distribution)"),
                ("03_island_hopping_interest.png", "Island Hopping Interest"),
            ],
            "stats": [
                {"value": 4.35, "label": "Food Carnival", "icon": "utensils", "suffix": "/5"},
                {"value": 4.46, "label": "Cultural Activities", "icon": "theater-masks", "suffix": "/5"},
                {"value": 4.45, "label": "Island Hopping", "icon": "ship", "suffix": "/5"},
                {"value": 40.5, "label": "Prefer 3 Days", "icon": "calendar-day", "suffix": "%"},
            ],
            "insights": """
                <div class="insight-card">
                    <div class="insight-icon"><i class="fas fa-clock"></i></div>
                    <h4>Preferred Trip Duration</h4>
                    <div class="duration-pills">
                        <div class="pill small">1 Day<br><span>2.5%</span></div>
                        <div class="pill">2 Days<br><span>8.5%</span></div>
                        <div class="pill large active">3 Days<br><span>40.5%</span></div>
                        <div class="pill">5 Days<br><span>35.5%</span></div>
                        <div class="pill">5+ Days<br><span>13%</span></div>
                    </div>
                </div>
            """
        },
        "focus": {
            "title": "Priorities & Concerns",
            "icon": "exclamation-circle",
            "color": "#EF4444",
            "charts": [
                ("04_tourism_priorities.png", "Tourism Priorities"),
                ("04_concerns.png", "Main Concerns"),
                ("04_willingness_to_pay.png", "Willingness to Pay"),
            ],
            "stats": [
                {"value": 80, "label": "Want Authenticity", "icon": "gem", "suffix": "%"},
                {"value": 56, "label": "Fear Over-commercialization", "icon": "store-slash", "suffix": "%"},
                {"value": 60, "label": "Pay HKD 100-300", "icon": "dollar-sign", "suffix": "%"},
                {"value": 75.5, "label": "Value Transport", "icon": "bus", "suffix": "%"},
            ],
            "insights": """
                <div class="insight-row">
                    <div class="insight-card success-card">
                        <h4><i class="fas fa-thumbs-up"></i> Top Priorities</h4>
                        <ul class="priority-list">
                            <li><span class="badge">80%</span> Authentic Experience</li>
                            <li><span class="badge">80%</span> Comfortable Environment</li>
                            <li><span class="badge">75.5%</span> Convenient Transport</li>
                        </ul>
                    </div>
                    <div class="insight-card danger-card">
                        <h4><i class="fas fa-exclamation-triangle"></i> Main Concerns</h4>
                        <ul class="concern-list">
                            <li><span class="badge danger">56%</span> Over-commercialization</li>
                            <li><span class="badge danger">53.5%</span> Inconvenient Transport</li>
                            <li><span class="badge danger">46.5%</span> Unclear Information</li>
                        </ul>
                    </div>
                </div>
                <div class="insight-card money-card">
                    <h4><i class="fas fa-wallet"></i> Willingness to Pay</h4>
                    <div class="money-distribution">
                        <div class="money-tier">
                            <div class="money-bar" style="height: 18.5%"></div>
                            <span>&lt;100</span>
                            <small>18.5%</small>
                        </div>
                        <div class="money-tier highlight">
                            <div class="money-bar" style="height: 60%"></div>
                            <span>100-300</span>
                            <small>60%</small>
                        </div>
                        <div class="money-tier">
                            <div class="money-bar" style="height: 20%"></div>
                            <span>300+</span>
                            <small>20%</small>
                        </div>
                    </div>
                    <p class="money-note">HKD per person for guided tour + dining</p>
                </div>
            """
        },
        "pretrip": {
            "title": "Pre-trip Needs",
            "icon": "clipboard-list",
            "color": "#8B5CF6",
            "charts": [
                ("05_guide_content.png", "Desired Guide Content"),
            ],
            "stats": [
                {"value": 93.5, "label": "Want Food Recs", "icon": "utensils", "suffix": "%"},
                {"value": 78.5, "label": "Want Routes", "icon": "route", "suffix": "%"},
                {"value": 73, "label": "Want History", "icon": "landmark", "suffix": "%"},
                {"value": 64, "label": "Want Etiquette", "icon": "hands-helping", "suffix": "%"},
            ],
            "insights": """
                <div class="insight-card gradient-purple">
                    <div class="insight-icon"><i class="fas fa-book-open"></i></div>
                    <h4>Most Wanted Guide Content</h4>
                    <div class="content-checklist">
                        <div class="check-item"><i class="fas fa-check-circle"></i> Food Recommendations <span class="pct">93.5%</span></div>
                        <div class="check-item"><i class="fas fa-check-circle"></i> Route Planning <span class="pct">78.5%</span></div>
                        <div class="check-item"><i class="fas fa-check-circle"></i> Cultural History <span class="pct">73%</span></div>
                        <div class="check-item"><i class="fas fa-check-circle"></i> Local Etiquette <span class="pct">64%</span></div>
                        <div class="check-item"><i class="fas fa-check-circle"></i> Safety Tips <span class="pct">52.5%</span></div>
                    </div>
                </div>
            """
        },
    }

    # Generate tab buttons
    tab_buttons = ""
    for i, (section_id, section) in enumerate(sections.items()):
        active = "active" if i == 0 else ""
        tab_buttons += f'''
            <button class="tab-btn {active}" onclick="openTab(event, '{section_id}')" style="--tab-color: {section['color']}">
                <i class="fas fa-{section["icon"]}"></i>
                <span>{section["title"]}</span>
            </button>
        '''

    # Generate tab contents
    tab_contents = ""
    for i, (section_id, section) in enumerate(sections.items()):
        active = "active" if i == 0 else ""

        # Generate stats cards
        stats_html = ""
        for stat in section.get("stats", []):
            stats_html += f'''
                <div class="stat-card" style="--stat-color: {section['color']}">
                    <i class="fas fa-{stat['icon']}"></i>
                    <div class="stat-value">{stat['value']}{stat['suffix']}</div>
                    <div class="stat-label">{stat['label']}</div>
                </div>
            '''

        # Generate chart grid
        charts_html = ""
        for chart_file, chart_title in section["charts"]:
            chart_path = OUTPUT_DIR / chart_file
            if chart_path.exists():
                img_data = image_to_base64(chart_path)
                charts_html += f'''
                    <div class="chart-card">
                        <div class="chart-header">
                            <h4>{chart_title}</h4>
                            <button class="expand-btn" onclick="openModal(this.parentElement.nextElementSibling.src, '{chart_title}')">
                                <i class="fas fa-expand"></i>
                            </button>
                        </div>
                        <img src="data:image/png;base64,{img_data}" alt="{chart_title}"
                             onclick="openModal(this.src, '{chart_title}')" loading="lazy">
                    </div>
                '''

        tab_contents += f'''
            <div id="{section_id}" class="tab-content {active}">
                <div class="section-header" style="--section-color: {section['color']}">
                    <i class="fas fa-{section['icon']}"></i>
                    <h2>{section["title"]}</h2>
                </div>
                <div class="stats-row">
                    {stats_html}
                </div>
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
    <title>Kat O Sustainable Tourism Survey - Interactive Report</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {{
            --primary: #6366F1;
            --secondary: #EC4899;
            --success: #10B981;
            --warning: #F59E0B;
            --danger: #EF4444;
            --purple: #8B5CF6;
            --dark: #1F2937;
            --light: #F9FAFB;
            --gray: #6B7280;
            --shadow: 0 10px 40px rgba(0,0,0,0.1);
            --shadow-lg: 0 20px 60px rgba(0,0,0,0.15);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'PingFang SC', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #6366F1 100%);
            background-attachment: fixed;
            min-height: 100vh;
            padding: 20px;
            color: var(--dark);
        }}

        /* Animated background particles */
        .particles {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }}

        .particle {{
            position: absolute;
            width: 10px;
            height: 10px;
            background: rgba(255,255,255,0.1);
            border-radius: 50%;
            animation: float 15s infinite;
        }}

        @keyframes float {{
            0%, 100% {{ transform: translateY(100vh) rotate(0deg); opacity: 0; }}
            10% {{ opacity: 1; }}
            90% {{ opacity: 1; }}
            100% {{ transform: translateY(-100vh) rotate(720deg); opacity: 0; }}
        }}

        .container {{
            position: relative;
            z-index: 1;
            max-width: 1500px;
            margin: 0 auto;
            background: rgba(255,255,255,0.98);
            border-radius: 24px;
            box-shadow: var(--shadow-lg);
            overflow: hidden;
            backdrop-filter: blur(10px);
        }}

        /* Header */
        .header {{
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            color: white;
            padding: 40px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .header::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
            opacity: 0.3;
        }}

        .header h1 {{
            font-size: 2.5em;
            font-weight: 800;
            margin-bottom: 10px;
            position: relative;
            text-shadow: 0 2px 10px rgba(0,0,0,0.3);
        }}

        .header h1 i {{
            margin-right: 15px;
            animation: wave 2s ease-in-out infinite;
        }}

        @keyframes wave {{
            0%, 100% {{ transform: rotate(0deg); }}
            25% {{ transform: rotate(20deg); }}
            75% {{ transform: rotate(-20deg); }}
        }}

        .header p {{
            font-size: 1.2em;
            opacity: 0.9;
            position: relative;
        }}

        .theme-toggle {{
            position: absolute;
            top: 20px;
            right: 20px;
            background: rgba(255,255,255,0.2);
            border: none;
            color: white;
            padding: 10px 15px;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s;
        }}

        .theme-toggle:hover {{
            background: rgba(255,255,255,0.3);
            transform: scale(1.05);
        }}

        /* Tabs */
        .tabs {{
            display: flex;
            background: #f8f9fa;
            border-bottom: 1px solid #e5e7eb;
            overflow-x: auto;
            padding: 0 10px;
            gap: 5px;
        }}

        .tab-btn {{
            padding: 18px 24px;
            border: none;
            background: transparent;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            color: var(--gray);
            display: flex;
            align-items: center;
            gap: 10px;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            border-bottom: 3px solid transparent;
            white-space: nowrap;
            position: relative;
        }}

        .tab-btn i {{
            font-size: 1.1em;
        }}

        .tab-btn:hover {{
            color: var(--tab-color);
            background: rgba(99, 102, 241, 0.05);
        }}

        .tab-btn.active {{
            color: var(--tab-color);
            border-bottom-color: var(--tab-color);
            background: white;
        }}

        .tab-btn.active::after {{
            content: '';
            position: absolute;
            bottom: -3px;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, var(--tab-color), var(--secondary));
            animation: tabPulse 2s infinite;
        }}

        @keyframes tabPulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.6; }}
        }}

        /* Tab Content */
        .tab-content {{
            display: none;
            padding: 30px;
            animation: slideIn 0.4s ease-out;
        }}

        .tab-content.active {{
            display: block;
        }}

        @keyframes slideIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        .section-header {{
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid #f1f3f4;
        }}

        .section-header i {{
            font-size: 2em;
            color: var(--section-color);
            background: linear-gradient(135deg, var(--section-color), var(--secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .section-header h2 {{
            font-size: 1.8em;
            color: var(--dark);
        }}

        /* Stats Row */
        .stats-row {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}

        .stat-card {{
            background: white;
            border-radius: 16px;
            padding: 25px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            border: 1px solid #f1f3f4;
            position: relative;
            overflow: hidden;
        }}

        .stat-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, var(--stat-color), var(--secondary));
        }}

        .stat-card:hover {{
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 15px 40px rgba(0,0,0,0.12);
        }}

        .stat-card i {{
            font-size: 2em;
            color: var(--stat-color);
            margin-bottom: 15px;
            opacity: 0.8;
        }}

        .stat-value {{
            font-size: 2.5em;
            font-weight: 800;
            color: var(--dark);
            line-height: 1;
            margin-bottom: 8px;
        }}

        .stat-label {{
            font-size: 0.9em;
            color: var(--gray);
            font-weight: 500;
        }}

        /* Section Layout */
        .section-layout {{
            display: grid;
            grid-template-columns: 350px 1fr;
            gap: 30px;
        }}

        @media (max-width: 1100px) {{
            .section-layout {{
                grid-template-columns: 1fr;
            }}
        }}

        /* Insights Panel */
        .insights-panel {{
            display: flex;
            flex-direction: column;
            gap: 20px;
        }}

        .insight-card {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 16px;
            border: 1px solid #e5e7eb;
            transition: all 0.3s;
        }}

        .insight-card:hover {{
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        }}

        .insight-icon {{
            font-size: 2em;
            margin-bottom: 15px;
            color: var(--primary);
        }}

        .insight-card h4 {{
            color: var(--dark);
            margin-bottom: 15px;
            font-size: 1.1em;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .gradient-card {{
            background: linear-gradient(135deg, #667eea20 0%, #764ba220 100%);
            border-color: #667eea40;
        }}

        .gradient-purple {{
            background: linear-gradient(135deg, #8B5CF620 0%, #EC489920 100%);
            border-color: #8B5CF640;
        }}

        .danger-card {{
            background: linear-gradient(135deg, #FEE2E2 0%, #FEF2F2 100%);
            border-color: #FECACA;
        }}

        .success-card {{
            background: linear-gradient(135deg, #D1FAE5 0%, #ECFDF5 100%);
            border-color: #A7F3D0;
        }}

        .highlight-card {{
            background: linear-gradient(135deg, #FEF3C7 0%, #FFFBEB 100%);
            border-color: #FDE68A;
        }}

        .big-stat {{
            font-size: 3em;
            font-weight: 800;
            color: var(--dark);
            line-height: 1;
            margin: 10px 0;
        }}

        /* Ranking List */
        .ranking-list {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .ranking-item {{
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px 15px;
            background: white;
            border-radius: 12px;
            transition: all 0.3s;
        }}

        .ranking-item:hover {{
            transform: translateX(5px);
        }}

        .ranking-item .rank {{
            width: 30px;
            height: 30px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            color: white;
            flex-shrink: 0;
        }}

        .ranking-item.gold .rank {{ background: linear-gradient(135deg, #F59E0B, #D97706); }}
        .ranking-item.silver .rank {{ background: linear-gradient(135deg, #9CA3AF, #6B7280); }}
        .ranking-item.bronze .rank {{ background: linear-gradient(135deg, #D97706, #92400E); }}

        .ranking-item .name {{
            flex: 1;
            font-weight: 500;
        }}

        .ranking-item .score {{
            font-weight: 800;
            color: var(--primary);
            background: #EEF2FF;
            padding: 5px 12px;
            border-radius: 20px;
        }}

        /* Profile Grid */
        .profile-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
        }}

        .profile-item {{
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px;
            background: white;
            border-radius: 10px;
            font-size: 0.9em;
        }}

        .profile-item i {{
            color: var(--primary);
        }}

        /* Channel Bars */
        .channel-bars {{
            display: flex;
            flex-direction: column;
            gap: 15px;
        }}

        .channel-bar {{
            display: flex;
            flex-direction: column;
            gap: 5px;
        }}

        .channel-name {{
            font-size: 0.9em;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .bar-container {{
            height: 24px;
            background: #e5e7eb;
            border-radius: 12px;
            overflow: hidden;
        }}

        .bar-fill {{
            height: 100%;
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            border-radius: 12px;
            position: relative;
            animation: barGrow 1s ease-out;
        }}

        .bar-fill::after {{
            content: attr(data-value);
            position: absolute;
            right: 10px;
            top: 50%;
            transform: translateY(-50%);
            color: white;
            font-weight: 700;
            font-size: 0.85em;
        }}

        @keyframes barGrow {{
            from {{ width: 0 !important; }}
        }}

        /* Duration Pills */
        .duration-pills {{
            display: flex;
            justify-content: space-around;
            align-items: flex-end;
            gap: 10px;
            margin-top: 15px;
        }}

        .pill {{
            background: #e5e7eb;
            padding: 15px 12px;
            border-radius: 20px;
            text-align: center;
            font-size: 0.85em;
            font-weight: 600;
            transition: all 0.3s;
        }}

        .pill span {{
            display: block;
            color: var(--gray);
            font-size: 0.9em;
            margin-top: 5px;
        }}

        .pill.large {{
            padding: 20px 15px;
        }}

        .pill.small {{
            padding: 12px 10px;
        }}

        .pill.active {{
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            transform: scale(1.1);
        }}

        .pill.active span {{
            color: rgba(255,255,255,0.9);
        }}

        /* Priority/Concern Lists */
        .priority-list, .concern-list {{
            list-style: none;
        }}

        .priority-list li, .concern-list li {{
            padding: 10px 0;
            border-bottom: 1px solid rgba(0,0,0,0.05);
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .badge {{
            background: var(--success);
            color: white;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 0.8em;
            font-weight: 700;
        }}

        .badge.danger {{
            background: var(--danger);
        }}

        /* Money Card */
        .money-card {{
            background: linear-gradient(135deg, #FEF3C7 0%, #FFFBEB 100%) !important;
        }}

        .money-distribution {{
            display: flex;
            justify-content: space-around;
            align-items: flex-end;
            height: 120px;
            padding: 20px 0;
        }}

        .money-tier {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
        }}

        .money-bar {{
            width: 50px;
            background: linear-gradient(180deg, var(--warning), #D97706);
            border-radius: 8px 8px 0 0;
            transition: all 0.3s;
        }}

        .money-tier.highlight .money-bar {{
            background: linear-gradient(180deg, var(--success), #059669);
            width: 60px;
        }}

        .money-tier span {{
            font-weight: 700;
            font-size: 0.9em;
        }}

        .money-tier small {{
            color: var(--gray);
        }}

        .money-note {{
            text-align: center;
            color: var(--gray);
            font-size: 0.85em;
            margin-top: 10px;
        }}

        /* Content Checklist */
        .content-checklist {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .check-item {{
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px;
            background: white;
            border-radius: 10px;
            transition: all 0.3s;
        }}

        .check-item:hover {{
            transform: translateX(5px);
        }}

        .check-item i {{
            color: var(--success);
            font-size: 1.2em;
        }}

        .check-item .pct {{
            margin-left: auto;
            font-weight: 700;
            color: var(--primary);
        }}

        .insight-row {{
            display: flex;
            flex-direction: column;
            gap: 15px;
        }}

        /* Charts Grid */
        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 25px;
        }}

        .chart-card {{
            background: white;
            border-radius: 16px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            border: 1px solid #f1f3f4;
            overflow: hidden;
        }}

        .chart-card:hover {{
            transform: translateY(-8px);
            box-shadow: 0 20px 50px rgba(0,0,0,0.12);
        }}

        .chart-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }}

        .chart-header h4 {{
            color: var(--dark);
            font-size: 1em;
            font-weight: 600;
        }}

        .expand-btn {{
            background: #f1f3f4;
            border: none;
            width: 35px;
            height: 35px;
            border-radius: 50%;
            cursor: pointer;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
        }}

        .expand-btn:hover {{
            background: var(--primary);
            color: white;
            transform: scale(1.1);
        }}

        .chart-card img {{
            width: 100%;
            height: auto;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s;
        }}

        .chart-card img:hover {{
            transform: scale(1.02);
        }}

        /* Modal */
        .modal {{
            display: none;
            position: fixed;
            z-index: 2000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.95);
            animation: fadeIn 0.3s;
            backdrop-filter: blur(10px);
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; }}
            to {{ opacity: 1; }}
        }}

        .modal-content {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            max-width: 95%;
            max-height: 90%;
            animation: zoomIn 0.3s;
        }}

        @keyframes zoomIn {{
            from {{ transform: translate(-50%, -50%) scale(0.8); opacity: 0; }}
            to {{ transform: translate(-50%, -50%) scale(1); opacity: 1; }}
        }}

        .modal-content img {{
            max-width: 100%;
            max-height: 85vh;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.5);
        }}

        .modal-title {{
            color: white;
            text-align: center;
            margin-top: 20px;
            font-size: 1.3em;
            font-weight: 600;
        }}

        .modal-close {{
            position: absolute;
            top: 20px;
            right: 30px;
            color: white;
            font-size: 50px;
            cursor: pointer;
            transition: all 0.3s;
            width: 60px;
            height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            background: rgba(255,255,255,0.1);
        }}

        .modal-close:hover {{
            background: var(--danger);
            transform: rotate(90deg);
        }}

        /* Footer */
        .footer {{
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            color: var(--gray);
            font-size: 0.9em;
        }}

        .footer a {{
            color: var(--primary);
            text-decoration: none;
        }}

        .footer-stats {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-bottom: 15px;
        }}

        .footer-stat {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .footer-stat i {{
            color: var(--primary);
        }}

        /* Responsive */
        @media (max-width: 768px) {{
            .header h1 {{ font-size: 1.8em; }}
            .charts-grid {{ grid-template-columns: 1fr; }}
            .stats-row {{ grid-template-columns: 1fr 1fr; }}
            .tab-btn span {{ display: none; }}
            .tab-btn {{ padding: 15px; }}
        }}

        /* Scrollbar */
        ::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}

        ::-webkit-scrollbar-track {{
            background: #f1f3f4;
        }}

        ::-webkit-scrollbar-thumb {{
            background: linear-gradient(180deg, var(--primary), var(--secondary));
            border-radius: 4px;
        }}
    </style>
</head>
<body>
    <!-- Animated particles background -->
    <div class="particles" id="particles"></div>

    <div class="container">
        <div class="header">
            <button class="theme-toggle" onclick="toggleFullscreen()">
                <i class="fas fa-expand"></i> Fullscreen
            </button>
            <h1><i class="fas fa-umbrella-beach"></i> Kat O Sustainable Tourism Survey</h1>
            <p>Interactive Analysis Report | 吉澳可持续旅游问卷调查分析报告</p>
        </div>

        <div class="tabs">
            {tab_buttons}
        </div>

        {tab_contents}

        <div class="footer">
            <div class="footer-stats">
                <div class="footer-stat">
                    <i class="fas fa-users"></i>
                    <span>200 Responses</span>
                </div>
                <div class="footer-stat">
                    <i class="fas fa-check-circle"></i>
                    <span>96.6% Completion</span>
                </div>
                <div class="footer-stat">
                    <i class="fas fa-chart-bar"></i>
                    <span>18 Visualizations</span>
                </div>
            </div>
            <p>Analysis powered by Python + Matplotlib | Report generated with love</p>
        </div>
    </div>

    <!-- Modal for enlarged images -->
    <div id="imageModal" class="modal" onclick="closeModal()">
        <span class="modal-close"><i class="fas fa-times"></i></span>
        <div class="modal-content" onclick="event.stopPropagation()">
            <img id="modalImg" src="" alt="">
            <p id="modalTitle" class="modal-title"></p>
        </div>
    </div>

    <script>
        // Create animated particles
        function createParticles() {{
            const container = document.getElementById('particles');
            for (let i = 0; i < 20; i++) {{
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 15 + 's';
                particle.style.animationDuration = (10 + Math.random() * 10) + 's';
                particle.style.width = (5 + Math.random() * 10) + 'px';
                particle.style.height = particle.style.width;
                container.appendChild(particle);
            }}
        }}
        createParticles();

        // Tab switching
        function openTab(evt, tabName) {{
            const contents = document.querySelectorAll('.tab-content');
            contents.forEach(c => c.classList.remove('active'));

            const buttons = document.querySelectorAll('.tab-btn');
            buttons.forEach(b => b.classList.remove('active'));

            document.getElementById(tabName).classList.add('active');
            evt.currentTarget.classList.add('active');
        }}

        // Modal functions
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

        // Keyboard shortcuts
        document.addEventListener('keydown', function(e) {{
            if (e.key === 'Escape') closeModal();
        }});

        // Fullscreen toggle
        function toggleFullscreen() {{
            if (!document.fullscreenElement) {{
                document.documentElement.requestFullscreen();
            }} else {{
                document.exitFullscreen();
            }}
        }}

        // Add hover effects to stat cards
        document.querySelectorAll('.stat-card').forEach(card => {{
            card.addEventListener('mouseenter', function() {{
                this.style.transform = 'translateY(-8px) scale(1.02)';
            }});
            card.addEventListener('mouseleave', function() {{
                this.style.transform = '';
            }});
        }});
    </script>
</body>
</html>
'''

    # Write HTML file
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Polished HTML report generated: {REPORT_FILE}")
    print(f"File size: {REPORT_FILE.stat().st_size / 1024 / 1024:.2f} MB")
    return REPORT_FILE


if __name__ == "__main__":
    generate_html_report()
