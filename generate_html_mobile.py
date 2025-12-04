#!/usr/bin/env python3
"""
Generate a mobile-optimized HTML report for survey analysis.
Designed for easy viewing on phones and tablets.
"""

import base64
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent / "output_premium"
REPORT_FILE = Path(__file__).parent / "survey_report_mobile.html"


def image_to_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_html_report():
    sections = {
        "summary": {
            "title": "Summary",
            "icon": "📊",
            "color": "#4F46E5",
            "charts": [("00_data_quality_summary.png", "Data Quality")],
            "stats": [
                {"value": "200", "label": "Responses", "icon": "👥"},
                {"value": "96.6%", "label": "Completion", "icon": "✅"},
                {"value": "5.2m", "label": "Avg Time", "icon": "⏱️"},
                {"value": "4.72", "label": "Top Score", "icon": "⭐"},
            ],
            "insights": [
                {"icon": "🏆", "title": "Top Activity", "text": "Village Hakka Food Experience", "badge": "4.72/5", "type": "success"},
                {"icon": "⚠️", "title": "Top Concern", "text": "Over-commercialization", "badge": "56%", "type": "warning"},
                {"icon": "💎", "title": "Top Priority", "text": "Authentic Experience", "badge": "80%", "type": "info"},
            ]
        },
        "demo": {
            "title": "Demographics",
            "icon": "👥",
            "color": "#EC4899",
            "charts": [
                ("01_demographics_overview.png", "Overview"),
                ("01_a_gender.png", "Gender"),
                ("01_b_age.png", "Age"),
            ],
            "stats": [
                {"value": "58%", "label": "Female", "icon": "♀️"},
                {"value": "46.5%", "label": "Age 25-34", "icon": "🎂"},
                {"value": "76.5%", "label": "College+", "icon": "🎓"},
                {"value": "61%", "label": "1x HK/yr", "icon": "✈️"},
            ],
            "insights": []
        },
        "aware": {
            "title": "Awareness",
            "icon": "🔍",
            "color": "#F59E0B",
            "charts": [
                ("02_awareness_level.png", "Awareness Level"),
                ("02_info_channels.png", "Info Channels"),
            ],
            "stats": [
                {"value": "63.5%", "label": "Heard of it", "icon": "🤔"},
                {"value": "77%", "label": "Social Media", "icon": "📱"},
                {"value": "70%", "label": "Travel Sites", "icon": "🌐"},
                {"value": "16%", "label": "Never Heard", "icon": "❓"},
            ],
            "insights": []
        },
        "interest": {
            "title": "Interests",
            "icon": "⭐",
            "color": "#059669",
            "charts": [
                ("03_immersive_experiences_ranked.png", "Rankings"),
                ("03_food_carnival_interest.png", "Food Carnival"),
                ("03_cultural_activity_interest.png", "Cultural"),
                ("03_activity_duration.png", "Duration"),
            ],
            "stats": [
                {"value": "4.72", "label": "Food Exp", "icon": "🍜"},
                {"value": "4.46", "label": "Cultural", "icon": "🎭"},
                {"value": "4.45", "label": "Island Hop", "icon": "🚤"},
                {"value": "40.5%", "label": "3 Days", "icon": "📅"},
            ],
            "insights": [
                {"icon": "🥇", "title": "#1", "text": "Village Hakka Food", "badge": "4.72", "type": "success"},
                {"icon": "🥈", "title": "#2", "text": "Costume Check-in", "badge": "4.41", "type": "success"},
                {"icon": "🥉", "title": "#3", "text": "Eco Nature Tour", "badge": "4.39", "type": "success"},
            ]
        },
        "concern": {
            "title": "Concerns",
            "icon": "⚠️",
            "color": "#DC2626",
            "charts": [
                ("04_tourism_priorities.png", "Priorities"),
                ("04_concerns.png", "Concerns"),
                ("04_willingness_to_pay.png", "Pay"),
            ],
            "stats": [
                {"value": "80%", "label": "Authentic", "icon": "💎"},
                {"value": "56%", "label": "Commercial", "icon": "🏪"},
                {"value": "60%", "label": "100-300 HKD", "icon": "💵"},
                {"value": "75.5%", "label": "Transport", "icon": "🚌"},
            ],
            "insights": []
        },
        "pretrip": {
            "title": "Pre-trip",
            "icon": "📋",
            "color": "#7C3AED",
            "charts": [("05_guide_content.png", "Guide Content")],
            "stats": [
                {"value": "93.5%", "label": "Food Recs", "icon": "🍽️"},
                {"value": "78.5%", "label": "Routes", "icon": "🗺️"},
                {"value": "73%", "label": "History", "icon": "📚"},
                {"value": "64%", "label": "Etiquette", "icon": "🙏"},
            ],
            "insights": []
        },
    }

    # Build bottom nav
    nav_items = ""
    for i, (sid, s) in enumerate(sections.items()):
        active = "active" if i == 0 else ""
        nav_items += f'''<button class="nav-item {active}" onclick="switchTab('{sid}')" data-tab="{sid}">
            <span class="nav-icon">{s["icon"]}</span>
            <span class="nav-label">{s["title"]}</span>
        </button>'''

    # Build content
    tab_contents = ""
    for i, (sid, s) in enumerate(sections.items()):
        active = "active" if i == 0 else ""

        # Stats grid (2x2)
        stats_html = "".join([f'''<div class="stat-item">
            <span class="stat-icon">{st["icon"]}</span>
            <span class="stat-value">{st["value"]}</span>
            <span class="stat-label">{st["label"]}</span>
        </div>''' for st in s["stats"]])

        # Insights
        insights_html = ""
        for ins in s.get("insights", []):
            insights_html += f'''<div class="insight-item {ins['type']}">
                <span class="insight-icon">{ins["icon"]}</span>
                <div class="insight-content">
                    <div class="insight-title">{ins["title"]}</div>
                    <div class="insight-text">{ins["text"]}</div>
                </div>
                <span class="insight-badge">{ins["badge"]}</span>
            </div>'''

        # Charts (swipeable)
        charts_html = ""
        for cf, ct in s["charts"]:
            cp = OUTPUT_DIR / cf
            if cp.exists():
                img = image_to_base64(cp)
                charts_html += f'''<div class="chart-slide">
                    <div class="chart-label">{ct}</div>
                    <img src="data:image/png;base64,{img}" alt="{ct}" onclick="openFullscreen(this.src, '{ct}')">
                </div>'''

        tab_contents += f'''<section id="{sid}" class="tab-panel {active}">
            <header class="section-header" style="background: {s['color']}">
                <span class="header-icon">{s["icon"]}</span>
                <h1>{s["title"]}</h1>
            </header>
            <div class="stats-grid">{stats_html}</div>
            {f'<div class="insights-list">{insights_html}</div>' if insights_html else ''}
            <div class="charts-scroll">
                <div class="charts-container">{charts_html}</div>
            </div>
            <div class="scroll-hint">← Swipe to see more charts →</div>
        </section>'''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="mobile-web-app-capable" content="yes">
    <title>Kat O Survey Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}

        html, body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f5f5f7;
            color: #1d1d1f;
            overflow-x: hidden;
            -webkit-font-smoothing: antialiased;
        }}

        /* Header Bar */
        .top-bar {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            height: 56px;
            background: linear-gradient(135deg, #1e1b4b, #4338ca);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 100;
            padding: 0 16px;
        }}
        .top-bar h1 {{
            color: white;
            font-size: 17px;
            font-weight: 600;
        }}

        /* Main Content */
        .main {{
            padding-top: 56px;
            padding-bottom: 80px;
            min-height: 100vh;
        }}

        /* Tab Panel */
        .tab-panel {{
            display: none;
            animation: fadeIn 0.25s ease;
        }}
        .tab-panel.active {{ display: block; }}
        @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}

        /* Section Header */
        .section-header {{
            padding: 24px 20px;
            color: white;
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .header-icon {{ font-size: 32px; }}
        .section-header h1 {{ font-size: 24px; font-weight: 700; }}

        /* Stats Grid */
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
            padding: 16px;
            background: white;
        }}
        .stat-item {{
            background: #f9fafb;
            border-radius: 12px;
            padding: 16px 12px;
            text-align: center;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}
        .stat-icon {{ font-size: 24px; }}
        .stat-value {{ font-size: 24px; font-weight: 800; color: #4F46E5; }}
        .stat-label {{ font-size: 11px; color: #6b7280; font-weight: 500; }}

        /* Insights */
        .insights-list {{
            padding: 0 16px 16px;
            background: white;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }}
        .insight-item {{
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 14px;
            border-radius: 12px;
            background: #f0fdf4;
        }}
        .insight-item.warning {{ background: #fffbeb; }}
        .insight-item.info {{ background: #eef2ff; }}
        .insight-icon {{ font-size: 24px; flex-shrink: 0; }}
        .insight-content {{ flex: 1; min-width: 0; }}
        .insight-title {{ font-size: 11px; color: #6b7280; font-weight: 600; text-transform: uppercase; }}
        .insight-text {{ font-size: 14px; font-weight: 600; color: #1d1d1f; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
        .insight-badge {{
            background: #059669;
            color: white;
            padding: 6px 10px;
            border-radius: 8px;
            font-size: 13px;
            font-weight: 700;
            flex-shrink: 0;
        }}
        .insight-item.warning .insight-badge {{ background: #d97706; }}
        .insight-item.info .insight-badge {{ background: #4F46E5; }}

        /* Charts Scroll */
        .charts-scroll {{
            overflow-x: auto;
            -webkit-overflow-scrolling: touch;
            scroll-snap-type: x mandatory;
            scrollbar-width: none;
            padding: 16px;
            background: #f5f5f7;
        }}
        .charts-scroll::-webkit-scrollbar {{ display: none; }}

        .charts-container {{
            display: flex;
            gap: 12px;
        }}

        .chart-slide {{
            flex-shrink: 0;
            width: calc(100vw - 48px);
            scroll-snap-align: center;
            background: white;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }}
        .chart-label {{
            padding: 12px 16px;
            font-size: 14px;
            font-weight: 600;
            color: #1d1d1f;
            border-bottom: 1px solid #f0f0f0;
        }}
        .chart-slide img {{
            width: 100%;
            height: auto;
            display: block;
        }}

        .scroll-hint {{
            text-align: center;
            padding: 8px;
            font-size: 12px;
            color: #9ca3af;
        }}

        /* Bottom Navigation */
        .bottom-nav {{
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            height: 70px;
            background: white;
            border-top: 1px solid #e5e7eb;
            display: flex;
            justify-content: space-around;
            align-items: center;
            padding-bottom: env(safe-area-inset-bottom);
            z-index: 100;
        }}
        .nav-item {{
            flex: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
            padding: 8px 4px;
            background: none;
            border: none;
            cursor: pointer;
            color: #9ca3af;
            transition: color 0.2s;
        }}
        .nav-item.active {{ color: #4F46E5; }}
        .nav-icon {{ font-size: 22px; }}
        .nav-label {{ font-size: 10px; font-weight: 600; }}

        /* Fullscreen Modal */
        .fullscreen {{
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.95);
            z-index: 200;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }}
        .fullscreen.active {{ display: flex; }}
        .fullscreen img {{
            max-width: 100%;
            max-height: 80vh;
            border-radius: 8px;
        }}
        .fullscreen-title {{
            color: white;
            margin-top: 16px;
            font-size: 16px;
            font-weight: 600;
        }}
        .fullscreen-close {{
            position: absolute;
            top: 16px;
            right: 16px;
            width: 44px;
            height: 44px;
            background: rgba(255,255,255,0.2);
            border: none;
            border-radius: 50%;
            color: white;
            font-size: 24px;
            cursor: pointer;
        }}

        /* Landscape optimization */
        @media (orientation: landscape) {{
            .chart-slide {{ width: calc(70vw - 32px); }}
            .stats-grid {{ grid-template-columns: repeat(4, 1fr); }}
        }}

        /* Tablet */
        @media (min-width: 768px) {{
            .chart-slide {{ width: calc(50vw - 32px); }}
            .stats-grid {{ grid-template-columns: repeat(4, 1fr); }}
            .insights-list {{ flex-direction: row; flex-wrap: wrap; }}
            .insight-item {{ flex: 1; min-width: 280px; }}
        }}
    </style>
</head>
<body>
    <div class="top-bar">
        <h1>🏝️ Kat O Survey Report</h1>
    </div>

    <main class="main">
        {tab_contents}
    </main>

    <nav class="bottom-nav">
        {nav_items}
    </nav>

    <div class="fullscreen" id="fullscreen" onclick="closeFullscreen()">
        <button class="fullscreen-close" onclick="closeFullscreen()">×</button>
        <img id="fullscreen-img" src="" alt="">
        <div class="fullscreen-title" id="fullscreen-title"></div>
    </div>

    <script>
        function switchTab(tabId) {{
            document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
            document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
            document.querySelector(`[data-tab="${{tabId}}"]`).classList.add('active');
            document.getElementById(tabId).classList.add('active');
            window.scrollTo(0, 0);
        }}

        function openFullscreen(src, title) {{
            document.getElementById('fullscreen-img').src = src;
            document.getElementById('fullscreen-title').textContent = title;
            document.getElementById('fullscreen').classList.add('active');
        }}

        function closeFullscreen() {{
            document.getElementById('fullscreen').classList.remove('active');
        }}
    </script>
</body>
</html>'''

    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Mobile report generated: {REPORT_FILE}")
    print(f"File size: {REPORT_FILE.stat().st_size / 1024 / 1024:.2f} MB")
    return REPORT_FILE


if __name__ == "__main__":
    generate_html_report()
