# -*- coding: utf-8 -*-
"""
Configuration module for Kat O Sustainable Tourism Survey Analysis
This file contains all question mappings, display settings, and constants.
Easy to update when questions change or new display preferences are needed.
"""

# =============================================================================
# SURVEY STRUCTURE CONFIGURATION
# =============================================================================

# Column indices for different data types
METADATA_COLS = list(range(17))  # System metadata (0-16)

# Question Type Definitions
# Each question has: type, column(s), label, options (if applicable)

QUESTIONS = {
    # ==========================================================================
    # Section 1: Destination Awareness (目的地认知)
    # ==========================================================================
    "awareness": {
        "type": "single_choice",
        "column": "您是否听说过吉澳（Kat O）？",
        "label": "Awareness of Kat O",
        "label_cn": "是否听说过吉澳",
        "section": "Destination Awareness",
        "section_cn": "目的地认知"
    },

    "info_channels": {
        "type": "multiple_choice",
        "columns": [
            ("若您听说过吉澳，是通过哪些渠道了解的？-亲友介绍", "Friends/Family"),
            ("若您听说过吉澳，是通过哪些渠道了解的？-社交媒体", "Social Media"),
            ("若您听说过吉澳，是通过哪些渠道了解的？-旅游网站或平台", "Travel Websites"),
            ("若您听说过吉澳，是通过哪些渠道了解的？-电视 / 新闻", "TV/News"),
            ("若您听说过吉澳，是通过哪些渠道了解的？-线下宣传", "Offline Promotion"),
            ("若您听说过吉澳，是通过哪些渠道了解的？-没听说过", "Never Heard"),
        ],
        "label": "Information Channels",
        "label_cn": "了解渠道",
        "section": "Destination Awareness",
        "section_cn": "目的地认知"
    },

    # ==========================================================================
    # Section 2: Activity Interest Preferences (活动兴趣偏好)
    # ==========================================================================
    "food_carnival_interest": {
        "type": "likert_5",
        "column": "美食嘉年华",  # Shorter unique pattern for matching
        "label": "Interest in Village Food Carnival",
        "label_cn": "乡村美食嘉年华参与意愿",
        "section": "Activity Interest",
        "section_cn": "活动兴趣偏好"
    },

    "cultural_activity_interest": {
        "type": "likert_5",
        "column": "您是否愿意参与在吉澳举办、结合在地文化的创意互动活动（如客家民俗服饰创意cosplay、传统仪式体验等）？[image]",
        "label": "Interest in Cultural Interactive Activities",
        "label_cn": "创意文化互动活动参与意愿",
        "section": "Activity Interest",
        "section_cn": "活动兴趣偏好"
    },

    "activity_duration": {
        "type": "single_choice",
        "column": "持续时间应为",  # Shorter unique pattern
        "label": "Preferred Activity Duration",
        "label_cn": "活动持续时间偏好",
        "section": "Activity Interest",
        "section_cn": "活动兴趣偏好",
        "order": ["一天", "两天", "三天", "五天", "五天以上"]
    },

    "immersive_experiences": {
        "type": "matrix_likert",
        "items": [
            ("农耕体验", "Farming Experience"),
            ("客家民俗服饰试穿与古村打卡", "Hakka Costume & Village Check-in"),
            ("乡村客家美食体验", "Village Hakka Food Experience"),
            ("客家元素跳岛快艇体验", "Hakka Island-hopping Speedboat"),
            ("传统手工艺体验（如客家糕点、竹编、蓝染等）", "Traditional Handicrafts"),
            ("生态导赏与自然探索", "Eco-tour & Nature Exploration"),
            ("乡村音乐 / 戏剧演绎 / 说唱故事欣赏", "Village Music/Drama/Storytelling"),
            ("客家文化深度体验", "Deep Hakka Culture Experience"),
            ("露营 / 星空观赏与夜间生态活动", "Camping/Stargazing/Night Activities"),
        ],
        "base_column": "在吉澳旅游时，您希望参加哪些类型的沉浸式体验活动？请为感兴趣的项目打分。",
        "label": "Interest in Immersive Experiences",
        "label_cn": "沉浸式体验活动兴趣",
        "section": "Activity Interest",
        "section_cn": "活动兴趣偏好"
    },

    "island_hopping_interest": {
        "type": "likert_5",
        "column": "跳岛行程",  # Shorter unique pattern
        "label": "Interest in Multi-island Trip",
        "label_cn": "跳岛行程兴趣",
        "section": "Activity Interest",
        "section_cn": "活动兴趣偏好"
    },

    # ==========================================================================
    # Section 3: Activity Focus Issues (活动关注重点问题)
    # ==========================================================================
    "tourism_priorities": {
        "type": "multiple_choice",
        "columns": [
            ("选择旅游活动时，您最重视哪些方面？-交通方便", "Convenient Transport"),
            ("选择旅游活动时，您最重视哪些方面？-价格合理", "Reasonable Price"),
            ("选择旅游活动时，您最重视哪些方面？-体验真实性", "Authentic Experience"),
            ("选择旅游活动时，您最重视哪些方面？-文化深度", "Cultural Depth"),
            ("选择旅游活动时，您最重视哪些方面？-安全保障", "Safety"),
            ("选择旅游活动时，您最重视哪些方面？-环境舒适", "Comfortable Environment"),
            ("选择旅游活动时，您最重视哪些方面？-生态和谐", "Eco-friendly"),
            ("选择旅游活动时，您最重视哪些方面？-宠物友好", "Pet-friendly"),
        ],
        "label": "Tourism Priorities",
        "label_cn": "旅游活动重视方面",
        "section": "Focus Issues",
        "section_cn": "活动关注重点"
    },

    "concerns": {
        "type": "multiple_choice",
        "columns": [
            ("对于前往吉澳参与相关活动，您最大的疑虑是什么？-交通不便", "Inconvenient Transport"),
            ("对于前往吉澳参与相关活动，您最大的疑虑是什么？-设施缺乏", "Lack of Facilities"),
            ("对于前往吉澳参与相关活动，您最大的疑虑是什么？-信息不清", "Unclear Information"),
            ("对于前往吉澳参与相关活动，您最大的疑虑是什么？-过于商业化", "Over-commercialization"),
            ("对于前往吉澳参与相关活动，您最大的疑虑是什么？-天气问题", "Weather Issues"),
        ],
        "label": "Main Concerns",
        "label_cn": "主要疑虑",
        "section": "Focus Issues",
        "section_cn": "活动关注重点"
    },

    "willingness_to_pay": {
        "type": "single_choice",
        "column": "您是否愿意为吉澳旅游中的导赏服务或餐饮体验支付费用？",
        "label": "Willingness to Pay",
        "label_cn": "付费意愿",
        "section": "Focus Issues",
        "section_cn": "活动关注重点",
        "order": ["不愿意", "100 港元以下", "100–300 港元", "300 港元以上"]
    },

    # ==========================================================================
    # Section 4: Pre-trip Preparation Needs (行前准备需求)
    # ==========================================================================
    "guide_content": {
        "type": "multiple_choice",
        "columns": [
            ("最想看到哪些内容？-文化历史介绍", "Cultural History"),
            ("最想看到哪些内容？-路线安排", "Route Planning"),
            ("最想看到哪些内容？-安全提示", "Safety Tips"),
            ("最想看到哪些内容？-美食推荐", "Food Recommendations"),
            ("最想看到哪些内容？-当地礼仪", "Local Etiquette"),
        ],
        "label": "Desired Guide Content",
        "label_cn": "行前指南内容需求",
        "section": "Pre-trip Needs",
        "section_cn": "行前准备需求"
    },

    "open_suggestions": {
        "type": "open_ended",
        "column": "除上述提及的内容外，您认为主办方还应做好哪些准备或改进，才能更吸引您前往吉澳及周边离岛旅游？（开放式回答）",
        "label": "Open Suggestions",
        "label_cn": "开放式建议",
        "section": "Pre-trip Needs",
        "section_cn": "行前准备需求"
    },

    # ==========================================================================
    # Section 5: Demographics (基本资料)
    # ==========================================================================
    "gender": {
        "type": "single_choice",
        "column": "请选择你的性别",
        "label": "Gender",
        "label_cn": "性别",
        "section": "Demographics",
        "section_cn": "基本资料"
    },

    "age": {
        "type": "single_choice",
        "column": "请选择你的年龄段",
        "label": "Age Group",
        "label_cn": "年龄段",
        "section": "Demographics",
        "section_cn": "基本资料",
        "order": ["18岁以下", "18–24 岁", "25–34 岁", "35–44 岁", "45–54 岁", "55 岁或以上"]
    },

    "education": {
        "type": "single_choice",
        "column": "请选择您的最高学历",
        "label": "Education Level",
        "label_cn": "最高学历",
        "section": "Demographics",
        "section_cn": "基本资料",
        "order": ["高中及以下", "大专 / 本科", "研究生及以上"]
    },

    "hk_travel_frequency": {
        "type": "single_choice",
        "column": "您平均每年到香港旅游的次数",
        "label": "HK Travel Frequency",
        "label_cn": "每年赴港旅游次数",
        "section": "Demographics",
        "section_cn": "基本资料",
        "order": ["0次", "1次", "2 次", "3 次及以上"]
    },
}

