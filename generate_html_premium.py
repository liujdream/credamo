#!/usr/bin/env python3
"""
Generate a stunning, professional HTML report for survey analysis.
Features: Modern glassmorphism, smooth animations, beautiful typography,
and engaging data storytelling.
"""

import base64
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent / "output_premium"
REPORT_FILE = Path(__file__).parent / "survey_report_polished.html"


def image_to_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_html_report():
    sections = {
        "summary": {
            "title": "Executive Summary",
            "icon": "📊",
            "color": "#4F46E5",
            "gradient": "linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%)",
            "charts": [("00_data_quality_summary.png", "Data Quality")],
            "stats": [
                {"value": "200", "label": "Responses", "icon": "👥"},
                {"value": "96.6%", "label": "Completion", "icon": "✅"},
                {"value": "5.2m", "label": "Avg Time", "icon": "⏱️"},
                {"value": "4.72", "label": "Top Score", "icon": "⭐"},
            ],
            "highlights": [
                {"type": "success", "title": "Top Activity", "value": "Village Hakka Food Experience", "score": "4.72/5"},
                {"type": "warning", "title": "Top Concern", "value": "Over-commercialization", "score": "56%"},
                {"type": "info", "title": "Top Priority", "value": "Authentic Experience", "score": "80%"},
            ]
        },
        "demographics": {
            "title": "Demographics",
            "icon": "👥",
            "color": "#EC4899",
            "gradient": "linear-gradient(135deg, #EC4899 0%, #F472B6 100%)",
            "charts": [
                ("01_demographics_overview.png", "Overview"),
                ("01_a_gender.png", "Gender"),
                ("01_b_age.png", "Age"),
                ("01_c_education.png", "Education"),
                ("01_d_hk_travel_frequency.png", "Travel Frequency"),
            ],
            "stats": [
                {"value": "58%", "label": "Female", "icon": "♀️"},
                {"value": "46.5%", "label": "Age 25-34", "icon": "🎂"},
                {"value": "76.5%", "label": "College+", "icon": "🎓"},
                {"value": "61%", "label": "Visit HK 1x/yr", "icon": "✈️"},
            ],
            "highlights": []
        },
        "awareness": {
            "title": "Awareness",
            "icon": "🔍",
            "color": "#F59E0B",
            "gradient": "linear-gradient(135deg, #F59E0B 0%, #FBBF24 100%)",
            "charts": [
                ("02_awareness_level.png", "Awareness Level"),
                ("02_info_channels.png", "Information Channels"),
            ],
            "stats": [
                {"value": "63.5%", "label": "Heard, don't know well", "icon": "🤔"},
                {"value": "77%", "label": "Via Social Media", "icon": "📱"},
                {"value": "70%", "label": "Via Travel Sites", "icon": "🌐"},
                {"value": "16%", "label": "Never Heard", "icon": "❓"},
            ],
            "highlights": []
        },
        "interests": {
            "title": "Activity Interests",
            "icon": "⭐",
            "color": "#059669",
            "gradient": "linear-gradient(135deg, #059669 0%, #34D399 100%)",
            "charts": [
                ("03_immersive_experiences_ranked.png", "Experience Rankings"),
                ("03_immersive_experiences_distribution.png", "Full Distribution"),
                ("03_food_carnival_interest.png", "Food Carnival"),
                ("03_cultural_activity_interest.png", "Cultural Activities"),
                ("03_activity_duration.png", "Preferred Duration"),
                ("03_island_hopping_interest.png", "Island Hopping"),
            ],
            "stats": [
                {"value": "4.72", "label": "Food Experience", "icon": "🍜"},
                {"value": "4.46", "label": "Cultural Activities", "icon": "🎭"},
                {"value": "4.45", "label": "Island Hopping", "icon": "🚤"},
                {"value": "40.5%", "label": "Prefer 3 Days", "icon": "📅"},
            ],
            "highlights": [
                {"type": "success", "title": "#1 Activity", "value": "Village Hakka Food", "score": "4.72"},
                {"type": "success", "title": "#2 Activity", "value": "Costume Check-in", "score": "4.41"},
                {"type": "success", "title": "#3 Activity", "value": "Eco Nature Tour", "score": "4.39"},
            ]
        },
        "concerns": {
            "title": "Priorities & Concerns",
            "icon": "⚠️",
            "color": "#DC2626",
            "gradient": "linear-gradient(135deg, #DC2626 0%, #F87171 100%)",
            "charts": [
                ("04_tourism_priorities.png", "Priorities"),
                ("04_concerns.png", "Concerns"),
                ("04_willingness_to_pay.png", "Willingness to Pay"),
            ],
            "stats": [
                {"value": "80%", "label": "Want Authenticity", "icon": "💎"},
                {"value": "56%", "label": "Fear Commercialization", "icon": "🏪"},
                {"value": "60%", "label": "Pay HKD 100-300", "icon": "💵"},
                {"value": "75.5%", "label": "Value Transport", "icon": "🚌"},
            ],
            "highlights": []
        },
        "pretrip": {
            "title": "Pre-trip Needs",
            "icon": "📋",
            "color": "#7C3AED",
            "gradient": "linear-gradient(135deg, #7C3AED 0%, #A78BFA 100%)",
            "charts": [("05_guide_content.png", "Guide Content Preferences")],
            "stats": [
                {"value": "93.5%", "label": "Food Recommendations", "icon": "🍽️"},
                {"value": "78.5%", "label": "Route Planning", "icon": "🗺️"},
                {"value": "73%", "label": "Cultural History", "icon": "📚"},
                {"value": "64%", "label": "Local Etiquette", "icon": "🙏"},
            ],
            "highlights": []
        },
    }

    # Build tabs
    tab_buttons = ""
    for i, (sid, s) in enumerate(sections.items()):
        active = "active" if i == 0 else ""
        tab_buttons += f'''<button class="tab-btn {active}" onclick="switchTab('{sid}')" data-tab="{sid}">
            <span class="tab-icon">{s["icon"]}</span><span class="tab-label">{s["title"]}</span>
        </button>'''

    # Build content
    tab_contents = ""
    for i, (sid, s) in enumerate(sections.items()):
        active = "active" if i == 0 else ""

        # Stats
        stats_html = "".join([f'''<div class="stat-card">
            <div class="stat-icon">{st["icon"]}</div>
            <div class="stat-value">{st["value"]}</div>
            <div class="stat-label">{st["label"]}</div>
        </div>''' for st in s["stats"]])

        # Highlights
        highlights_html = ""
        for h in s.get("highlights", []):
            highlights_html += f'''<div class="highlight-card {h['type']}">
                <div class="highlight-title">{h["title"]}</div>
                <div class="highlight-value">{h["value"]}</div>
                <div class="highlight-score">{h["score"]}</div>
            </div>'''

        # Charts
        charts_html = ""
        for cf, ct in s["charts"]:
            cp = OUTPUT_DIR / cf
            if cp.exists():
                img = image_to_base64(cp)
                charts_html += f'''<div class="chart-card">
                    <div class="chart-title">{ct}</div>
                    <img src="data:image/png;base64,{img}" alt="{ct}" onclick="openLightbox(this.src, '{ct}')">
                </div>'''

        tab_contents += f'''<div id="{sid}" class="tab-panel {active}">
            <div class="section-header" style="--accent: {s['color']}; --gradient: {s['gradient']}">
                <div class="section-icon">{s["icon"]}</div>
                <h2>{s["title"]}</h2>
            </div>
            <div class="stats-grid">{stats_html}</div>
            {"<div class='highlights-grid'>" + highlights_html + "</div>" if highlights_html else ""}
            <div class="charts-grid">{charts_html}</div>
        </div>'''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kat O Sustainable Tourism Survey Report</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #4F46E5;
            --primary-light: #818CF8;
            --success: #059669;
            --warning: #D97706;
            --danger: #DC2626;
            --text: #111827;
            --text-secondary: #6B7280;
            --text-muted: #9CA3AF;
            --bg: #F3F4F6;
            --surface: #FFFFFF;
            --border: #E5E7EB;
            --shadow: 0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -1px rgba(0,0,0,0.06);
            --shadow-lg: 0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04);
        }}

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
        }}

        /* Header */
        .header {{
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4338ca 100%);
            color: white;
            padding: 3rem 2rem;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .header::before {{
            content: '';
            position: absolute;
            inset: 0;
            background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23fff' fill-opacity='0.03'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
        }}

        .header-content {{ position: relative; z-index: 1; max-width: 800px; margin: 0 auto; }}
        .header h1 {{ font-size: 2.5rem; font-weight: 800; margin-bottom: 0.5rem; letter-spacing: -0.02em; }}
        .header p {{ font-size: 1.1rem; opacity: 0.9; }}
        .header-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: rgba(255,255,255,0.15);
            padding: 0.5rem 1rem;
            border-radius: 100px;
            font-size: 0.875rem;
            margin-top: 1rem;
            backdrop-filter: blur(10px);
        }}

        /* Container */
        .container {{ max-width: 1400px; margin: 0 auto; padding: 0 1rem; }}

        /* Tabs */
        .tabs {{
            display: flex;
            gap: 0.25rem;
            background: var(--surface);
            padding: 0.5rem;
            border-radius: 16px;
            margin: -2rem auto 2rem;
            max-width: 900px;
            box-shadow: var(--shadow-lg);
            overflow-x: auto;
            position: relative;
            z-index: 10;
        }}

        .tab-btn {{
            flex: 1;
            min-width: 120px;
            padding: 0.875rem 1rem;
            border: none;
            background: transparent;
            border-radius: 12px;
            cursor: pointer;
            font-family: inherit;
            font-size: 0.875rem;
            font-weight: 600;
            color: var(--text-secondary);
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 0.25rem;
            transition: all 0.2s ease;
        }}

        .tab-btn:hover {{ background: var(--bg); color: var(--text); }}
        .tab-btn.active {{
            background: var(--primary);
            color: white;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.4);
        }}
        .tab-icon {{ font-size: 1.25rem; }}
        .tab-label {{ font-size: 0.75rem; }}

        /* Tab Panel */
        .tab-panel {{ display: none; animation: fadeIn 0.3s ease; }}
        .tab-panel.active {{ display: block; }}
        @keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}

        /* Section Header */
        .section-header {{
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-bottom: 2rem;
            padding: 1.5rem;
            background: var(--gradient);
            border-radius: 16px;
            color: white;
        }}
        .section-icon {{ font-size: 2.5rem; }}
        .section-header h2 {{ font-size: 1.75rem; font-weight: 700; }}

        /* Stats Grid */
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }}

        .stat-card {{
            background: var(--surface);
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: var(--shadow);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            border: 1px solid var(--border);
        }}
        .stat-card:hover {{ transform: translateY(-4px); box-shadow: var(--shadow-lg); }}
        .stat-icon {{ font-size: 2rem; margin-bottom: 0.5rem; }}
        .stat-value {{ font-size: 2rem; font-weight: 800; color: var(--primary); line-height: 1; }}
        .stat-label {{ font-size: 0.8rem; color: var(--text-secondary); margin-top: 0.25rem; font-weight: 500; }}

        /* Highlights */
        .highlights-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }}

        .highlight-card {{
            padding: 1.25rem;
            border-radius: 12px;
            border-left: 4px solid;
        }}
        .highlight-card.success {{ background: #ECFDF5; border-color: var(--success); }}
        .highlight-card.warning {{ background: #FFFBEB; border-color: var(--warning); }}
        .highlight-card.info {{ background: #EEF2FF; border-color: var(--primary); }}
        .highlight-card.danger {{ background: #FEF2F2; border-color: var(--danger); }}

        .highlight-title {{ font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-secondary); }}
        .highlight-value {{ font-size: 1.125rem; font-weight: 700; color: var(--text); margin: 0.25rem 0; }}
        .highlight-score {{ font-size: 1.5rem; font-weight: 800; color: var(--success); }}
        .highlight-card.warning .highlight-score {{ color: var(--warning); }}
        .highlight-card.info .highlight-score {{ color: var(--primary); }}

        /* Charts Grid */
        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(450px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2rem;
        }}

        .chart-card {{
            background: var(--surface);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: var(--shadow);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            border: 1px solid var(--border);
        }}
        .chart-card:hover {{ transform: translateY(-4px); box-shadow: var(--shadow-lg); }}

        .chart-title {{
            padding: 1rem 1.25rem;
            font-weight: 600;
            font-size: 0.95rem;
            border-bottom: 1px solid var(--border);
            background: var(--bg);
        }}

        .chart-card img {{
            width: 100%;
            height: auto;
            display: block;
            cursor: zoom-in;
            transition: opacity 0.2s;
        }}
        .chart-card img:hover {{ opacity: 0.95; }}

        /* Lightbox */
        .lightbox {{
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.9);
            z-index: 1000;
            justify-content: center;
            align-items: center;
            padding: 2rem;
            backdrop-filter: blur(8px);
        }}
        .lightbox.active {{ display: flex; }}
        .lightbox-content {{
            max-width: 95%;
            max-height: 90vh;
            position: relative;
        }}
        .lightbox-content img {{
            max-width: 100%;
            max-height: 85vh;
            border-radius: 8px;
            box-shadow: 0 25px 50px rgba(0,0,0,0.5);
        }}
        .lightbox-title {{
            text-align: center;
            color: white;
            margin-top: 1rem;
            font-size: 1.125rem;
            font-weight: 600;
        }}
        .lightbox-close {{
            position: absolute;
            top: 1rem;
            right: 1rem;
            width: 48px;
            height: 48px;
            background: rgba(255,255,255,0.1);
            border: none;
            border-radius: 50%;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
            transition: background 0.2s;
        }}
        .lightbox-close:hover {{ background: rgba(255,255,255,0.2); }}

        /* Footer */
        .footer {{
            text-align: center;
            padding: 2rem;
            color: var(--text-secondary);
            font-size: 0.875rem;
            border-top: 1px solid var(--border);
            margin-top: 3rem;
            background: var(--surface);
        }}
        .footer-stats {{
            display: flex;
            justify-content: center;
            gap: 2rem;
            margin-bottom: 1rem;
            flex-wrap: wrap;
        }}
        .footer-stat {{ display: flex; align-items: center; gap: 0.5rem; }}

        /* Responsive */
        @media (max-width: 768px) {{
            .header h1 {{ font-size: 1.75rem; }}
            .tabs {{ flex-wrap: nowrap; margin: -1.5rem 0.5rem 1.5rem; }}
            .tab-btn {{ min-width: 80px; padding: 0.75rem 0.5rem; }}
            .tab-label {{ display: none; }}
            .charts-grid {{ grid-template-columns: 1fr; }}
            .section-header {{ padding: 1rem; }}
            .section-icon {{ font-size: 2rem; }}
        }}
    </style>
</head>
<body>
    <header class="header">
        <div class="header-content">
            <h1>🏝️ Kat O Sustainable Tourism</h1>
            <p>Survey Analysis Report | 吉澳可持续旅游问卷调查分析</p>
            <div class="header-badge">
                <span>📊</span> <span>200 Responses</span> <span>•</span> <span>96.6% Completion</span>
            </div>
        </div>
    </header>

    <div class="container">
        <nav class="tabs">{tab_buttons}</nav>
        <main>{tab_contents}</main>
    </div>

    <footer class="footer">
        <div class="footer-stats">
            <div class="footer-stat"><span>📊</span> 18 Visualizations</div>
            <div class="footer-stat"><span>✨</span> Premium Analysis</div>
            <div class="footer-stat"><span>🐍</span> Python + Matplotlib</div>
        </div>
        <p>Generated with care for better insights</p>
    </footer>

    <div class="lightbox" id="lightbox" onclick="closeLightbox()">
        <button class="lightbox-close" onclick="closeLightbox()">×</button>
        <div class="lightbox-content" onclick="event.stopPropagation()">
            <img id="lightbox-img" src="" alt="">
            <div class="lightbox-title" id="lightbox-title"></div>
        </div>
    </div>

    <script>
        function switchTab(tabId) {{
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
            document.querySelector(`[data-tab="${{tabId}}"]`).classList.add('active');
            document.getElementById(tabId).classList.add('active');
        }}

        function openLightbox(src, title) {{
            document.getElementById('lightbox-img').src = src;
            document.getElementById('lightbox-title').textContent = title;
            document.getElementById('lightbox').classList.add('active');
            document.body.style.overflow = 'hidden';
        }}

        function closeLightbox() {{
            document.getElementById('lightbox').classList.remove('active');
            document.body.style.overflow = '';
        }}

        document.addEventListener('keydown', e => {{ if (e.key === 'Escape') closeLightbox(); }});
    </script>
</body>
</html>'''

    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Premium report generated: {REPORT_FILE}")
    print(f"File size: {REPORT_FILE.stat().st_size / 1024 / 1024:.2f} MB")
    return REPORT_FILE


if __name__ == "__main__":
    generate_html_report()