# =============================================================================
# LIKERT SCALE CONFIGURATIONS
# =============================================================================

LIKERT_5_LABELS = {
    1: "1-Not Interested",
    2: "2-Slightly Uninterested",
    3: "3-Neutral",
    4: "4-Interested",
    5: "5-Very Interested"
}

LIKERT_5_LABELS_CN = {
    1: "1分-完全没兴趣",
    2: "2分-不太感兴趣",
    3: "3分-一般",
    4: "4分-感兴趣",
    5: "5分-非常感兴趣"
}

LIKERT_5_COLORS = ['#d73027', '#fc8d59', '#fee090', '#91cf60', '#1a9850']

# =============================================================================
# VISUALIZATION SETTINGS
# =============================================================================

# Color palettes
PALETTE = {
    "primary": "#2E86AB",
    "secondary": "#A23B72",
    "accent": "#F18F01",
    "neutral": "#C73E1D",
    "success": "#3A7D44",
    "categorical": ["#2E86AB", "#A23B72", "#F18F01", "#3A7D44", "#C73E1D",
                    "#6B4C9A", "#4ECDC4", "#FF6B6B", "#95E1D3", "#DDA0DD"],
    "likert": LIKERT_5_COLORS,
    "diverging": ['#d73027', '#fc8d59', '#fee090', '#d9ef8b', '#91cf60', '#1a9850'],
}

# Figure sizes
FIGURE_SIZES = {
    "small": (8, 5),
    "medium": (10, 6),
    "large": (12, 8),
    "wide": (14, 6),
    "matrix": (12, 10),
}

# Font settings (supports Chinese)
FONT_SETTINGS = {
    "family": ["Arial Unicode MS", "SimHei", "DejaVu Sans"],
    "title_size": 14,
    "label_size": 11,
    "tick_size": 10,
}

# =============================================================================
# OUTPUT SETTINGS
# =============================================================================

OUTPUT_DIR = "output"
CHART_FORMAT = "png"
CHART_DPI = 150
